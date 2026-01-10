#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script serves as a comprehensive demonstration of combining contour plots,
filled contour plots, and image plotting within Matplotlib.
It emphasizes the critical role of the 'origin' and 'extent' keyword arguments
in `imshow` and `contour` to ensure correct spatial registration and desired
orientation of overlaid graphical elements.

For more detailed information on contour labelling, refer to `contour_demo.py`.
"""

# Standard library imports
import logging
from typing import Tuple, Union

# Third-party imports
# pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors # For colormap normalization

# Configure logging for informative output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def calculate_bivariate_normal_pdf(
    x_coords: np.ndarray,
    y_coords: np.ndarray,
    sigma_x: float = 1.0,
    sigma_y: float = 1.0,
    mu_x: float = 0.0,
    mu_y: float = 0.0,
    sigma_xy: float = 0.0, # Covariance, if not zero implies correlation
) -> np.ndarray:
    """
    Calculates the probability density function (PDF) of a bivariate normal distribution.

    This function replicates the behavior of the `matplotlib.mlab.bivariate_normal`
    function found in older Matplotlib versions, which is now deprecated.
    It supports correlation (non-zero `sigma_xy`).

    Args:
        x_coords (np.ndarray): A 2D NumPy array representing the X coordinates (e.g., from meshgrid).
        y_coords (np.ndarray): A 2D NumPy array representing the Y coordinates (e.g., from meshgrid).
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
    # Handle the case where sigmas are zero to prevent division by zero.
    # For a valid normal distribution, sigmas should ideally be positive.
    if sigma_x <= 0 or sigma_y <= 0:
        logging.warning("Standard deviation(s) are non-positive. Returning zeros for PDF.")
        return np.zeros_like(x_coords)
    
    rho = sigma_xy / (sigma_x * sigma_y)

    # Calculate the quadratic form in the exponent of the bivariate normal PDF
    z_quadratic_form = (
        (x_centered**2 / (sigma_x**2))
        + (y_centered**2 / (sigma_y**2))
        - (2 * rho * x_centered * y_centered / (sigma_x * sigma_y))
    )

    # Calculate the term in the denominator of the normalization constant
    discriminant = 1 - rho**2
    if discriminant <= 0:
        # This case implies perfect correlation or an invalid covariance matrix,
        # leading to a singular distribution. Returning zeros.
        logging.warning("Discriminant (1 - rho^2) is non-positive, indicating perfect correlation or invalid parameters. Returning zeros.")
        return np.zeros_like(x_coords)
        
    denominator_norm_constant = 2 * np.pi * sigma_x * sigma_y * np.sqrt(discriminant)

    # Calculate the PDF value
    return np.exp(-z_quadratic_form / (2 * discriminant)) / denominator_norm_constant


