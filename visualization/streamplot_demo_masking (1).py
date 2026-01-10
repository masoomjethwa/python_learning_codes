#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Matplotlib Streamplot with Masking Demo
========================================

This script demonstrates the behavior of `matplotlib.pyplot.streamplot`
when dealing with masked regions and NaN (Not a Number) values in the
vector field data. Streamlines are designed to automatically skip over
these invalid data points, allowing for visualization of vector fields
with discontinuities or missing information.

Key features demonstrated:
- Creation of a 2D vector field.
- Application of a boolean mask to a portion of the vector field data.
- Introduction of NaN values to another part of the data.
- Plotting streamlines that correctly bypass masked and NaN regions.
- Visualizing the masked region for clarity.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from typing import Final, Tuple


# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
import numpy.ma as ma # Explicitly import numpy.ma for masked arrays
from matplotlib.figure import Figure
from matplotlib.axes import Axes
from matplotlib.cm import get_cmap # For accessing colormaps


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
# Grid parameters for the vector field.
GRID_WIDTH: Final[float] = 3.0
GRID_POINTS: Final[int] = 100  # Number of points along each axis (100j for complex step)

# Masking parameters.
MASK_START_INDEX: Final[int] = 40
MASK_END_INDEX: Final[int] = 60
NAN_REGION_END_INDEX: Final[int] = 20

# Plotting parameters.
STREAMPLOT_COLOR: Final[str] = 'red'
MASK_OVERLAY_ALPHA: Final[float] = 0.5
MASK_OVERLAY_CMAP: Final[str] = 'gray' # Colormap for the mask overlay
PLOT_TITLE: Final[str] = "Streamplot with Masked and NaN Regions"
X_LABEL: Final[str] = "X-axis"
Y_LABEL: Final[str] = "Y-axis"
FIGURE_SIZE: Final[Tuple[float, float]] = (8, 7) # Adjusted figure size for better aspect


def demo_masked_streamplot() -> None:
    """
    Demonstrates streamplot functionality with masked and NaN data.

    This function generates a sample 2D vector field (u, v components),
    applies a boolean mask to a square region within the 'u' component,
    sets another region of 'u' to NaN, and then plots streamlines.
    The masked/NaN regions are visually highlighted to show that streamlines
    avoid these areas.
    """
    print("Starting streamplot demonstration with masking...")

    # --- 1. Create a grid of points for the vector field ---
    # `np.mgrid` creates N-dimensional coordinate arrays.
    # `100j` specifies 100 points, including start and end, for complex step.
    y_grid: np.ndarray
    x_grid: np.ndarray
    y_grid, x_grid = np.mgrid[
        -GRID_WIDTH:GRID_WIDTH:complex(0, GRID_POINTS),
        -GRID_WIDTH:GRID_WIDTH:complex(0, GRID_POINTS)
    ]

    # --- 2. Define the 2D vector field components (U and V) ---
    # These are arbitrary functions for demonstration purposes.
    u_component: np.ndarray = -1 - x_grid**2 + y_grid
    v_component: np.ndarray = 1 + x_grid - y_grid**2

    # --- 3. Create a mask and apply it to the U component ---
    # The mask is a square region where streamlines should not appear.
    mask: np.ndarray = np.zeros(u_component.shape, dtype=bool)
    mask[MASK_START_INDEX:MASK_END_INDEX, MASK_START_INDEX:MASK_END_INDEX] = True

    # Convert u_component to a MaskedArray, applying the created boolean mask.
    u_masked: np.ma.MaskedArray = ma.array(u_component, mask=mask)

    # --- 4. Set some values to NaN to demonstrate handling of NaNs ---
    # Streamplot should also skip regions containing NaN values.
    u_masked[:NAN_REGION_END_INDEX, :NAN_REGION_END_INDEX] = np.nan

    # --- 5. Create the plot ---
    fig: Figure
    ax: Axes
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)

    # Plot streamlines.
    # `u_masked` contains both the boolean mask and NaN values.
    # Streamplot inherently handles both, skipping regions where data is invalid.
    ax.streamplot(
        x_grid, y_grid, u_masked, v_component,
        color=STREAMPLOT_COLOR,
        linewidth=1.0, # Fixed linewidth for clarity in this demo
        arrowsize=1.5, # Adjust arrow size for better visibility
        density=1.5    # Adjust density for a clearer flow pattern
    )

    # --- 6. Overlay the mask as a semi-transparent gray image ---
    # This visually indicates the regions where the streamlines are absent due to the mask.
    # `~mask` inverts the mask, so the masked region (True) becomes False (transparent in grayscale),
    # and the unmasked region (False) becomes True (visible gray).
    ax.imshow(
        ~mask,
        extent=(x_grid.min(), x_grid.max(), y_grid.min(), y_grid.max()),
        alpha=MASK_OVERLAY_ALPHA,
        interpolation='nearest',
        cmap=get_cmap(MASK_OVERLAY_CMAP) # Use get_cmap for better practice
    )

    # --- 7. Set plot titles, labels, and other aesthetics ---
    ax.set_title(PLOT_TITLE)
    ax.set_xlabel(X_LABEL)
    ax.set_ylabel(Y_LABEL)
    ax.set_aspect('equal', adjustable='box') # Ensure proper aspect ratio
    ax.grid(True, linestyle=':', alpha=0.7) # Add a subtle grid

    # --- 8. Display the plot ---
    plt.show()
    print("Streamplot demonstration with masking complete.")


def main() -> None:
    """
    Main function to execute the masked streamplot demonstration.
    Handles potential exceptions during execution.
    """
    try:
        demo_masked_streamplot()
    except Exception as e:
        print(f"An unexpected error occurred during the demonstration: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # A basic check for required libraries if this were a production script,
    # but for a demo, a simple `try...except` for the main function is sufficient.
    main()