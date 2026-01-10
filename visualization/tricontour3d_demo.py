#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
====================================================
Matplotlib 3D Contour Plot on Unstructured Triangular Grid
====================================================

This script demonstrates how to create a 3D contour plot on an unstructured
triangular grid using Matplotlib and NumPy. It involves:

1.  **Generating a Polar Grid:** Creating a set of points arranged in a
    polar fashion, with staggered angles for better triangulation.
2.  **Defining a Scalar Field:** Calculating a scalar value (z) for each
    point on the grid based on its (x, y) coordinates.
3.  **Triangulation and Masking:** Constructing a `matplotlib.tri.Triangulation`
    object from the unstructured points and applying a mask to exclude
    triangles within a specified minimum radius from the origin. This
    demonstrates handling of irregular domains or missing data.
4.  **3D Contour Plotting:** Visualizing the scalar field using `ax.tricontour`
    on the 3D axes, showing contour lines over the triangulated surface.

This example is particularly useful for visualizing scalar data defined
on irregular or non-rectangular meshes, common in fields like
computational fluid dynamics, finite element analysis, or geospatial data.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
import math
from typing import Tuple, Final


# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.tri as tri # Explicitly import tri for triangulation
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D # Required for 3D projection
from matplotlib.colorbar import Colorbar # For type hinting


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
# Parameters for generating the polar grid
N_ANGLES: Final[int] = 48        # Number of angular divisions
N_RADII: Final[int] = 8          # Number of radial divisions
MIN_RADIUS_GENERATE: Final[float] = 0.25 # Minimum radius for point generation

# Parameters for masking
MASK_MIN_RADIUS: Final[float] = 0.25 # Radius threshold for masking triangles

# Plotting parameters
PLOT_TITLE: Final[str] = "3D Contour Plot on Unstructured Triangular Grid"
COLORMAP_NAME: Final[str] = "viridis"
COLORBAR_LABEL: Final[str] = "Scalar Value (z)"
FIGURE_SIZE: Final[Tuple[float, float]] = (10, 8) # Width, Height in inches


