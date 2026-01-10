#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-6-2025-07-24]
# pip install matplotlib numpy basemap (if Basemap is available for your platform)

"""
A script to plot an orthographic map with custom data and city markers,
or display a message if Basemap is not installed.
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

try:
    from mpl_toolkits.basemap import Basemap
    HAVE_BASEMAP = True
except ImportError:
    HAVE_BASEMAP = False


def plot_map() -> None:
    """
    Create and display an orthographic map projection centered at 50N, 100W,
    plotting some synthetic wave data and marking five cities.
    """
    fig = plt.figure(figsize=(8, 8))
    m = Basemap(projection='ortho', lat_0=50, lon_0=-100, resolution='l')

    # City coordinates and names
    city_lats = [40.02, 32.73, 38.55, 48.25, 17.29]
    city_lons = [-105.16, -117.16, -77.00, -114.21, -88.10]
    city_names = [
        'Boulder, CO',
        'San Diego, CA',
        'Washington, DC',
        'Whitefish, MT',
        'Belize City, Belize'
    ]

    # Convert city lat/lon to map projection coordinates
    city_x, city_y = m(city_lons, city_lats)

    # Generate synthetic wave data on lat/lon grid
    nlats, nlons = 73, 145
    delta = 2 * np.pi / (nlons - 1)
    lat_indices, lon_indices = np.indices((nlats, nlons))
    lats = 0.5 * np.pi - delta * lat_indices
    lons = delta * lon_indices
    wave = 0.75 * (np.sin(2 * lats) ** 8 * np.cos(4 * lons))
    mean = 0.5 * np.cos(2 * lats) * ((np.sin(2 * lats)) ** 2 + 2)

    # Project lat/lon grid to map projection coordinates (convert radians to degrees)
    x, y = m(lons * 180 / np.pi, lats * 180 / np.pi)

    # Draw map boundary and gridlines
    m.drawmapboundary(color="0.9")
    m.drawmeridians(np.arange(0, 360, 30), color="0.9")
    m.drawparallels(np.arange(-90, 90, 30), color="0.9")

    # Plot city locations
    m.plot(city_x, city_y, 'wo', markersize=5)
    for name, xpt, ypt in zip(city_names, city_x, city_y):
        plt.text(xpt + 100_000, ypt + 100_000, name, fontsize=9, color='white')

    # Contour the synthetic wave data
    cs = m.contour(x, y, wave + mean, 15, linewidths=1.5, cmap='viridis')

    # Draw bluemarble background image, downsampled for speed
    m.bluemarble(scale=0.5)


def plot_empty() -> None:
    """
    Display a message when Basemap is not available.
    """
    fig = plt.figure(figsize=(8, 8))
    fig.text(0.5, 0.5, "Sorry, could not import Basemap",
             horizontalalignment='center', verticalalignment='center',
             fontsize=14, color='red')


def main() -> None:
    """
    Main function to decide which plot to display.
    """
    if HAVE_BASEMAP:
        plot_map()
    else:
        plot_empty()
    plt.show()


if __name__ == "__main__":
    main()
