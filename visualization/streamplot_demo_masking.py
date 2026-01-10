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
from typing import Final, Tuple, NoReturn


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


def generate_vector_field(
    window: float = GRID_WIDTH, grid_size: int = GRID_POINTS
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Generates 2D meshgrid coordinates and components (U, V) for a sample vector field.

    Parameters:
        window (float): The extent of the grid in both x and y directions,
                        from -`window` to +`window`. Defaults to `GRID_WIDTH`.
        grid_size (int): The number of points along each axis of the grid.
                         Defaults to `GRID_POINTS`.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
            A tuple containing:
            - `x_grid`: 2D NumPy array for X-coordinates.
            - `y_grid`: 2D NumPy array for Y-coordinates.
            - `u_component`: 2D NumPy array for the U (horizontal) component of the vector field.
            - `v_component`: 2D NumPy array for the V (vertical) component of the vector field.
    """
    # Create 2D coordinate arrays using `np.mgrid`.
    # `complex(grid_size)` ensures that `grid_size` points are generated,
    # including both start and end points.
    y_grid, x_grid = np.mgrid[
        -window:window:complex(0, grid_size),
        -window:window:complex(0, grid_size)
    ]

    # Define the vector field components based on x and y coordinates.
    # These are arbitrary mathematical functions for demonstration.
    u_component: np.ndarray = -1 - x_grid**2 + y_grid
    v_component: np.ndarray = 1 + x_grid - y_grid**2
    
    return x_grid, y_grid, u_component, v_component


def create_mask(shape: Tuple[int, int], mask_region: Tuple[int, int, int, int]) -> np.ndarray:
    """
    Creates a 2D boolean mask array for a given shape, setting a specified
    rectangular region to `True` (masked).

    Parameters:
        shape (Tuple[int, int]): The (rows, columns) shape of the array for which
                                 the mask is to be created.
        mask_region (Tuple[int, int, int, int]): A tuple defining the
                                                 (row_start, row_end, col_start, col_end)
                                                 indices of the rectangular region to mask.

    Returns:
        np.ndarray: A boolean NumPy array of the specified `shape`, where `True`
                    indicates a masked (invalid) point and `False` indicates a valid point.
    """
    # Initialize a mask array with all `False` (unmasked).
    mask: np.ndarray = np.zeros(shape, dtype=bool)
    
    # Unpack the mask region coordinates.
    r_start, r_end, c_start, c_end = mask_region
    
    # Set the specified rectangular region to `True` (masked).
    mask[r_start:r_end, c_start:c_end] = True
    
    return mask


def plot_streamplot_with_mask(
    x: np.ndarray, y: np.ndarray, u: np.ma.MaskedArray, v: np.ndarray, mask: np.ndarray
) -> NoReturn:
    """
    Generates and displays a streamplot, demonstrating how streamlines
    skip regions defined by a mask or containing NaN values.

    An overlay image highlights the masked region for visual confirmation.

    Parameters:
        x (np.ndarray): 2D NumPy array of X-coordinates for the grid.
        y (np.ndarray): 2D NumPy array of Y-coordinates for the grid.
        u (np.ma.MaskedArray): The U (horizontal) component of the vector field,
                               which is a `MaskedArray` potentially containing
                               both boolean masks and NaN values.
        v (np.ndarray): The V (vertical) component of the vector field.
        mask (np.ndarray): The original boolean mask array (used for the overlay
                           visualization, not directly for streamplot's masking).
    """
    print("Plotting streamplot...")
    fig: Figure
    ax: Axes
    fig, ax = plt.subplots(figsize=FIGURE_SIZE)

    # Plot streamlines. `streamplot` automatically respects the mask and NaNs
    # within the `u` (or `v`) `MaskedArray`.
    ax.streamplot(
        x, y, u, v,
        color=STREAMPLOT_COLOR,
        linewidth=1.0, # Fixed linewidth for clarity in this demo
        arrowsize=1.5, # Adjust arrow size for better visibility
        density=1.5    # Adjust density for a clearer flow pattern
    )

    # Overlay the mask as a semi-transparent gray image.
    # `~mask` inverts the mask: `True` (masked regions) become `False` (transparent in grayscale),
    # and `False` (unmasked regions) become `True` (visible gray).
    # `extent` aligns the image with the data coordinates.
    # `origin="lower"` ensures the image origin matches the plot's origin.
    ax.imshow(
        ~mask,
        extent=(x.min(), x.max(), y.min(), y.max()),
        alpha=MASK_OVERLAY_ALPHA,
        interpolation="nearest", # Use 'nearest' for sharp mask edges
        cmap=get_cmap(MASK_OVERLAY_CMAP), # Access colormap using get_cmap
        origin="lower",
    )

    # Set plot titles and labels.
    ax.set_title(PLOT_TITLE)
    ax.set_xlabel(X_LABEL)
    ax.set_ylabel(Y_LABEL)
    ax.set_aspect('equal', adjustable='box') # Ensure proper aspect ratio
    ax.grid(True, linestyle=':', alpha=0.7) # Add a subtle grid

    # Adjust layout to prevent elements from overlapping.
    plt.tight_layout()

    # Display the plot. `plt.show()` blocks execution until the window is closed.
    plt.show()
    print("Plot display complete.")


def main() -> NoReturn:
    """
    Main function to orchestrate the streamplot demonstration with masking.
    It generates the vector field, creates and applies masks, and then plots the result.
    """
    print("--- Starting Streamplot with Masking Demo ---")

    # --- 1. Generate the 2D vector field ---
    x_grid, y_grid, u_field, v_field = generate_vector_field(
        window=GRID_WIDTH, grid_size=GRID_POINTS
    )

    # --- 2. Create a square mask region ---
    # This region will be explicitly masked in the `u_field`.
    mask_area: Tuple[int, int, int, int] = (MASK_START_INDEX, MASK_END_INDEX, MASK_START_INDEX, MASK_END_INDEX)
    mask: np.ndarray = create_mask(u_field.shape, mask_area)

    # --- 3. Convert U field to a masked array and apply the mask ---
    # `np.ma.array` creates a masked array from `u_field` and applies `mask`.
    u_masked: np.ma.MaskedArray = np.ma.array(u_field, mask=mask)

    # --- 4. Assign NaN values to a different corner region ---
    # This demonstrates that `streamplot` also skips over NaN values.
    # This directly modifies the data within the masked array.
    u_masked[:NAN_REGION_END_INDEX, :NAN_REGION_END_INDEX] = np.nan

    # --- 5. Plot the streamplot with the masked data ---
    plot_streamplot_with_mask(x_grid, y_grid, u_masked, v_field, mask)

    print("--- Streamplot with Masking Demo Finished ---")
    sys.exit(0) # Explicitly exit after the demo is complete


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer for full type hint compatibility.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run. "
                 "Please upgrade your Python installation for optimal type checking.")
    
    # Run the main function.
    main()