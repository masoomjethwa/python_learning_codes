#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Polar Scatter Plot Demonstration
========================================

This script demonstrates how to create a scatter plot on a polar axis using Matplotlib.
It generates random data for angular positions, radial distances, marker sizes,
and colors, then visualizes these properties in a polar coordinate system.

The plot illustrates how:
- Marker size can be mapped to a radial dimension.
- Color can be mapped to an angular dimension, helping to verify the placement
  of scattered points.

This type of plot is useful for visualizing data with inherent angular or cyclical
components, such as directional measurements, phase relationships, or data
distributed around a central point.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from numpy.typing import NDArray


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
NUM_POINTS: int = 150  # Number of data points to generate for the scatter plot
RADIAL_SCALE: float = 2.0 # Max value for random radial distances
AREA_SCALE: float = 200.0 # Scaling factor for marker sizes
ALPHA_VALUE: float = 0.75 # Transparency (alpha) for scatter markers
COLORMAP_NAME: str = 'hsv' # Colormap to use for coloring points based on angle


def scatter_polar_demo() -> None:
    """
    Creates and displays a scatter plot on a polar coordinate system.

    This function generates synthetic data for `N` points, including:
    - `r` (radial distance): Random values between 0 and `RADIAL_SCALE`.
    - `theta` (angular position): Random values between 0 and $2\pi$ radians.
    - `area` (marker size): Randomly scaled based on `r` squared, creating visual variation.
    - `colors` (color mapping): Directly uses `theta` values, so color changes with angle.

    The plot uses the 'hsv' colormap to visually represent the angular position
    of each scattered point, and transparency is applied for better visualization

    of overlapping points.
    """
    print("Generating polar scatter plot demonstration...")

    # --- Data Generation ---
    # Generate `N` random radial distances (r).
    # These values will be between 0 and `RADIAL_SCALE`.
    r: NDArray[np.float64] = RADIAL_SCALE * np.random.rand(NUM_POINTS)
    
    # Generate `N` random angular positions (theta) in radians.
    # These values will be between 0 and $2\pi$.
    theta: NDArray[np.float64] = 2 * np.pi * np.random.rand(NUM_POINTS)
    
    # Calculate marker sizes (area).
    # The size is proportional to `r^2` and further scaled by `AREA_SCALE`
    # and another random factor for more visual variety.
    area: NDArray[np.float64] = AREA_SCALE * r**2 * np.random.rand(NUM_POINTS)
    
    # Set colors directly to the `theta` values.
    # When plotted with a colormap, this means points at different angles
    # will have different colors.
    colors: NDArray[np.float64] = theta

    # --- Plot Creation ---
    # Create a figure and add a polar subplot.
    # `plt.subplot(projection='polar')` is a concise way to create a polar axes.
    fig: Figure
    ax: Axes
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'projection': 'polar'})

    # Create the scatter plot on the polar axis.
    # `theta` and `r` define the position of each point.
    # `c=colors` maps the `colors` array to the colormap.
    # `s=area` sets the size of each marker.
    # `cmap` specifies the colormap to use (e.g., 'hsv' for a full color spectrum).
    # `alpha` sets the transparency of the markers.
    scatter_plot = ax.scatter(theta, r, c=colors, s=area, cmap=plt.colormaps[COLORMAP_NAME], alpha=ALPHA_VALUE)

    # Add a colorbar to indicate what the colors represent (the angle in this case).
    # The colorbar will automatically use the same colormap and normalization as the scatter plot.
    cbar = fig.colorbar(scatter_plot, ax=ax, orientation='vertical', pad=0.1)
    cbar.set_label('Angle (radians)')
    
    # Set the title of the plot.
    ax.set_title("Polar Scatter Plot: Size by Radius, Color by Angle", va='bottom', fontsize=14)

    # Display the plot.
    plt.show()
    print("Polar scatter plot displayed successfully.")


def main() -> None:
    """
    Main function to execute the polar scatter plot demonstration.
    """
    scatter_polar_demo()


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (`NDArray`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()