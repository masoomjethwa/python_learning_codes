#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Matplotlib Streamplot Demonstration
========================================

This script showcases the capabilities of Matplotlib's `streamplot` function,
which is used to visualize 2D vector fields. The demonstration highlights
several key features:

* **Varying streamline color:** Streamlines can be colored based on a scalar field,
    providing additional information about the vector field's properties.
* **Varying streamline density:** Control the number and distribution of streamlines
    to adjust the visual clutter and detail.
* **Varying streamline line width:** The thickness of streamlines can be mapped
    to a scalar quantity (e.g., the speed of the vector field), allowing for
    intuitive representation of magnitude.

This example is fundamental for visualizing fluid flow, electric fields,
magnetic fields, or any other 2D vector data.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from typing import Final, Tuple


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
# Grid parameters for the vector field.
Y_GRID_MIN: Final[float] = -3.0
Y_GRID_MAX: Final[float] = 3.0
X_GRID_MIN: Final[float] = -3.0
X_GRID_MAX: Final[float] = 3.0
GRID_POINTS: Final[int] = 100 # Number of points along each axis (100j for complex step)

# Plotting parameters for the first streamplot (colored by U component).
COLOR_STREAMPLOT_LINEWIDTH: Final[float] = 2.0
COLOR_STREAMPLOT_CMAP: Final[str] = 'autumn'
COLOR_STREAMPLOT_TITLE: Final[str] = 'Streamplot Colored by U Component'
COLORBAR_LABEL: Final[str] = 'U component'

# Plotting parameters for the two subplots.
SUBPLOT_FIGURE_SIZE: Final[Tuple[float, float]] = (12, 5)

# Plotting parameters for the density streamplot.
DENSITY_STREAMPLOT_DENSITY: Final[Tuple[float, float]] = (0.5, 1.0) # [x_density, y_density]
DENSITY_STREAMPLOT_TITLE: Final[str] = 'Streamplot with Varying Density'

# Plotting parameters for the linewidth streamplot.
LINEWIDTH_STREAMPLOT_DENSITY: Final[float] = 0.6
LINEWIDTH_STREAMPLOT_COLOR: Final[str] = 'k' # Black color
LINEWIDTH_STREAMPLOT_SCALE_FACTOR: Final[float] = 5.0 # Multiplier for linewidth
LINEWIDTH_STREAMPLOT_TITLE: Final[str] = 'Streamplot with Varying Line Width (Proportional to Speed)'


def demo_streamplot() -> None:
    """
    Demonstrates various features of Matplotlib's `streamplot` function.

    This function generates a synthetic 2D vector field and then creates
    three different streamplots to illustrate:
    1.  Streamlines colored by the U-component of the vector field.
    2.  Streamlines with varying density.
    3.  Streamlines with line width proportional to the magnitude (speed)
        of the vector field.
    """
    print("Starting streamplot demonstration...")

    # --- 1. Create a grid of points for the vector field ---
    # `np.mgrid` creates N-dimensional coordinate arrays.
    # `100j` specifies 100 points, including start and end.
    y_grid, x_grid = np.mgrid[
        Y_GRID_MIN:Y_GRID_MAX:complex(0, GRID_POINTS),
        X_GRID_MIN:X_GRID_MAX:complex(0, GRID_POINTS)
    ]

    # --- 2. Define the 2D vector field components (U and V) ---
    # These are arbitrary functions for demonstration purposes.
    u_component: np.ndarray = -1 - x_grid**2 + y_grid
    v_component: np.ndarray = 1 + x_grid - y_grid**2

    # --- 3. Calculate the speed (magnitude) of the vector field ---
    # Speed is used for scaling linewidth in one of the plots.
    speed: np.ndarray = np.sqrt(u_component**2 + v_component**2)

    # --- Plot 1: Streamplot colored by U component ---
    fig1: Figure = plt.figure(figsize=(10, 8)) # Create a separate figure for the first plot
    ax1_main: Axes = fig1.add_subplot(111) # Add a single subplot to this figure

    # Plot streamlines, coloring them based on the `u_component` values.
    # `linewidth` is fixed here.
    stream1 = ax1_main.streamplot(
        x_grid, y_grid, u_component, v_component,
        color=u_component,
        linewidth=COLOR_STREAMPLOT_LINEWIDTH,
        cmap=plt.colormaps[COLOR_STREAMPLOT_CMAP] # Use plt.colormaps for modern access
    )
    # Add a colorbar to interpret the coloring.
    cbar1: Colorbar = fig1.colorbar(stream1.lines, ax=ax1_main)
    cbar1.set_label(COLORBAR_LABEL)
    ax1_main.set_title(COLOR_STREAMPLOT_TITLE)
    ax1_main.set_xlabel("X-axis")
    ax1_main.set_ylabel("Y-axis")
    ax1_main.set_aspect('equal') # Ensure equal scaling for x and y axes
    ax1_main.grid(True, linestyle=':', alpha=0.6)


    # --- Plot 2 & 3: Streamplots with varying density and linewidth in subplots ---
    fig2: Figure
    ax2_density: Axes
    ax3_linewidth: Axes
    fig2, (ax2_density, ax3_linewidth) = plt.subplots(ncols=2, figsize=SUBPLOT_FIGURE_SIZE)

    # Subplot 2: Streamplot with varying density.
    # `density` can be a scalar (uniform density) or a 2-element sequence (x_density, y_density).
    ax2_density.streamplot(
        x_grid, y_grid, u_component, v_component,
        density=DENSITY_STREAMPLOT_DENSITY
    )
    ax2_density.set_title(DENSITY_STREAMPLOT_TITLE)
    ax2_density.set_xlabel("X-axis")
    ax2_density.set_ylabel("Y-axis")
    ax2_density.set_aspect('equal')
    ax2_density.grid(True, linestyle=':', alpha=0.6)

    # Subplot 3: Streamplot with line width proportional to speed.
    # Calculate linewidths: scale `speed` by a factor and normalize by max speed.
    # Add a small epsilon to `speed.max()` to prevent division by zero if all speeds are 0.
    linewidths: np.ndarray = LINEWIDTH_STREAMPLOT_SCALE_FACTOR * speed / (speed.max() + np.finfo(float).eps)
    ax3_linewidth.streamplot(
        x_grid, y_grid, u_component, v_component,
        density=LINEWIDTH_STREAMPLOT_DENSITY,
        color=LINEWIDTH_STREAMPLOT_COLOR,
        linewidth=linewidths
    )
    ax3_linewidth.set_title(LINEWIDTH_STREAMPLOT_TITLE)
    ax3_linewidth.set_xlabel("X-axis")
    ax3_linewidth.set_ylabel("Y-axis")
    ax3_linewidth.set_aspect('equal')
    ax3_linewidth.grid(True, linestyle=':', alpha=0.6)

    # Adjust layout to prevent subplots from overlapping.
    fig2.tight_layout()

    # Display all generated plots.
    plt.show()
    print("Streamplot demonstration complete.")


def main() -> None:
    """
    Main function to execute the streamplot demonstration.
    """
    try:
        demo_streamplot()
    except Exception as e:
        print(f"An error occurred during the streamplot demonstration: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer for full type hint compatibility.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run. "
                 "Please upgrade your Python installation for optimal type checking.")
    
    main()