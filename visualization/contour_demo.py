#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script demonstrates various ways to create and customize contour plots
using Matplotlib, based on the difference of two bivariate normal distributions.

It showcases:
- Default contour plotting with automatic labels.
- Contours with manually specified label locations.
- Single-color contours, with control over negative contour line styles.
- Contours with custom, individually colored lines and varying line widths.
- Combining contour plots with an image, adding multiple colorbars,
  and fine-tuning colorbar positions.
"""

# Standard library imports
import logging
from typing import NoReturn, Tuple, Union

# Third-party imports
# pip install matplotlib numpy
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm # For colormaps
import matplotlib # For rcParams and type hinting

# Configure logging for informative output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Global Matplotlib Configuration ---
# Set rcParams for consistent tick directions across all plots.
# 'out' means ticks point outwards from the axes.
matplotlib.rcParams['xtick.direction'] = 'out'
matplotlib.rcParams['ytick.direction'] = 'out'
logging.info("Matplotlib rcParams for tick direction set to 'out'.")


def bivariate_normal_pdf(
    x: np.ndarray, y: np.ndarray,
    sigmax: float, sigmay: float,
    mux: float, muy: float
) -> np.ndarray:
    """
    Calculates the Probability Density Function (PDF) of a bivariate normal distribution
    with zero correlation (rho=0).

    This function replaces the deprecated `matplotlib.mlab.bivariate_normal`.
    The formula for an uncorrelated 2D Gaussian is:
    f(x, y) = (1 / (2 * pi * sigma_x * sigma_y)) * exp(
        -((x - mu_x)^2 / (2 * sigma_x^2)) - ((y - mu_y)^2 / (2 * sigma_y^2))
    )

    Args:
        x (np.ndarray): X-coordinates (e.g., from np.meshgrid).
        y (np.ndarray): Y-coordinates (e.g., from np.meshgrid).
        sigmax (float): Standard deviation in the x-direction.
        sigmay (float): Standard deviation in the y-direction.
        mux (float): Mean (center) in the x-direction.
        muy (float): Mean (center) in the y-direction.

    Returns:
        np.ndarray: A 2D array representing the PDF values at each (x, y) point.
    """
    # Calculate squared terms for efficiency
    x_sq_diff = (x - mux)**2
    y_sq_diff = (y - muy)**2

    # Calculate denominators
    denom_x = 2 * sigmax**2
    denom_y = 2 * sigmay**2

    # Calculate the exponent term
    exponent = -(x_sq_diff / denom_x + y_sq_diff / denom_y)

    # Calculate the amplitude factor
    amplitude = 1 / (2 * np.pi * sigmax * sigmay)

    return amplitude * np.exp(exponent)


def create_bivariate_normal(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """
    Generate the difference of two bivariate normal distributions.
    This creates a characteristic saddle-point like structure often used in contour examples.

    Args:
        X (np.ndarray): The x-values grid (from np.meshgrid).
        Y (np.ndarray): The y-values grid (from np.meshgrid).

    Returns:
        np.ndarray: A 2D array representing the difference of two Gaussians, scaled.
    """
    logging.debug("Creating difference of two bivariate normal distributions.")
    # First Gaussian distribution centered at (0,0) with std dev 1.0 in both directions
    Z1 = bivariate_normal_pdf(X, Y, 1.0, 1.0, 0.0, 0.0)
    # Second Gaussian distribution centered at (1,1) with different std devs
    Z2 = bivariate_normal_pdf(X, Y, 1.5, 0.5, 1.0, 1.0)
    # Return a scaled difference of the two distributions
    return 10.0 * (Z2 - Z1)


def plot_contour_default(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots the simplest contour map with default settings and automatic labels.
    """
    logging.info("Plotting: Simplest default contour with labels.")
    plt.figure(figsize=(7, 5)) # Create a new figure
    CS = plt.contour(X, Y, Z)
    # Add labels to contour lines. `inline=1` cuts the contour line for the label.
    plt.clabel(CS, inline=True, fontsize=10)
    plt.title('Simplest Default Contour with Labels')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7)


