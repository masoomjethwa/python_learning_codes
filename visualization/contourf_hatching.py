#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script demonstrates the creation of contour plots with advanced features
like hatching and legends in Matplotlib. It showcases how to:
- Generate 2D data suitable for contour plotting.
- Apply different hatch patterns to filled contour regions (`contourf`).
- Create and customize legends for contour plots based on hatch patterns.
"""

# Standard library imports
import logging
from typing import NoReturn, Tuple

# Third-party imports
# pip install numpy matplotlib
import matplotlib.pyplot as plt
import numpy as np

# Configure logging for informative output
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Global Constants for Plotting and Data Generation ---
# Number of points along the x-axis for data generation
NUM_X_POINTS: int = 150
# Number of points along the y-axis for data generation
NUM_Y_POINTS: int = 120
# X-axis range (start, end)
X_RANGE: Tuple[float, float] = (-3.0, 5.0)
# Y-axis range (start, end)
Y_RANGE: Tuple[float, float] = (-3.0, 5.0)


def generate_data() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Generates sample 2D data (X, Y, Z) suitable for contour plots.
    The Z values are derived from a simple mathematical function: `Z = cos(X) + sin(Y)`.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray]:
            A tuple containing three NumPy arrays:
            - grid_x (np.ndarray): The 2D array of x-coordinates (from meshgrid).
            - grid_y (np.ndarray): The 2D array of y-coordinates (from meshgrid).
            - grid_z (np.ndarray): The 2D array of Z-values (function output).
    """
    logging.info(f"Generating data for contour plots with X range {X_RANGE} and Y range {Y_RANGE}.")

    # Create 1D arrays for x and y coordinates.
    # `np.linspace` generates evenly spaced numbers over a specified interval.
    x_1d: np.ndarray = np.linspace(X_RANGE[0], X_RANGE[1], NUM_X_POINTS)
    y_1d: np.ndarray = np.linspace(Y_RANGE[0], Y_RANGE[1], NUM_Y_POINTS)

    # Create a 2D meshgrid from the 1D coordinate arrays.
    # `grid_x` will have rows of x_1d values, and `grid_y` will have columns of y_1d values.
    # Both will have shape (NUM_Y_POINTS, NUM_X_POINTS).
    grid_x, grid_y = np.meshgrid(x_1d, y_1d)

    # Generate z values using the bivariate function `cos(x) + sin(y)`.
    # NumPy applies trigonometric functions element-wise to the meshgrid arrays.
    grid_z: np.ndarray = np.cos(grid_x) + np.sin(grid_y)

    logging.info(f"Data generated. Z-values shape: {grid_z.shape}.")
    return grid_x, grid_y, grid_z


def plot_hatched_contours(grid_x: np.ndarray, grid_y: np.ndarray, grid_z: np.ndarray) -> None:
    """
    Creates a filled contour plot (`contourf`) with specified hatch patterns
    and a colorbar. Hatching visually distinguishes regions without relying solely on color.

    Args:
        grid_x (np.ndarray): The 2D array of x-coordinates.
        grid_y (np.ndarray): The 2D array of y-coordinates.
        grid_z (np.ndarray): The 2D array of Z-values for contour plotting.
    """
    logging.info("Plotting: Contoured plot with hatches and colorbar.")
    plt.figure(figsize=(8, 6)) # Create a new figure for this plot

    # `contourf` generates filled regions.
    # `hatches` takes a list of hatch patterns. Matplotlib cycles through them.
    # `cmap` sets the colormap. `plt.get_cmap('gray')` gets a grayscale colormap.
    # `extend='both'` means colors/patterns will be applied to data values
    # below the lowest contour level and above the highest.
    # `alpha=0.5` adds transparency, allowing underlying elements (if any) to show through.
    cs = plt.contourf(
        grid_x, grid_y, grid_z,
        hatches=['-', '/', '\\', '//'], # List of hatch patterns to cycle through
        cmap=plt.get_cmap('gray'),     # Use a grayscale colormap
        extend='both',                 # Show extensions for values outside min/max levels
        alpha=0.5                      # Semi-transparent filled regions
    )

    # Add a colorbar to interpret the Z-values.
    plt.colorbar(cs, label="Z-value")
    plt.title("Filled Contour Plot with Hatches and Colorbar")
    plt.xlabel("X-coordinate")
    plt.ylabel("Y-coordinate")
    plt.grid(True, linestyle=':', alpha=0.7) # Add a subtle grid
    plt.tight_layout() # Adjust layout to prevent overlap


def plot_hatched_contours_legend(grid_x: np.ndarray, grid_y: np.ndarray, grid_z: np.ndarray) -> None:
    """
    Creates a contour plot with hatching and a legend. This demonstrates
    how to associate hatch patterns with legend entries for clarity.

    Args:
        grid_x (np.ndarray): The 2D array of x-coordinates.
        grid_y (np.ndarray): The 2D array of y-coordinates.
        grid_z (np.ndarray): The 2D array of Z-values for contour plotting.
    """
    logging.info("Plotting: Contoured plot with hatches and legend.")
    plt.figure(figsize=(8, 6)) # Create a new figure

    num_levels: int = 6 # Number of contour levels to use

    # Plot contour lines first.
    # `colors='black'` makes all lines black. `linestyles='-'` ensures solid lines.
    plt.contour(grid_x, grid_y, grid_z, num_levels, colors='black', linestyles='-')

    # Plot filled contours *without* color, but *with* hatching.
    # `colors='none'` ensures no fill color, only hatches.
    # `hatches` provides a list of patterns. `None` in the list means no hatch for that level.
    # `extend='lower'` means only an 'under' extension will be shown in the colorbar (if used),
    # and the lowest level will be hatched.
    cs = plt.contourf(
        grid_x, grid_y, grid_z, num_levels,
        colors='none', # Important: set colors to 'none' if only hatches are desired
        hatches=['.', '/', '\\', None, '\\\\', '*'], # Cycle through these hatch patterns
        extend='lower' # Show extension only for values below the lowest level
    )

    # Create a legend for the contour set.
    # `cs.legend_elements()` automatically generates a list of patch artists
    # and corresponding labels based on the `contourf`'s levels and hatches.
    artists, labels = cs.legend_elements()
    # `handleheight=2` makes the legend handles taller for better visibility of hatches.
    plt.legend(artists, labels, handleheight=2, title="Z-value Ranges")
    
    plt.title("Filled Contour Plot with Hatches and Legend")
    plt.xlabel("X-coordinate")
    plt.ylabel("Y-coordinate")
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.tight_layout() # Adjust layout to prevent overlap


def main() -> NoReturn:
    """
    Main function to orchestrate the generation of data and the display of
    various contour plots demonstrating hatching and legend integration.
    """
    logging.info("Starting main execution for contour hatching demonstration.")

    # 1. Generate the 2D data (X, Y, Z)
    x_data, y_data, z_data = generate_data()

    # 2. Plot the first example: hatched contours with a colorbar.
    plot_hatched_contours(x_data, y_data, z_data)

    # 3. Plot the second example: hatched contours with a legend.
    plot_hatched_contours_legend(x_data, y_data, z_data)

    # 4. Display all generated plots. This call blocks execution until all
    #    Matplotlib figure windows are closed by the user.
    logging.info("All plots generated. Displaying figures. Close windows to exit.")
    plt.show()
    logging.info("Contour hatching demonstration finished.")


if __name__ == "__main__":
    # This conditional block ensures that `main()` is called only when the script is
    # executed directly (e.g., `python script_name.py`), not when imported as a module.
    main()