def main() -> None:
    """
    Generates and plots various combinations of contouring, filled contouring,
    and image plotting to demonstrate correct registration and orientation
    in Matplotlib. Each subplot illustrates a different aspect of plot
    combination and configuration.
    """
    logging.info("Starting contour and image plotting demonstration.")

    # Define the grid resolution. A larger delta makes it faster and
    # more clearly illustrates registration between image and contours.
    grid_delta: float = 0.5

    # Define the extent of the plot in data coordinates (left, right, bottom, top).
    plot_extent: Tuple[float, float, float, float] = (-3.0, 4.0, -4.0, 3.0)

    # Create 1D coordinate arrays based on the extent and delta.
    # Adding a small epsilon or `grid_delta` to the upper bound ensures the
    # endpoint is included, handling potential floating-point inaccuracies.
    x_coords = np.arange(plot_extent[0], plot_extent[1] + grid_delta, grid_delta)
    y_coords = np.arange(plot_extent[2], plot_extent[3] + grid_delta, grid_delta)

    # Create a 2D meshgrid from the 1D coordinate arrays.
    # `grid_x` and `grid_y` will have shape (len(y_coords), len(x_coords)).
    grid_x, grid_y = np.meshgrid(x_coords, y_coords)
    logging.info(f"Generated meshgrid with shape: {grid_x.shape}")

    # Generate the data (Z-values) by taking the difference of two bivariate normal distributions.
    # Z1 is centered at (0,0) with standard deviations (1.0, 1.0).
    gaussian_z1 = calculate_bivariate_normal_pdf(grid_x, grid_y, sigma_x=1.0, sigma_y=1.0, mu_x=0.0, mu_y=0.0)
    # Z2 is centered at (1,1) with standard deviations (1.5, 0.5).
    gaussian_z2 = calculate_bivariate_normal_pdf(grid_x, grid_y, sigma_x=1.5, sigma_y=0.5, mu_x=1.0, mu_y=1.0)
    
    # Combine the distributions by scaling their difference.
    combined_z = (gaussian_z1 - gaussian_z2) * 10
    logging.info(f"Combined Z-data generated. Min: {combined_z.min():.2f}, Max: {combined_z.max():.2f}")

    # Define contour levels.
    # The upper limit is slightly boosted (`+ 0.001`) to ensure the final level (1.6) is included.
    contour_levels = np.arange(-2.0, 1.6 + 0.001, 0.4)
    logging.debug(f"Contour levels: {contour_levels}")

    # Normalize the colormap based on the absolute maximum value of the data.
    # This ensures the color range is symmetric around zero.
    norm = mcolors.Normalize(vmax=np.abs(combined_z).max(), vmin=-np.abs(combined_z).max())
    # Choose a divergent colormap suitable for data with positive and negative values.
    cmap = cm.get_cmap("PRGn") # Using get_cmap for broader compatibility (older Matplotlib)
    # For Matplotlib 3.5+ prefer: cmap = matplotlib.colormaps["PRGn"]
    logging.debug(f"Colormap '{cmap.name}' and normalization set.")

    # Create a figure and a 2x2 grid of subplots (axes).
    fig, axs = plt.subplots(2, 2, figsize=(10, 8), layout='constrained')
    fig.suptitle("Contouring, Filled Contouring, and Image Plotting Combinations", fontsize=16)

    # --- Subplot 1: Filled Contours with Overlayed Lines ---
    ax1 = axs[0, 0]
    # `contourf` creates filled regions between contour levels.
    filled_contours_plot = ax1.contourf(
        grid_x, grid_y, combined_z, contour_levels, cmap=cmap, norm=norm
    )
    # Overlay contour lines on top of the filled contours.
    # Using `filled_contours_plot.levels` ensures the lines match the filled regions.
    line_contours_plot = ax1.contour(
        grid_x, grid_y, combined_z, filled_contours_plot.levels, colors="k"
    )
    # Set all contour lines (including negative ones) to solid style.
    for collection in line_contours_plot.collections:
        collection.set_linestyle("solid")

    # Add a thick green line for the zero contour level specifically.
    # This makes the boundary between positive and negative regions prominent.
    zero_contour_plot = ax1.contour(
        grid_x, grid_y, combined_z, levels=[0], colors="g", linewidths=2
    )
    ax1.set_title("Filled Contours with Overlayed Lines")
    ax1.set_xlabel("X-axis")
    ax1.set_ylabel("Y-axis")
    fig.colorbar(filled_contours_plot, ax=ax1, label="Z-value")

    # --- Subplot 2: Image with origin 'upper' and Overlayed Contours ---
    ax2 = axs[0, 1]
    # `imshow` displays `combined_z` as an image.
    # `extent` aligns the image with the data coordinates.
    # `origin="upper"` means the (0,0) index of the array is at the top-left of the image.
    ax2.imshow(combined_z, extent=plot_extent, cmap=cmap, norm=norm, origin="upper")
    
    # Overlay contours on the image. It's crucial that `origin` and `extent`
    # match `imshow` for correct registration.
    # Note: `contour` can sometimes reset axes limits after `imshow`.
    # Storing and restoring limits ensures the view remains consistent.
    current_xlim, current_ylim = ax2.get_xlim(), ax2.get_ylim()
    ax2.contour(
        combined_z,
        levels=contour_levels,
        colors="k",
        origin="upper",
        extent=plot_extent,
    )
    ax2.set_xlim(current_xlim)
    ax2.set_ylim(current_ylim)
    ax2.set_title("Image, Origin 'upper' + Contours")
    ax2.set_xlabel("X-axis")
    ax2.set_ylabel("Y-axis")

    # --- Subplot 3: Image with origin 'lower' and Overlayed Contours ---
    ax3 = axs[1, 0]
    # `origin="lower"` means the (0,0) index of the array is at the bottom-left of the image.
    ax3.imshow(combined_z, extent=plot_extent, cmap=cmap, norm=norm, origin="lower")
    
    current_xlim, current_ylim = ax3.get_xlim(), ax3.get_ylim()
    ax3.contour(
        combined_z,
        levels=contour_levels,
        colors="k",
        origin="lower",
        extent=plot_extent,
    )
    ax3.set_xlim(current_xlim)
    ax3.set_ylim(current_ylim)
    ax3.set_title("Image, Origin 'lower' + Contours")
    ax3.set_xlabel("X-axis")
    ax3.set_ylabel("Y-axis")

    # --- Subplot 4: Image with interpolation 'nearest' and Reversed Y-axis ---
    ax4 = axs[1, 1]
    # `interpolation="nearest"` shows the actual image pixels as distinct blocks,
    # rather than interpolating between them. This helps to visualize pixel centers.
    # Note that contour lines do not extend to the very edge of the box; this is because
    # Z values are defined at the center of each image pixel.
    image_plot = ax4.imshow(
        combined_z, interpolation="nearest", extent=plot_extent, cmap=cmap, norm=norm
    )
    
    current_xlim, current_ylim = ax4.get_xlim(), ax4.get_ylim()
    ax4.contour(
        combined_z,
        levels=contour_levels,
        colors="k",
        origin="image",  # `origin='image'` uses the rcParam 'image.origin' (which defaults to 'upper')
        extent=plot_extent,
    )
    ax4.set_xlim(current_xlim)
    ax4.set_ylim(current_ylim)

    # Explicitly invert the y-axis for this subplot.
    # `ax4.get_ylim()[::-1]` reverses the min/max tuple.
    ax4.set_ylim(ax4.get_ylim()[::-1])
    ax4.set_title("Image, 'nearest' Interp, Reversed Y-axis")
    ax4.set_xlabel("X-axis")
    ax4.set_ylabel("Y-axis")
    # Add a colorbar specifically for this image plot.
    fig.colorbar(image_plot, ax=ax4, label="Z-value")

    # Adjust layout to prevent overlapping titles/labels.
    # `fig.tight_layout()` is used with `layout='constrained'` in `plt.subplots`.
    # Alternatively, `fig.tight_layout(rect=[0, 0.03, 1, 0.95])` could be used
    # if `layout='constrained'` was not specified, to make space for `fig.suptitle`.
    
    logging.info("All subplots generated. Displaying figure.")
    plt.show() # Display the figure, blocking execution until closed.
    logging.info("Plotting demonstration finished.")


if __name__ == "__main__":
    main()