def plot_contour_manual_labels(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots contours with labels placed at manually specified locations.
    """
    logging.info("Plotting: Contours with manually placed labels.")
    plt.figure(figsize=(7, 5))
    CS = plt.contour(X, Y, Z)
    # Define specific (x, y) coordinates where labels should be placed.
    manual_locations: list[tuple[float, float]] = [
        (-1.0, -1.4), (-0.62, -0.7), (-2.0, 0.5), (1.7, 1.2), (2.0, 1.4), (2.4, 1.7)
    ]
    plt.clabel(CS, inline=True, fontsize=10, manual=manual_locations)
    plt.title('Contour Labels at Selected Locations')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7)


def plot_contour_single_color(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots contours using a single color for all lines, with dashed negative contours.
    """
    logging.info("Plotting: Single color contours with negative contours dashed.")
    plt.figure(figsize=(7, 5))
    # `colors='k'` sets all lines to black. `6` is the number of levels.
    CS = plt.contour(X, Y, Z, 6, colors='k')
    plt.clabel(CS, fontsize=9, inline=True)
    plt.title('Single Color Contours - Negative Contours Dashed')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7)


def plot_contour_negative_solid(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots contours using a single color, explicitly setting negative contours to be solid.
    This demonstrates overriding default Matplotlib line styles for negative contours.
    """
    logging.info("Plotting: Single color contours with negative contours solid.")
    # Temporarily modify the rcParam for this plot.
    # It's good practice to save and restore if this were part of a larger plotting session
    # where other plots shouldn't be affected. For simple demos, direct setting is fine.
    original_linestyle = matplotlib.rcParams['contour.negative_linestyle']
    matplotlib.rcParams['contour.negative_linestyle'] = 'solid'

    plt.figure(figsize=(7, 5))
    CS = plt.contour(X, Y, Z, 6, colors='k')
    plt.clabel(CS, fontsize=9, inline=True)
    plt.title('Single Color Contours - Negative Contours Solid')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7)

    # Restore the original rcParam to avoid side effects on subsequent plots, if any.
    matplotlib.rcParams['contour.negative_linestyle'] = original_linestyle


def plot_contour_colored_lines(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots contours with manually specified colors and line widths for each contour level.
    """
    logging.info("Plotting: Contours with custom colors and line widths.")
    plt.figure(figsize=(7, 5))
    # `linewidths` can be a single value or an array matching the number of levels.
    # `colors` can be a single color, a sequence of colors, or a colormap.
    # Here, a tuple of various color formats (named, RGB tuple, hex, grayscale string) is used.
    line_colors: Tuple[Union[str, Tuple[float, float, float]], ...] = (
        'r', 'green', 'blue', (1.0, 1.0, 0.0), '#afeeee', '0.5' # Red, Green, Blue, Yellow, PaleTurquoise, Gray
    )
    CS = plt.contour(
        X, Y, Z, 6,
        linewidths=np.arange(0.5, 4.0, 0.5), # Line widths from 0.5 to 3.5 in steps of 0.5
        colors=line_colors
    )
    plt.clabel(CS, fontsize=9, inline=True)
    plt.title('Contour Lines with Custom Colors and Widths')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.grid(True, linestyle=':', alpha=0.7)


def plot_contour_with_image(X: np.ndarray, Y: np.ndarray, Z: np.ndarray) -> None:
    """
    Plots contours overlaid on an image, demonstrating multiple colorbars
    and custom colorbar positioning.
    """
    logging.info("Plotting: Contours overlaid on an image with colorbars.")
    plt.figure(figsize=(8, 6))

    # Display the image (Z data) as a background.
    # `interpolation='bilinear'` smooths the image.
    # `origin='lower'` sets the (0,0) index to the bottom-left.
    # `cmap=cm.gray` uses a grayscale colormap.
    # `extent` defines the data coordinates of the image boundaries, aligning with X, Y ranges.
    im = plt.imshow(
        Z, interpolation='bilinear', origin='lower',
        cmap=cm.gray, extent=(np.min(X), np.max(X), np.min(Y), np.max(Y))
    )

    # Define contour levels. `np.arange` creates a sequence from -1.2 to 1.4 (exclusive of 1.6).
    levels = np.arange(-1.2, 1.6, 0.2)
    # Plot contours. Use `Z` directly if `extent` matches `imshow`'s.
    # `linewidths=2` sets a default width for all contour lines.
    CS = plt.contour(
        X, Y, Z, levels, origin='lower',
        linewidths=2, extent=(np.min(X), np.max(X), np.min(Y), np.max(Y))
    )

    # Highlight the zero contour line (typically the 7th contour in `levels` array).
    # `levels[6]` corresponds to the 0.0 level.
    # `CS.collections` is a list of `LineCollection` objects, one for each level.
    zero_contour_index = np.where(levels == 0.0)[0]
    if zero_contour_index.size > 0:
        zc = CS.collections[zero_contour_index[0]]
        plt.setp(zc, linewidth=4, color='red', linestyle='--') # Make it thicker, red and dashed
        logging.debug(f"Highlighted zero contour at index {zero_contour_index[0]}.")

    # Add labels to contour lines.
    # `levels[1::2]` labels every second contour level starting from the second one.
    # `fmt='%1.1f'` formats labels to one decimal place.
    plt.clabel(CS, levels[1::2], inline=True, fmt='%1.1f', fontsize=14)

    # Add a colorbar for the contour lines (CS).
    # `shrink` scales the colorbar height/width. `extend='both'` shows under/over triangles.
    CB = plt.colorbar(CS, shrink=0.8, extend='both', label='Contour Values')
    plt.title('Contour Lines with Image and Colorbars')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')

    # Add a second colorbar for the background image (im).
    # `orientation='horizontal'` places it below the image.
    CBI = plt.colorbar(im, orientation='horizontal', shrink=0.8, label='Image Intensity')

    # --- Fine-tune the position of the contour colorbar ---
    # Get the bounding box of the current axes.
    l, b, w, h = plt.gca().get_position().bounds # left, bottom, width, height of axes
    # Get the bounding box of the contour colorbar's axes.
    ll, bb, ww, hh = CB.ax.get_position().bounds # left, bottom, width, height of colorbar axes

    # Adjust the position of the contour colorbar to prevent overlap and align better.
    # It moves the colorbar slightly up (by 0.1 * h of main axes) and shrinks its height.
    CB.ax.set_position([ll, b + 0.1 * h, ww, h * 0.8])
    logging.debug("Adjusted position of contour colorbar.")


def main() -> NoReturn:
    """
    Main function to initialize data and generate a series of diverse
    contour plots demonstrating various Matplotlib features.
    """
    logging.info("Starting contour plotting demonstration.")

    # Define the range and resolution for the 2D grid.
    delta: float = 0.025 # Step size for x and y.
    x_range: np.ndarray = np.arange(-3.0, 3.0, delta)
    y_range: np.ndarray = np.arange(-2.0, 2.0, delta)

    # Create a 2D grid from 1D arrays `x` and `y`.
    # X and Y will have dimensions (len(y_range), len(x_range)).
    X, Y = np.meshgrid(x_range, y_range)
    logging.info(f"Generated meshgrid with dimensions {X.shape}.")

    # Generate the Z data (difference of two bivariate normal distributions).
    Z: np.ndarray = create_bivariate_normal(X, Y)
    logging.info("Generated Z-data for contours.")

    # Generate and display each type of contour plot.
    plot_contour_default(X, Y, Z)
    plot_contour_manual_labels(X, Y, Z)
    plot_contour_single_color(X, Y, Z)
    plot_contour_negative_solid(X, Y, Z)
    plot_contour_colored_lines(X, Y, Z)
    plot_contour_with_image(X, Y, Z)

    # Display all generated figures. This call blocks execution until all
    # plot windows are closed by the user.
    logging.info("All plots generated. Displaying figures. Close windows to exit.")
    plt.show()
    logging.info("Contour plotting demonstration finished.")


if __name__ == "__main__":
    # This block ensures that `main()` is called only when the script is
    # executed directly (e.g., `python script_name.py`), not when imported as a module.
    main()