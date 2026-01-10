#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
=====================================
Orthographic Map Projection Example
=====================================

This script demonstrates how to create an orthographic map projection
using the Basemap toolkit, draw geographical features, and overlay
contour lines of synthetic data.

Note: The `Basemap` library is deprecated and largely superseded by `Cartopy`.
For new projects, `Cartopy` is recommended for geospatial plotting.
This refactoring keeps `Basemap` for functional equivalence with the original code.
"""

# --- Standard Library Imports ---
import sys
from typing import Literal

# --- Third-Party Imports ---
# Required libraries:
# pip install matplotlib numpy
# pip install basemap basemap-data-hires  # Basemap installation, may require geospatial libraries
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.basemap import Basemap


def create_orthographic_basemap(
    lat_0: float = 45.0, lon_0: float = -100.0, resolution: Literal['c', 'l', 'i', 'h', 'f'] = 'l'
) -> Basemap:
    """
    Create and configure an orthographic Basemap instance.

    An orthographic projection gives the appearance of a 3D globe,
    useful for visualizing a hemisphere from a specific viewpoint.

    Args:
        lat_0 (float): Latitude of the central point of the projection (in degrees North).
                       Defaults to 45 degrees North.
        lon_0 (float): Longitude of the central point of the projection (in degrees East).
                       Defaults to -100 degrees East (100 degrees West).
        resolution (Literal['c', 'l', 'i', 'h', 'f']): Resolution of geopolitical boundaries
                                                        and coastlines.
                                                        'c' (crude), 'l' (low), 'i' (intermediate),
                                                        'h' (high), 'f' (full). Defaults to 'l'.

    Returns:
        Basemap: A configured Basemap instance for an orthographic projection.
    """
    basemap_instance = Basemap(
        projection='ortho', lat_0=lat_0, lon_0=lon_0, resolution=resolution
    )
    return basemap_instance


def draw_map_features(basemap_instance: Basemap) -> None:
    """
    Draw standard geographical features on the Basemap instance.

    This includes coastlines, country boundaries, filled continents,
    and a filled map boundary (ocean).

    Args:
        basemap_instance (Basemap): The Basemap instance to draw features on.
    """
    basemap_instance.drawcoastlines(linewidth=0.25)
    basemap_instance.drawcountries(linewidth=0.25)
    # Fill continents with 'coral' color and lakes/ocean with 'aqua'.
    basemap_instance.fillcontinents(color='coral', lake_color='aqua')
    basemap_instance.drawmapboundary(fill_color='aqua')


def draw_grid_lines(
    basemap_instance: Basemap, lat_step: float = 30.0, lon_step: float = 30.0
) -> None:
    """
    Draw latitude (parallels) and longitude (meridians) grid lines on the Basemap.

    Args:
        basemap_instance (Basemap): The Basemap instance to draw grid lines on.
        lat_step (float): Interval in degrees for drawing parallels (latitude lines).
                          Defaults to 30 degrees.
        lon_step (float): Interval in degrees for drawing meridians (longitude lines).
                          Defaults to 30 degrees.
    """
    # Draw meridians at specified longitude intervals.
    basemap_instance.drawmeridians(np.arange(0, 361, lon_step))
    # Draw parallels at specified latitude intervals.
    basemap_instance.drawparallels(np.arange(-90, 91, lat_step))


def generate_synthetic_data(
    nlats: int = 73, nlons: int = 145
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Generate synthetic data on a regular latitude/longitude grid.

    This function creates a grid of latitudes and longitudes, and then
    computes two synthetic components (`wave` and `mean`) that can be
    summed to represent a geophysical field, suitable for contouring.

    Args:
        nlats (int): Number of latitude points in the grid. Defaults to 73.
        nlons (int): Number of longitude points in the grid. Defaults to 145.

    Returns:
        tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]: A tuple containing:
            - lats_rad (np.ndarray): 2D array of latitude values in radians.
            - lons_rad (np.ndarray): 2D array of longitude values in radians.
            - wave (np.ndarray): 2D array representing a synthetic 'wave' component.
            - mean (np.ndarray): 2D array representing a synthetic 'mean' component.
    """
    # Calculate the angular separation between grid points.
    delta = 2.0 * np.pi / (nlons - 1)

    # Create 2D arrays of grid indices.
    lats_grid_idx, lons_grid_idx = np.indices((nlats, nlons))

    # Calculate latitudes and longitudes in radians from grid indices.
    # Latitudes range from pi/2 (North Pole) to -pi/2 (South Pole).
    lats_rad = 0.5 * np.pi - delta * lats_grid_idx
    # Longitudes range from 0 to 2*pi.
    lons_rad = delta * lons_grid_idx

    # Compute synthetic data components based on these radian coordinates.
    # These formulas create interesting patterns for visualization.
    wave = 0.75 * (np.sin(2.0 * lats_rad) ** 8 * np.cos(4.0 * lons_rad))
    mean = 0.5 * np.cos(2.0 * lats_rad) * ((np.sin(2.0 * lats_rad)) ** 2 + 2.0)

    return lats_rad, lons_rad, wave, mean


def main() -> None:
    """
    Main function to orchestrate the orthographic map visualization.

    This function performs the following steps:
    1. Creates an orthographic Basemap instance.
    2. Sets up the Matplotlib figure.
    3. Draws geographical features like coastlines and continents.
    4. Draws latitude and longitude grid lines.
    5. Generates synthetic data.
    6. Transforms the data coordinates to the map's projection.
    7. Overlays contour lines of the synthetic data.
    8. Displays the final map.
    """
    # Create the Basemap instance for an orthographic projection.
    basemap_instance = create_orthographic_basemap()

    # Create the Matplotlib figure and axes for plotting.
    plt.figure(figsize=(10, 8))
    plt.title('Contour Lines Over Filled Continent Background (Orthographic Projection)', fontsize=16)

    # Draw standard map features onto the Basemap.
    draw_map_features(basemap_instance)

    # Draw latitude and longitude grid lines for geographical context.
    draw_grid_lines(basemap_instance)

    # Generate the synthetic data on a lat/lon grid.
    lats_rad, lons_rad, wave_component, mean_component = generate_synthetic_data()

    # Convert the latitude and longitude from radians back to degrees,
    # then transform these geographical coordinates to the map's native
    # projection coordinates (x_proj, y_proj) using the Basemap instance.
    x_proj, y_proj = basemap_instance(lons_rad * 180.0 / np.pi, lats_rad * 180.0 / np.pi)

    # Combine the synthetic data components for the final contouring.
    contour_data = wave_component + mean_component

    # Plot contour lines of the synthetic data.
    # `15` specifies the number of contour levels.
    # `linewidths` sets the thickness of the contour lines.
    cs = basemap_instance.contour(x_proj, y_proj, contour_data, 15, linewidths=1.5)

    # Optional: Add a colorbar to indicate the values represented by the contours.
    # plt.colorbar(cs, ax=plt.gca(), orientation='vertical', label='Synthetic Data Value')

    # Display the final map.
    plt.show()


if __name__ == '__main__':
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `tuple[np.ndarray, ...]`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()