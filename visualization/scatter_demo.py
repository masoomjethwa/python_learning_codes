#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Matplotlib Random Scatter Plot Demo
========================================

This script provides a simple demonstration of creating a scatter plot
using Matplotlib and NumPy. It generates random data for X and Y coordinates,
as well as corresponding random colors and sizes for each point.

The scatter plot visualizes these random data points, with their appearance
(size and color) also determined randomly, offering a basic yet illustrative
example of multivariate data visualization. A color bar is included to
interpret the color mapping.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from typing import Tuple, Final


# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes
from matplotlib.colorbar import Colorbar # For type hinting the colorbar object


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
DEFAULT_N_POINTS: Final[int] = 50 # Default number of random points to generate
MIN_RADIUS_MULTIPLIER: Final[float] = 5.0 # Min multiplier for random radius generation
MAX_RADIUS_MULTIPLIER: Final[float] = 20.0 # Max multiplier for random radius generation
ALPHA_VALUE: Final[float] = 0.6 # Transparency of the scatter points
COLORMAP_NAME: Final[str] = 'viridis' # Colormap to use for scatter points


def generate_scatter_data(n_points: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Generates synthetic random data suitable for a scatter plot.

    The data includes X and Y coordinates, color values, and sizes for `n_points`
    individual data points.

    Parameters:
        n_points (int): The number of data points to generate.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
            A tuple containing four NumPy arrays:
            - `x`: Array of random X-coordinates (uniform distribution between 0 and 1).
            - `y`: Array of random Y-coordinates (uniform distribution between 0 and 1).
            - `colors`: Array of random color values (uniform distribution between 0 and 1),
                        which will be mapped to a colormap.
            - `sizes`: Array of random sizes for each point. These are calculated as
                       $\pi * (R^2)$, where $R$ is a random radius scaled to make
                       points visibly different.
    """
    # Generate N random X-coordinates between 0 and 1.
    x: np.ndarray = np.random.rand(n_points)
    
    # Generate N random Y-coordinates between 0 and 1.
    y: np.ndarray = np.random.rand(n_points)
    
    # Generate N random values for color mapping (typically between 0 and 1).
    colors: np.ndarray = np.random.rand(n_points)
    
    # Generate N random sizes. `np.random.rand(n_points)` generates values between 0 and 1.
    # These are then scaled and squared (multiplied by pi) to represent area,
    # making visual size differences more pronounced.
    sizes: np.ndarray = np.pi * (np.random.uniform(MIN_RADIUS_MULTIPLIER, MAX_RADIUS_MULTIPLIER, n_points)) ** 2
    
    return x, y, colors, sizes


def plot_scatter(x: np.ndarray, y: np.ndarray, colors: np.ndarray, sizes: np.ndarray) -> None:
    """
    Creates and displays a scatter plot with randomly generated data.

    The points are positioned by `x` and `y`, their color is determined by `colors`
    (mapped through a colormap), and their visual size is set by `sizes`.
    The plot includes labels, a title, a color bar, and a grid.

    Parameters:
        x (np.ndarray): NumPy array of X-coordinates for the scatter points.
        y (np.ndarray): NumPy array of Y-coordinates for the scatter points.
        colors (np.ndarray): NumPy array of values used to map to colors for each point.
        sizes (np.ndarray): NumPy array of sizes (area) for each scatter point.
    """
    # Create a new figure and a set of subplots.
    fig: Figure, ax: Axes = plt.subplots(figsize=(9, 7))

    # Create the scatter plot.
    # - `s`: Specifies the size of each marker in points^2.
    # - `c`: Specifies the color value for each point. These values are mapped by `cmap`.
    # - `alpha`: Sets the transparency of the markers (0.0 fully transparent, 1.0 fully opaque).
    # - `cmap`: The colormap to use for mapping `c` values to colors.
    scatter = ax.scatter(x, y, s=sizes, c=colors, alpha=ALPHA_VALUE, cmap=COLORMAP_NAME)

    # Set the X-axis label.
    ax.set_xlabel("X-coordinate")
    # Set the Y-axis label.
    ax.set_ylabel("Y-coordinate")
    # Set the title of the plot.
    ax.set_title("Randomly Generated Scatter Plot")
    
    # Add a color bar to interpret the `colors` mapping.
    # `scatter` is the mappable object for the color bar.
    cbar: Colorbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label("Random Color Value") # Label for the color bar

    # Enable grid for better readability.
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # Adjust layout to prevent labels from overlapping.
    fig.tight_layout()

    # Display the plot.
    plt.show()


def main() -> None:
    """
    Main function to execute the random scatter plot demonstration.
    Generates data and then calls the plotting function.
    """
    print("--- Starting Random Scatter Plot Demo ---")

    # Define the number of points to generate.
    n_points_to_plot: int = DEFAULT_N_POINTS

    # Generate the random data.
    print(f"Generating {n_points_to_plot} random data points...")
    x_vals, y_vals, color_vals, size_vals = generate_scatter_data(n_points_to_plot)

    # Print a sample of generated data (e.g., first 5 points).
    print("\nSample of generated data (first 5 points):")
    for i in range(min(5, n_points_to_plot)):
        print(f"  Point {i+1}: X={x_vals[i]:.2f}, Y={y_vals[i]:.2f}, Color={color_vals[i]:.2f}, Size={size_vals[i]:.2f}")

    try:
        # Plot the generated data.
        plot_scatter(x_vals, y_vals, color_vals, size_vals)
    except Exception as e:
        print(f"An error occurred during plotting: {e}", file=sys.stderr)
        sys.exit(1)

    print("\n--- Random Scatter Plot Demo Complete ---")


if __name__ == "__main__":
    # Check for minimum Python version requirement (3.9+ for built-in generic types)
    if sys.version_info < (3, 9):
        sys.exit("This script requires Python 3.9 or newer to run. "
                 "Please upgrade your Python installation.")

    main()