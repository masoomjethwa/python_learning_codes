#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script demonstrates various combinations of contouring, filled contouring,
and image plotting using Matplotlib. It specifically focuses on handling
masked data (using NaNs and NumPy masked arrays) and showcasing different
'extend' and 'origin' settings for colormaps and plot orientations.

Key functionalities include:
- Generating data from bivariate normal distributions.
- Applying different types of masking to data.
- Creating filled contours with overlayed contour lines.
- Customizing contour levels and colors, including 'under' and 'over' colors.
- Demonstrating all four 'extend' options for colorbars, showing how colors
  are handled for data values outside the defined contour levels.
- Controlling plot orientation using the 'origin' parameter.
"""

# Standard library imports
import logging
from typing import Literal, Tuple

# Third-party imports
# pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors # For colormap normalization and handling

# Configure logging for informative output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Global Constants for Plot Settings ---
# Defines the origin for image and contour plots.
# 'lower' means (0,0) index is at the bottom-left of the plot.
# 'upper' means (0,0) index is at the top-left of the plot.
ORIGIN_SETTING: Literal["upper", "lower"] = "lower"

# Defines the step size for generating the 2D grid data.
GRID_DELTA: float = 0.025


def calculate_bivariate_normal_pdf(
    x_coords: np.ndarray,
    y_coords: np.ndarray,
    sigma_x: float = 1.0,
    sigma_y: float = 1.0,
    mu_x: float = 0.0,
    mu_y: float = 0.0,
    sigma_xy: float = 0.0, # Covariance between X and Y
) -> np.ndarray:
    """
    Calculates the Probability Density Function (PDF) of a bivariate normal distribution.
    This function supports correlation (`sigma_xy != 0`).

    This function replicates the behavior of the `matplotlib.mlab.bivariate_normal`
    function, which is deprecated in newer Matplotlib versions.

    Args:
        x_coords (np.ndarray): A 2D NumPy array representing the X coordinates (e.g., from np.meshgrid).
        y_coords (np.ndarray): A 2D NumPy array representing the Y coordinates (e.g., from np.meshgrid).
        sigma_x (float): Standard deviation in the X direction. Defaults to 1.0.
        sigma_y (float): Standard deviation in the Y direction. Defaults to 1.0.
        mu_x (float): Mean of the X distribution. Defaults to 0.0.
        mu_y (float): Mean of the Y distribution. Defaults to 0.0.
        sigma_xy (float): Covariance between X and Y. Defaults to 0.0 (no correlation).

    Returns:
        np.ndarray: A 2D NumPy array of the same shape as `x_coords` and `y_coords`,
                    containing the PDF values at each (x, y) point.
    """
    x_centered = x_coords - mu_x
    y_centered = y_coords - mu_y

    # Calculate correlation coefficient (rho)
    # Handle cases where standard deviations might be zero or negative to prevent division by zero.
    if sigma_x <= 0 or sigma_y <= 0:
        logging.warning("Standard deviation(s) are non-positive. Returning zeros for PDF to avoid division by zero.")
        return np.zeros_like(x_coords)
    
    rho = sigma_xy / (sigma_x * sigma_y)

    # Calculate the quadratic form in the exponent of the bivariate normal PDF formula.
    z_quadratic_form = (
        (x_centered**2 / (sigma_x**2))
        + (y_centered**2 / (sigma_y**2))
        - (2 * rho * x_centered * y_centered / (sigma_x * sigma_y))
    )

    # Calculate the denominator of the normalization constant.
    # The term `1 - rho**2` must be positive. Use `np.isclose` for float comparison.
    discriminant = 1 - rho**2
    if np.isclose(discriminant, 0.0) or discriminant < 0:
        # This implies perfect correlation or an invalid covariance matrix,
        # leading to a singular or ill-defined distribution.
        logging.warning("Discriminant (1 - rho^2) is non-positive or very close to zero. Returning zeros for PDF.")
        return np.zeros_like(x_coords)
        
    denominator_norm_constant = 2 * np.pi * sigma_x * sigma_y * np.sqrt(discriminant)

    # Calculate the PDF value using the exponential term and normalization constant.
    return np.exp(-z_quadratic_form / (2 * discriminant)) / denominator_norm_constant


def main() -> None:
    """
    Executes the plotting demonstration, showcasing filled contours,
    contour lines, masked data handling, and various colormap extend options.
    """
    logging.info("Starting contour and masking demonstration.")

    # Define the spatial range for X and Y coordinates and create the meshgrid.
    # The `+ GRID_DELTA` ensures the end point is included, avoiding floating-point issues.
    x_coords = np.arange(-3.0, 3.0 + GRID_DELTA, GRID_DELTA)
    y_coords = np.arange(-3.0, 3.0 + GRID_DELTA, GRID_DELTA)
    grid_x, grid_y = np.meshgrid(x_coords, y_coords)
    logging.info(f"Generated meshgrid with shape: {grid_x.shape}")

    # Generate the Z-data by taking the difference of two bivariate normal distributions.
    gaussian_z1 = calculate_bivariate_normal_pdf(grid_x, grid_y, sigma_x=1.0, sigma_y=1.0, mu_x=0.0, mu_y=0.0)
    gaussian_z2 = calculate_bivariate_normal_pdf(grid_x, grid_y, sigma_x=1.5, sigma_y=0.5, mu_x=1.0, mu_y=1.0)
    combined_z = 10 * (gaussian_z1 - gaussian_z2)
    logging.info(f"Combined Z-data generated. Min: {combined_z.min():.2f}, Max: {combined_z.max():.2f}")

    num_rows, num_cols = combined_z.shape

    # --- Introduce NaNs and Masked values to demonstrate Matplotlib's masking capabilities ---
    # 1. Put NaNs in one corner: `contourf` (and other plotting functions) will automatically
    #    mask these regions, leaving them blank.
    combined_z[-num_rows // 6 :, -num_cols // 6 :] = np.nan
    logging.info("NaNs introduced in the bottom-right corner of Z-data.")

    # 2. Explicitly mask another corner using `np.ma.masked`.
    #    Convert `combined_z` to a masked array first.
    masked_z = np.ma.array(combined_z)
    masked_z[: num_rows // 6, : num_cols // 6] = np.ma.masked
    logging.info("Explicitly masked top-left corner using np.ma.masked.")

    # 3. Mask a circular region in the middle:
    interior_circle_mask = np.sqrt((grid_x**2) + (grid_y**2)) < 0.5
    masked_z[interior_circle_mask] = np.ma.masked
    logging.info("Masked a circular region in the center.")


    # --- Plot 1: Filled contours with automatic levels and overlayed lines ---
    fig1, ax1 = plt.subplots(figsize=(8, 6), layout='constrained')
    ax1.set_title("Nonsense Data (3 Masked Regions)")
    ax1.set_xlabel("Word Length Anomaly")
    ax1.set_ylabel("Sentence Length Anomaly")

    # `contourf` generates filled regions. Here, 10 levels are automatically chosen.
    # While convenient for illustration, specifying levels explicitly is often better
    # for controlling boundaries.
    filled_contours_base = ax1.contourf(
        grid_x,
        grid_y,
        masked_z,
        10,  # Number of automatically chosen levels
        cmap=cm.bone, # Grayscale colormap
        origin=ORIGIN_SETTING,
    )
    logging.info("Plot 1: Filled contours created.")

    # Overlay contour lines. We explicitly pass a subset of the levels (every second one)
    # from the `contourf` plot to ensure alignment.
    # Matplotlib automatically overlays plots on the same axes without needing `hold=True`.
    line_contours_overlay = ax1.contour(
        filled_contours_base, # Pass the ContourSet object to match levels
        levels=filled_contours_base.levels[::2], # Use every second level
        colors="r", # Red lines
        origin=ORIGIN_SETTING,
    )
    logging.info("Plot 1: Contour lines overlayed.")

    # Add a colorbar for the `contourf` plot.
    cbar1 = fig1.colorbar(filled_contours_base, ax=ax1)
    cbar1.ax.set_ylabel("Verbosity Coefficient")
    # Add the contour line levels to the colorbar. This draws lines on the colorbar itself.
    cbar1.add_lines(line_contours_overlay)
    logging.info("Plot 1: Colorbar added with contour lines.")


    # --- Plot 2: Filled contours with explicitly listed colors and levels ---
    fig2, ax2 = plt.subplots(figsize=(8, 6), layout='constrained')
    ax2.set_title("Filled Contours with Explicit Colors (3 Masked Regions)")
    ax2.set_xlabel("X-coordinate")
    ax2.set_ylabel("Y-coordinate")

    # Define explicit contour levels for better control.
    explicit_levels = [-1.5, -1.0, -0.5, 0.0, 0.5, 1.0]
    # Create a custom colormap from a list of colors. Matplotlib cycles through these.
    # `extend="both"` means the colormap will have 'under' and 'over' colors.
    filled_contours_explicit = ax2.contourf(
        grid_x,
        grid_y,
        masked_z,
        explicit_levels,
        colors=("r", "g", "b"), # Cycles through Red, Green, Blue
        origin=ORIGIN_SETTING,
        extend="both", # Show colors for data outside the explicit_levels range
    )
    logging.info("Plot 2: Filled contours with explicit levels and colors.")

    # Set custom colors for data values below the lowest level ("under")
    # and above the highest level ("over").
    filled_contours_explicit.cmap.set_under("yellow")
    filled_contours_explicit.cmap.set_over("cyan")
    logging.info("Plot 2: 'Under' and 'Over' colors set for colormap.")

    # Overlay solid black contour lines with a specified linewidth.
    line_contours_explicit = ax2.contour(
        grid_x,
        grid_y,
        masked_z,
        explicit_levels,
        colors=("k",), # Black lines
        linewidths=(3,), # Thickness of lines
        origin=ORIGIN_SETTING,
    )
    # Add labels to the contour lines, formatted to one decimal place, in white color.
    ax2.clabel(
        line_contours_explicit,
        fmt="%2.1f",
        colors="w",
        fontsize=14,
    )
    logging.info("Plot 2: Contour lines overlayed and labeled.")

    # Add a colorbar; it automatically infers all necessary information from the `ContourSet` object.
    cbar2 = fig2.colorbar(filled_contours_explicit, ax=ax2)
    cbar2.ax.set_ylabel("Z-value")
    logging.info("Plot 2: Colorbar added.")


    # --- Plot 3: Illustrate all 4 possible "extend" settings for colorbars ---
    # These settings control how colors are displayed for data values that fall
    # outside the range of defined contour levels.
    extends: Tuple[Literal["neither", "both", "min", "max"], ...] = ("neither", "both", "min", "max")
    
    # Get a colormap. Using `plt.colormaps` is the modern approach (Matplotlib 3.5+).
    cmap_extended = plt.colormaps["winter"]
    # Set 'under' and 'over' colors for this colormap.
    cmap_extended.set_under("magenta")
    cmap_extended.set_over("yellow")
    # Note: `contourf` simply excludes masked or NaN regions; it draws nothing in them.
    # Therefore, setting `cmap_extended.set_bad("red")` would have no visible effect
    # for masked data within the contour plot itself.
    logging.info("Plot 3: Colormap 'winter' initialized with 'under'/'over' colors.")

    fig3, axs_grid = plt.subplots(2, 2, figsize=(12, 10), layout='constrained')
    fig3.suptitle("Contourf 'extend' Settings Demonstration", fontsize=16)

    # Loop through each subplot and each 'extend' setting.
    for ax, extend_setting in zip(axs_grid.ravel(), extends):
        cs_extended = ax.contourf(
            grid_x,
            grid_y,
            masked_z,
            explicit_levels, # Use the previously defined explicit levels
            cmap=cmap_extended,
            extend=extend_setting,
            origin=ORIGIN_SETTING,
        )
        # Add a colorbar for each subplot. `shrink` reduces its size.
        cbar_ax = fig3.colorbar(cs_extended, ax=ax, shrink=0.9, label="Z-value")
        ax.set_title(f"extend = '{extend_setting}'")
        # Limit the number of ticks on the axes for a cleaner look.
        ax.locator_params(nbins=4)
        ax.set_xlabel("X-coordinate")
        ax.set_ylabel("Y-coordinate")
        logging.info(f"Plot 3: Subplot with extend='{extend_setting}' created.")

    logging.info("All subplots generated. Displaying figures.")
    plt.show() # Display all generated figures. This call blocks execution until all plot windows are closed.
    logging.info("Contour and masking demonstration finished.")


if __name__ == "__main__":
    main()