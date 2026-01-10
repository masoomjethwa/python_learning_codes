#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
==============================================================
WRF Data Visualization: 700 hPa Geopotential Heights and Temperature
==============================================================

This script demonstrates how to load, interpolate, and visualize
Weather Research and Forecasting (WRF) model output data using
`netCDF4`, `MetPy`, `Cartopy`, and `Matplotlib`.

It specifically focuses on:
1. Loading 3D atmospheric data (temperature, pressure, height, etc.)
   from a NetCDF file.
2. Interpolating these variables to a specific isobaric (pressure)
   level (e.g., 700 hPa).
3. Generating a geographical map displaying contours of geopotential
   height and filled contours of temperature at the interpolated level.
   The map uses a Lambert Conformal Conic projection, includes coastlines
   and state borders, and adds MetPy branding and timestamp.

Required libraries:
# pip install netCDF4 metpy cartopy matplotlib
"""

# --- Standard Library Imports ---
import sys
from datetime import datetime
from pathlib import Path
from typing import Final, Tuple, List

# --- Third-Party Imports ---
import numpy as np # Often implicitly used by MetPy/NetCDF4 for array ops
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from metpy.cbook import get_test_data
from metpy.interpolate import log_interpolate_1d
from metpy.plots import add_metpy_logo, add_timestamp
from metpy.units import units
from netCDF4 import Dataset, num2date


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Type Aliases for Readability (Optional, but can improve complex signatures) ---
# A MetPy Quantity is a NumPy array with associated units.
MetPyQuantity = units.Quantity

# --- Configuration Constants ---
# Default path for the WRF example NetCDF file.
# This assumes the MetPy test data is used; adjust if using a local file.
# `get_test_data` downloads if not present locally.
WRF_EXAMPLE_NC_FILE: Final[Path] = Path(get_test_data('wrf_example.nc'))

# Target pressure level for interpolation and plotting.
TARGET_PRESSURE_LEVEL: Final[MetPyQuantity] = 700.0 * units.hPa

# Index of the forecast hour to plot from the loaded data.
FORECAST_HOUR_TO_PLOT: Final[int] = 1 # Corresponds to the second forecast time (0-indexed)

# Map projection parameters.
CENTRAL_LONGITUDE: Final[float] = -100.0
CENTRAL_LATITUDE: Final[float] = 45.0

# Map extent (lon_min, lon_max, lat_min, lat_max) in Plate Carree coordinates.
MAP_EXTENT: Final[Tuple[float, float, float, float]] = (-106.5, -90.4, 34.5, 46.75)


def load_wrf_data(
    nc_file_path: Path
) -> Tuple[MetPyQuantity, MetPyQuantity, MetPyQuantity, MetPyQuantity, MetPyQuantity, list[datetime]]:
    """
    Loads relevant meteorological data (latitudes, longitudes, pressures, heights,
    temperatures, and forecast times) from a specified WRF NetCDF file.

    Parameters:
        nc_file_path (Path): The path to the NetCDF file containing WRF model output.

    Returns:
        Tuple[MetPyQuantity, MetPyQuantity, MetPyQuantity, MetPyQuantity, MetPyQuantity, list[datetime]]:
            A tuple containing:
            - `latitudes` (MetPyQuantity): 2D array of latitude values with units.
            - `longitudes` (MetPyQuantity): 2D array of longitude values with units.
            - `pressures` (MetPyQuantity): 3D array of pressure levels with units.
            - `heights` (MetPyQuantity): 3D array of geopotential heights with units.
            - `temperatures` (MetPyQuantity): 3D array of temperature values with units.
            - `times` (list[datetime]): A list of `datetime` objects representing
                                        the valid forecast times.

    Raises:
        FileNotFoundError: If the specified NetCDF file does not exist.
        KeyError: If expected variables ('lat', 'lon', 'time', 'temperature',
                  'pressure', 'height') are not found in the NetCDF file.
        Exception: For other issues encountered during data loading or unit conversion.
    """
    if not nc_file_path.is_file():
        raise FileNotFoundError(f"NetCDF file not found: {nc_file_path}")

    print(f"Loading WRF data from: {nc_file_path}")
    try:
        with Dataset(nc_file_path) as dataset:
            # Load 2D latitude and longitude arrays.
            # MetPy recommends explicitly making these Quantity objects if used with units.
            latitudes: MetPyQuantity = units.Quantity(dataset.variables["lat"][:], "degrees_north")
            longitudes: MetPyQuantity = units.Quantity(dataset.variables["lon"][:], "degrees_east")

            # Load time variable and convert numerical times to datetime objects.
            time_var = dataset.variables["time"]
            times: list[datetime] = num2date(time_var[:], time_var.units)

            # Load 3D data variables (time, vertical_level, lat, lon) and assign units.
            temperatures: MetPyQuantity = units.Quantity(dataset.variables["temperature"][:], "degC")
            pressures: MetPyQuantity = units.Quantity(dataset.variables["pressure"][:], "Pa")
            heights: MetPyQuantity = units.Quantity(dataset.variables["height"][:], "meter")

        print("Data loaded successfully.")
        return latitudes, longitudes, pressures, heights, temperatures, times
    except KeyError as e:
        raise KeyError(f"Missing expected variable in NetCDF file: {e}. "
                       "Ensure the file contains 'lat', 'lon', 'time', 'temperature', 'pressure', 'height'.") from e
    except Exception as e:
        raise RuntimeError(f"Failed to load WRF data: {e}") from e


def interpolate_to_pressure_level(
    target_pressure: MetPyQuantity,
    pressure_levels: MetPyQuantity,
    heights: MetPyQuantity,
    temperatures: MetPyQuantity,
) -> Tuple[MetPyQuantity, MetPyQuantity]:
    """
    Interpolates 3D height and temperature data to a specific 2D pressure level
    using logarithmic interpolation.

    This function uses `metpy.interpolate.log_interpolate_1d` which is suitable
    for atmospheric variables that vary logarithmically with pressure.

    Parameters:
        target_pressure (MetPyQuantity): The target pressure level(s) (e.g., 700 * units.hPa)
                                         to which the data should be interpolated.
                                         Can be a scalar or an array if interpolating
                                         to multiple points/levels.
        pressure_levels (MetPyQuantity): The original 3D array of pressure levels (e.g., [time, vertical, lat, lon]).
        heights (MetPyQuantity): The original 3D array of height data.
                                 Must have the same dimensions as `pressure_levels`.
        temperatures (MetPyQuantity): The original 3D array of temperature data.
                                      Must have the same dimensions as `pressure_levels`.

    Returns:
        Tuple[MetPyQuantity, MetPyQuantity]:
            A tuple containing:
            - `interpolated_heights` (MetPyQuantity): 2D (or 3D if `target_pressure` is an array)
                                                      array of heights interpolated to the target pressure level(s).
            - `interpolated_temperatures` (MetPyQuantity): 2D (or 3D) array of temperatures
                                                           interpolated to the target pressure level(s).
    """
    print(f"Interpolating data to {target_pressure.to('hPa'):~.0f}...")
    # Perform 1D logarithmic interpolation along the vertical axis (axis=1 for (time, vertical, lat, lon)).
    # The `axis` parameter is crucial for correct interpolation across the vertical dimension.
    interpolated_heights, interpolated_temperatures = log_interpolate_1d(
        target_pressure, pressure_levels, heights, temperatures, axis=1
    )
    print("Interpolation complete.")
    return interpolated_heights, interpolated_temperatures


def plot_700hpa_map(
    latitudes: MetPyQuantity,
    longitudes: MetPyQuantity,
    heights: MetPyQuantity,
    temperatures: MetPyQuantity,
    valid_time: datetime,
    pressure_level: MetPyQuantity,
) -> None:
    """
    Generates and displays a meteorological map plotting geopotential heights
    and temperatures at a specified pressure level.

    The map uses a Lambert Conformal Conic projection, adds geographical features,
    and includes contour lines for heights and filled contours for temperatures.
    MetPy logo and a timestamp are also added.

    Parameters:
        latitudes (MetPyQuantity): A 2D array of latitude coordinates for the data grid.
        longitudes (MetPyQuantity): A 2D array of longitude coordinates for the data grid.
        heights (MetPyQuantity): A 2D array of geopotential height data (interpolated
                                 to the target pressure level).
        temperatures (MetPyQuantity): A 2D array of temperature data (interpolated
                                      to the target pressure level).
        valid_time (datetime): The valid forecast time for the plotted data.
        pressure_level (MetPyQuantity): The specific pressure level at which the
                                        data is being plotted (e.g., 700 hPa).
    """
    print(f"Generating plot for {pressure_level.to('hPa'):~.0f} at {valid_time}...")

    # Define the Cartopy projection for the map.
    projection = ccrs.LambertConformal(
        central_longitude=CENTRAL_LONGITUDE,
        central_latitude=CENTRAL_LATITUDE
    )

    # Create the figure and add the MetPy logo.
    fig: plt.Figure = plt.figure(figsize=(17, 12))
    add_metpy_logo(fig, x=470, y=320, size="large")

    # Add a subplot with the defined Cartopy projection.
    ax: plt.Axes = plt.subplot(1, 1, 1, projection=projection)

    # Add geographical features to the map.
    ax.add_feature(cfeature.COASTLINE.with_scale("50m"), linewidth=0.75)
    ax.add_feature(cfeature.STATES, linewidth=0.5)
    ax.add_feature(cfeature.BORDERS, linewidth=0.75, linestyle=':', edgecolor='gray') # Add country borders

    # Draw geopotential height contours.
    # `transform=ccrs.PlateCarree()` tells Cartopy that the input (lat/lon)
    # data is in standard lat/lon coordinates, which then gets transformed
    # to the plot's projection.
    contour_heights = ax.contour(
        longitudes,
        latitudes,
        heights,
        transform=ccrs.PlateCarree(),
        colors="k",            # Black lines
        linewidths=1.0,
        linestyles="solid",
        levels=range(100, 10000, 30) # Example levels, adjust as needed for clarity
    )
    # Add labels to the height contours.
    contour_heights.clabel(
        fontsize=10,
        inline=True,          # Draw labels inline
        inline_spacing=7,     # Spacing around inline labels
        fmt="%i",             # Format labels as integers
        rightside_up=True,    # Ensure labels are oriented correctly
        use_clabeltext=True,  # Use Text objects for labels, allowing rotation
    )

    # Draw filled temperature contours.
    contour_temps = ax.contourf(
        longitudes,
        latitudes,
        temperatures,
        levels=range(-20, 20, 1), # Temperature levels from -20 to 19 degC
        cmap=plt.colormaps["RdBu_r"], # Red-Blue reversed colormap for temperature
        transform=ccrs.PlateCarree(),
        extend='both' # Extend colors for values outside defined levels
    )
    
    # Add a colorbar for temperature.
    cbar = fig.colorbar(
        contour_temps,
        orientation="horizontal",
        aspect=65,    # Aspect ratio of the colorbar
        shrink=0.5,   # Shrink the colorbar relative to the axes
        pad=0.05,     # Padding between the colorbar and the axes
        extendrect=True, # Make the colorbar extension triangles rectangular
    )
    cbar.set_label("Temperature (°C)", size="x-large")

    # Set the extent of the map to focus on a specific region.
    ax.set_extent(MAP_EXTENT, crs=ccrs.PlateCarree())

    # Set the main title for the axes.
    ax.set_title(
        f"{pressure_level:~.0f} Heights ({heights.units:~}) and Temperature ({temperatures.units:~})",
        fontsize=12,
        loc="center",
    )

    # Set the overall title for the figure.
    fig.suptitle(f"WRF-ARW Forecast VALID: {valid_time.strftime('%Y-%m-%d %H:%M')} UTC", fontsize=16)

    # Add a timestamp to the plot.
    add_timestamp(ax, valid_time, y=0.02, high_contrast=True)

    # Show the plot.
    print("Displaying plot...")
    plt.show()


def main() -> None:
    """
    Main entry point for the script.
    Orchestrates loading WRF data, interpolating it, and plotting the results.
    """
    try:
        (
            latitudes,
            longitudes,
            pressures,
            heights,
            temperatures,
            times,
        ) = load_wrf_data(WRF_EXAMPLE_NC_FILE)

        # Interpolate the data for the specified forecast hour and target pressure.
        # Ensure that target_pressure is a Quantity, and broadcast it if needed.
        # We need data for the specific forecast_hour.
        # Slice the 3D data (time, vertical, lat, lon) to get 2D slices for interpolation.
        # Note: `pressure_levels` needs to match the structure of `heights` and `temperatures`
        # when passed to `log_interpolate_1d`.
        # MetPy's `log_interpolate_1d` handles the dimensions correctly if `axis` is specified.
        # If `target_pressure` is a scalar, `interp_heights` and `interp_temps` will be 3D.
        # We then select the specific forecast_hour and the single interpolated level (index 0).

        # Select data for the specific forecast hour to be interpolated.
        # This assumes data is structured as (time, vertical, lat, lon)
        pressures_at_hour = pressures[FORECAST_HOUR_TO_PLOT, :, :, :]
        heights_at_hour = heights[FORECAST_HOUR_TO_PLOT, :, :, :]
        temperatures_at_hour = temperatures[FORECAST_HOUR_TO_PLOT, :, :, :]
        
        # Perform the interpolation. `target_pressure_level` is a scalar,
        # so `interp_heights_3d` and `interp_temps_3d` will be 3D arrays
        # (time, 1 (for the single target pressure), lat, lon).
        interp_heights_3d, interp_temps_3d = interpolate_to_pressure_level(
            TARGET_PRESSURE_LEVEL, pressures_at_hour, heights_at_hour, temperatures_at_hour
        )

        # Extract the 2D slices for plotting.
        # Since `TARGET_PRESSURE_LEVEL` is a single scalar, the interpolated data
        # will have a size-1 dimension for the vertical level.
        # We plot the data at `FORECAST_HOUR_TO_PLOT`, for the first (and only)
        # interpolated pressure level.
        heights_to_plot = interp_heights_3d[0, :, :] # Slice to get 2D (lat, lon) array
        temps_to_plot = interp_temps_3d[0, :, :] # Slice to get 2D (lat, lon) array

        # Get the valid time for the chosen forecast hour.
        valid_time_for_plot = times[FORECAST_HOUR_TO_PLOT]

        # Plot the interpolated data.
        plot_700hpa_map(
            latitudes,
            longitudes,
            heights_to_plot,
            temps_to_plot,
            valid_time_for_plot,
            TARGET_PRESSURE_LEVEL,
        )

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        print("Please ensure the 'wrf_example.nc' file is available or update WRF_EXAMPLE_NC_FILE path.", file=sys.stderr)
        print("You can often download this file via `metpy.cbook.get_test_data('wrf_example.nc')`.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer for full type hint compatibility.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run. "
                 "Please upgrade your Python installation for optimal type checking.")
    
    main()