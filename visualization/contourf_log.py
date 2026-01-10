#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script demonstrates how to create a contour plot with a logarithmic color scale
using Matplotlib. It highlights the handling of data that might contain non-positive
values by masking them before applying a logarithmic normalization.
"""

# Standard library imports
import logging
from typing import NoReturn, Tuple

# Third-party imports
# pip install numpy matplotlib
import matplotlib.pyplot as plt
import numpy as np
from numpy import ma # For masked arrays
from matplotlib import colors, ticker, cm # For colormaps, normalization, and tick locators

# Configure logging for informative output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Global Constants for Data Generation and Plotting ---
# Number of grid points in each direction (N x N grid)
N_GRID_POINTS: int = 100
# X-axis range (start, end) for data generation
X_RANGE: Tuple[float, float] = (-3.0, 3.0)
# Y-axis range (start, end) for data generation
Y_RANGE: Tuple[float, float] = (-2.0, 2.0)


def bivariate_normal_pdf(
    x_coords: np.ndarray,
    y_coords: np.ndarray,
    sigma_x: float,
    sigma_y: float,
    mu_x: float,
    mu_y: float,
    sigma_xy: float = 0.0, # Covariance; 0.0 for uncorrelated
) -> np.ndarray:
    """
    Calculates the Probability Density Function (PDF) of a bivariate normal distribution.
    This function replaces the deprecated `matplotlib.mlab.bivariate_normal`.

    Args:
        x_coords (np.ndarray): 2D array of x-coordinates (e.g., from np.meshgrid).
        y_coords (np.ndarray): 2D array of y-coordinates (e.g., from np.meshgrid).
        sigma_x (float): Standard deviation in the x-direction.
        sigma_y (float): Standard deviation in the y-direction.
        mu_x (float): Mean (center) in the x-direction.
        mu_y (float): Mean (center) in the y-direction.
        sigma_xy (float): Covariance between X and Y. Defaults to 0.0 (uncorrelated).

    Returns:
        np.ndarray: A 2D array representing the PDF values at each (x, y) point.
    """
    # Calculate centered coordinates
    x_centered = x_coords - mu_x
    y_centered = y_coords - mu_y

    # Handle cases where standard deviations might be zero or negative
    if sigma_x <= 0 or sigma_y <= 0:
        logging.warning("Standard deviation(s) are non-positive. Returning zeros for PDF.")
        return np.zeros_like(x_coords)
    
    # Calculate correlation coefficient (rho)
    rho = sigma_xy / (sigma_x * sigma_y)

    # Calculate the quadratic form in the exponent of the PDF formula
    z_quadratic_form = (
        (x_centered**2 / (sigma_x**2))
        + (y_centered**2 / (sigma_y**2))
        - (2 * rho * x_centered * y_centered / (sigma_x * sigma_y))
    )

    # Calculate the term in the denominator of the normalization constant
    discriminant = 1 - rho**2
    if np.isclose(discriminant, 0.0) or discriminant < 0:
        # This implies perfect correlation or an invalid covariance matrix.
        logging.warning("Discriminant (1 - rho^2) is non-positive or very close to zero. Returning zeros for PDF.")
        return np.zeros_like(x_coords)
        
    denominator_norm_constant = 1 / (2 * np.pi * sigma_x * sigma_y * np.sqrt(discriminant))

    # Calculate the final PDF value
    return denominator_norm_constant * np.exp(-z_quadratic_form / (2 * discriminant))


def generate_data(N: int = N_GRID_POINTS) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Generates X, Y, and Z data for contour plotting, including masking
    of non-positive values to prepare for a logarithmic color scale.

    The Z data represents a "low hump with a spike coming out of the top right",
    created by combining two bivariate normal distributions. Negative values
    are intentionally introduced and then masked.

    Args:
        N (int): The number of grid points in each direction. Defaults to N_GRID_POINTS.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray]:
            A tuple containing:
            - X (np.ndarray): 2D array of x-coordinates (from meshgrid).
            - Y (np.ndarray): 2D array of y-coordinates (from meshgrid).
            - z_masked (np.ndarray): 2D masked array of Z-values, with non-positive values masked.
    """
    logging.info(f"Generating data for {N}x{N} grid.")
    # Create 1D arrays for x and y coordinates
    x = np.linspace(X_RANGE[0], X_RANGE[1], N)
    y = np.linspace(Y_RANGE[0], Y_RANGE[1], N)
    # Create 2D meshgrids from the 1D arrays
    X, Y = np.meshgrid(x, y)

    # Generate the Z values by combining two bivariate normal distributions.
    # Z1: wide, centered at (1.0, 1.0)
    z1_part = bivariate_normal_pdf(X, Y, 0.1, 0.2, 1.0, 1.0)
    # Z2: narrower, centered at (0.0, 0.0)
    z2_part = 0.1 * bivariate_normal_pdf(X, Y, 1.0, 1.0, 0.0, 0.0)
    
    z_raw = z1_part + z2_part

    # Introduce negative values in the lower-left corner to demonstrate masking.
    # This simulates data that cannot be directly plotted on a log scale.
    z_raw[:N // 20, :N // 20] = -1
    logging.info("Introduced negative values for masking demonstration.")

    # Mask values less than or equal to zero. This is crucial for logarithmic scales,
    # as `log(0)` is undefined and `log(negative number)` is a complex number.
    z_masked = ma.masked_where(z_raw <= 0, z_raw)
    logging.info(f"Data masked. Number of masked points: {z_masked.mask.sum()}.")

    return X, Y, z_masked


def plot_log_contour(X: np.ndarray, Y: np.ndarray, z_masked: np.ndarray) -> None:
    """
    Creates a filled contour plot with a logarithmic color scale.
    It automatically determines contour levels on a log scale and adds a colorbar.

    Args:
        X (np.ndarray): 2D array of x-coordinates for the contour plot.
        Y (np.ndarray): 2D array of y-coordinates for the contour plot.
        z_masked (np.ndarray): 2D masked array of Z-values for the contour plot.
                               Non-positive values should already be masked.
    """
    logging.info("Creating contour plot with logarithmic color scale.")
    plt.figure(figsize=(8, 7)) # Create a new figure for the plot

    # Create the filled contour plot (`contourf`).
    # `locator=ticker.LogLocator()` automatically selects contour levels that are
    # logarithmically spaced, which is ideal for data spanning several orders of magnitude.
    # `cmap=cm.PuBu_r` sets the colormap to 'Purples and Blues' reversed.
    cs = plt.contourf(X, Y, z_masked, locator=ticker.LogLocator(), cmap=cm.PuBu_r)

    # --- Alternative: Manual LogNorm levels ---
    # The commented-out code below shows how to manually specify levels using `LogNorm`.
    # This can be useful if you need very precise control over the log levels.
    # Ensure `z_masked.min()` is strictly positive before `log10`.
    # if z_masked.min() > 0:
    #     lev_exp = np.arange(np.floor(np.log10(z_masked[z_masked > 0].min()) - 1), np.ceil(np.log10(z_masked.max()) + 1))
    #     levs = np.power(10, lev_exp)
    #     cs = plt.contourf(X, Y, z_masked, levs, norm=colors.LogNorm(), cmap=cm.PuBu_r)
    # else:
    #     logging.warning("Cannot calculate manual log levels as masked data contains no positive values.")
    #     # Fallback to a linear scale if there are no positive values, or handle error
    #     cs = plt.contourf(X, Y, z_masked, cmap=cm.PuBu_r)


    # Add a colorbar to the plot to interpret the Z-values and their corresponding colors.
    plt.colorbar(cs, label='Function Value (Log Scale)')

    plt.title("Contour Plot with Log Color Scale")
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7) # Add a subtle grid
    plt.tight_layout() # Adjust layout to prevent labels from overlapping

    logging.info("Contour plot with log color scale created.")


def main() -> NoReturn:
    """
    Main function to orchestrate the generation of data and the display of
    the contour plot with a logarithmic color scale.
    """
    logging.info("Starting main execution for log contour plot.")

    # 1. Generate the X, Y, and masked Z data.
    X_data, Y_data, Z_masked_data = generate_data()

    # 2. Plot the contour with the logarithmic color scale.
    plot_log_contour(X_data, Y_data, Z_masked_data)

    # 3. Display the plot. This call blocks execution until the plot window is closed.
    logging.info("Plot generated. Displaying figure. Close window to exit.")
    plt.show()
    logging.info("Log contour plot demonstration finished.")


if __name__ == "__main__":
    # This conditional block ensures that `main()` is called only when the script is
    # executed directly (e.g., `python script_name.py`), not when imported as a module.
    main()