def generate_polar_grid(
    n_angles: int = N_ANGLES,
    n_radii: int = N_RADII,
    min_radius_gen: float = MIN_RADIUS_GENERATE,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Generates coordinates (x, y) for a polar grid and a corresponding scalar field (z).

    The grid points are arranged in concentric circles with angles slightly
    staggered for alternate radii to create an unstructured, yet organized, mesh.

    Parameters:
        n_angles (int): The number of angular divisions (points per circle).
                        Defaults to `N_ANGLES`.
        n_radii (int): The number of radial divisions (concentric circles).
                       Defaults to `N_RADII`.
        min_radius_gen (float): The minimum radius for generating points.
                                Points will be generated from `min_radius_gen`
                                up to a maximum radius (0.95).
                                Defaults to `MIN_RADIUS_GENERATE`.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray]: A tuple containing three 1D NumPy arrays:
                                                   - `x`: X-coordinates of the grid points.
                                                   - `y`: Y-coordinates of the grid points.
                                                   - `z`: Scalar values at each (x, y) point.
    """
    # Generate radii linearly spaced from min_radius_gen to 0.95.
    radii: np.ndarray = np.linspace(min_radius_gen, 0.95, n_radii)
    
    # Generate angles for each radius. `endpoint=False` prevents duplication of 0 and 2*pi.
    angles: np.ndarray = np.linspace(0, 2 * math.pi, n_angles, endpoint=False)
    
    # Repeat angles for each radius, creating a 2D array (n_angles, n_radii).
    angles = np.repeat(angles[:, np.newaxis], n_radii, axis=1)
    
    # Stagger alternate radii's angles to create an unstructured grid.
    # This helps in creating a more natural triangulation.
    angles[:, 1::2] += math.pi / n_angles

    # Convert polar coordinates (radii, angles) to Cartesian coordinates (x, y).
    # `.flatten()` converts the 2D arrays into 1D arrays of points.
    x: np.ndarray = (radii * np.cos(angles)).flatten()
    y: np.ndarray = (radii * np.sin(angles)).flatten()
    
    # Define a scalar field `z` based on the polar coordinates.
    # This function creates interesting contours.
    z: np.ndarray = (np.cos(radii) * np.cos(angles * 3.0)).flatten()
    
    return x, y, z


def create_masked_triangulation(
    x: np.ndarray, y: np.ndarray, mask_radius: float
) -> tri.Triangulation:
    """
    Creates a `matplotlib.tri.Triangulation` object from given (x, y) points
    and applies a mask to triangles whose centroids fall within a specified radius.

    This effectively creates a "hole" in the triangulation.

    Parameters:
        x (np.ndarray): 1D NumPy array of x-coordinates of the points.
        y (np.ndarray): 1D NumPy array of y-coordinates of the points.
        mask_radius (float): The radius threshold. Triangles whose centroids
                             are closer than this radius to the origin (0,0)
                             will be masked out.

    Returns:
        tri.Triangulation: A `Triangulation` object with the specified triangles masked.
    """
    print(f"Creating triangulation and masking triangles within radius {mask_radius}...")
    # Create the Triangulation object from the x and y coordinates.
    triang: tri.Triangulation = tri.Triangulation(x, y)

    # Calculate the centroids (mean x and y) for each triangle.
    # `triang.triangles` gives the indices of the three vertices for each triangle.
    x_mid: np.ndarray = x[triang.triangles].mean(axis=1)
    y_mid: np.ndarray = y[triang.triangles].mean(axis=1)

    # Create a boolean mask: True for triangles whose centroids are inside `mask_radius`.
    mask: np.ndarray = (x_mid**2 + y_mid**2) < mask_radius**2
    
    # Apply the mask to the triangulation.
    triang.set_mask(mask)
    print(f"Masked {np.sum(mask)} out of {len(triang.triangles)} triangles.")
    
    return triang


def plot_tricontour_3d(triang: tri.Triangulation, z: np.ndarray) -> None:
    """
    Plots a 3D contour plot of a scalar field `z` over an unstructured
    triangular grid defined by `triang`.

    Parameters:
        triang (tri.Triangulation): The `Triangulation` object defining the mesh.
        z (np.ndarray): A 1D NumPy array of scalar values corresponding to
                        the points in the triangulation.
    """
    print("Plotting 3D contours...")
    # Create a new figure.
    fig: Figure = plt.figure(figsize=FIGURE_SIZE)
    
    # Add a 3D subplot.
    ax: Axes3D = fig.add_subplot(projection="3d")

    # Plot the 3D contour lines.
    # `tricontour` is used for contour plots on unstructured triangular grids.
    contour = ax.tricontour(triang, z, cmap=get_cmap(COLORMAP_NAME))

    # Set plot title and axis labels.
    ax.set_title(PLOT_TITLE)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z") # Z-axis label for 3D plot

    # Add a color bar to interpret the contour levels.
    cbar: Colorbar = fig.colorbar(contour, ax=ax, shrink=0.5, aspect=5, label=COLORBAR_LABEL)

    # Adjust layout to prevent elements from overlapping.
    plt.tight_layout()

    # Display the plot. This call blocks execution until the window is closed.
    plt.show()
    print("Plot display complete.")


def main() -> None:
    """
    Main function to orchestrate the 3D contour plot demonstration.
    It generates the grid data, creates a masked triangulation, and then plots it.
    """
    print("--- Starting 3D Contour Plot Demo ---")
    try:
        # 1. Generate the polar grid and scalar data.
        x_coords, y_coords, z_values = generate_polar_grid(
            n_angles=N_ANGLES, n_radii=N_RADII, min_radius_gen=MIN_RADIUS_GENERATE
        )

        # 2. Create the triangulation with a masked region.
        triangulation_obj = create_masked_triangulation(
            x_coords, y_coords, mask_radius=MASK_MIN_RADIUS
        )

        # 3. Plot the 3D contours.
        plot_tricontour_3d(triangulation_obj, z_values)

    except Exception as e:
        print(f"An unexpected error occurred during the demo: {e}", file=sys.stderr)
        sys.exit(1)

    print("--- 3D Contour Plot Demo Finished ---")
    sys.exit(0) # Explicitly exit with success code


if __name__ == "__main__":
    # Check Python version for type hint compatibility.
    if sys.version_info < (3, 9):
        print("Warning: This script uses type hints (e.g., Tuple[np.ndarray, ...]) that are "
              "fully supported in Python 3.9+. Running on older versions might "
              "cause syntax warnings or errors. Please consider upgrading.", file=sys.stderr)
    
    main()