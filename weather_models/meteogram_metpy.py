#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
Meteogram Plotting Utility
==========================

This script generates a meteogram, which is a time-series plot of
various meteorological parameters. It demonstrates loading data using
NumPy, performing unit conversions and meteorological calculations with MetPy,
and then visualizing the data using Matplotlib.

The meteogram includes plots for wind speed and direction, temperature and dewpoint,
relative humidity, and mean sea level pressure.

Required libraries:
# pip install numpy matplotlib metpy
"""

# --- Future Imports ---
from __future__ import annotations  # Enables postponed evaluation of type annotations

# --- Standard Library Imports ---
import datetime as dt
import sys
from pathlib import Path
from typing import Optional, Sequence

# --- Third-Party Imports ---
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from metpy.calc import dewpoint_from_relative_humidity
from metpy.cbook import get_test_data
from metpy.plots import add_metpy_logo
from metpy.units import units


def calc_mslp(
    temperature_c: np.ndarray,
    pressure_hpa: np.ndarray,
    height_m: float,
) -> np.ndarray:
    """
    Calculate mean sea level pressure (MSLP) using temperature, pressure, and station height.

    This calculation uses the hypsometric equation approximation, assuming a standard
    atmospheric lapse rate.

    Parameters
    ----------
    temperature_c : np.ndarray
        Temperature array in degrees Celsius ($^\circ$C).
    pressure_hpa : np.ndarray
        Station pressure array in hectopascals (hPa).
    height_m : float
        Station height above sea level in meters (m).

    Returns
    -------
    np.ndarray
        Mean sea level pressure in hectopascals (hPa).
    """
    # Convert temperature from Celsius to Kelvin for the calculation.
    # The formula uses a standard lapse rate (0.0065 K/m) and a standard
    # atmospheric exponent (-5.257).
    return pressure_hpa * (1 - (0.0065 * height_m) / (temperature_c + 0.0065 * height_m + 273.15)) ** (-5.257)


class Meteogram:
    """
    Plot a time series of meteorological data from a station as a meteogram.

    This class encapsulates the logic for creating a multi-panel meteogram plot,
    including wind, temperature, dewpoint, relative humidity, and mean sea level pressure.

    Attributes
    ----------
    fig : plt.Figure
        Matplotlib figure object where the meteogram will be plotted.
    dates : np.ndarray
        Numeric representation of dates (converted from datetime objects)
        suitable for Matplotlib plotting.
    start : float
        Numeric start date, used for setting x-axis limits.
    end : float
        Numeric end date, used for setting x-axis limits.
    time_label : str
        Formatted string representing the observation time for the plot title.
    title : str
        The overall title for the meteogram, including observation time and probe ID.
    ax_wind : Optional[plt.Axes]
        Matplotlib Axes object for the wind plot. Initialized to None.
    ax_temp : Optional[plt.Axes]
        Matplotlib Axes object for the temperature/dewpoint plot. Initialized to None.
    ax_rh : Optional[plt.Axes]
        Matplotlib Axes object for the relative humidity plot. Initialized to None.
    ax_pressure : Optional[plt.Axes]
        Matplotlib Axes object for the pressure plot. Initialized to None.
    """

    def __init__(
        self,
        fig: plt.Figure,
        dates: Sequence[dt.datetime],
        probe_id: str,
        observation_time: Optional[dt.datetime] = None,
    ) -> None:
        """
        Initialize Meteogram instance.

        Parameters
        ----------
        fig : plt.Figure
            Figure object to plot on.
        dates : Sequence[datetime.datetime]
            A sequence (e.g., list or NumPy array) of datetime objects
            corresponding to each data point in the time series.
        probe_id : str
            A string identifier for the station or probe from which the data originates.
        observation_time : Optional[datetime.datetime], optional
            The specific UTC time at which the data is considered "observed"
            for the plot title. If None, the current UTC time is used.
        """
        self.fig = fig
        # Convert datetime objects to Matplotlib's internal numeric date format.
        self.dates = mpl.dates.date2num(dates)
        # Set the x-axis limits based on the first and last dates in the sequence.
        self.start, self.end = self.dates[0], self.dates[-1]

        # Determine the observation time for the title.
        observation_time = observation_time or dt.datetime.utcnow()
        self.time_label = observation_time.strftime('%Y-%m-%d %H:%M UTC')
        self.title = f'Latest Ob Time: {self.time_label}\nProbe ID: {probe_id}'

        # Initialize axes attributes as None; they will be populated when plot methods are called.
        self.ax_wind = None
        self.ax_temp = None
        self.ax_rh = None
        self.ax_pressure = None

    def plot_winds(
        self,
        wind_speed_knots: np.ndarray,
        wind_direction_degrees: np.ndarray,
        wind_gust_knots: np.ndarray,
        plot_range: Optional[tuple[float, float, float]] = None,
    ) -> None:
        """
        Plot wind speed, wind gusts, and wind direction on the top subplot.

        Parameters
        ----------
        wind_speed_knots : np.ndarray
            Array of wind speed values in knots (kt).
        wind_direction_degrees : np.ndarray
            Array of wind direction values in degrees ($^\circ$).
        wind_gust_knots : np.ndarray
            Array of maximum wind gust speed values in knots (kt).
        plot_range : Optional[tuple[float, float, float]], optional
            A tuple (min, max, step) defining the y-axis range and major tick
            interval for wind speed. Defaults to (0, 20, 1) knots.
        """
        # Set default plot range if not provided.
        plot_range = plot_range or (0, 20, 1)

        # Add the first subplot (top panel, 4 rows, 1 column, 1st subplot).
        self.ax_wind = self.fig.add_subplot(4, 1, 1)
        # Plot wind speed as a line.
        ln_speed = self.ax_wind.plot(self.dates, wind_speed_knots, label='Wind Speed')
        # Fill the area below the wind speed curve.
        self.ax_wind.fill_between(self.dates, wind_speed_knots, 0, alpha=0.3)
        # Set x-axis limits to span the entire data duration.
        self.ax_wind.set_xlim(self.start, self.end)
        # Set y-axis limits for wind speed.
        self.ax_wind.set_ylim(plot_range[0], plot_range[1])
        self.ax_wind.set_ylabel('Wind Speed\n(knots)', multialignment='center')
        # Add a horizontal grid for better readability of wind speed values.
        self.ax_wind.grid(True, which='major', axis='y', color='k', linestyle='--', linewidth=0.5)

        # Plot wind gust values as red dots.
        ln_gust = self.ax_wind.plot(self.dates, wind_gust_knots, '.r', label='3-sec Wind Speed Max')

        # Create a twin y-axis for wind direction to overlay on the same x-axis.
        ax_wd = self.ax_wind.twinx()
        # Plot wind direction as black dots.
        ln_dir = ax_wd.plot(self.dates, wind_direction_degrees, '.k', linewidth=0.5, label='Wind Direction')
        ax_wd.set_ylabel('Wind\nDirection\n(degrees)', multialignment='center')
        ax_wd.set_ylim(0, 360)  # Wind direction ranges from 0 to 360 degrees.
        # Set custom y-tick labels for cardinal directions (e.g., NE, SE, SW, NW).
        ax_wd.set_yticks(np.arange(45, 405, 90))
        ax_wd.set_yticklabels(['NE', 'SE', 'SW', 'NW'])

        # Format the x-axis major ticks to show day and hour in UTC.
        # This formatter is applied to the primary wind axis and will be shared by others.
        self.ax_wind.xaxis.set_major_formatter(mpl.dates.DateFormatter('%d/%H UTC'))

        # Combine lines and labels from both axes for a single legend.
        lines = ln_speed + ln_gust + ln_dir
        labels = [line.get_label() for line in lines]
        # Place the legend above the subplot for clarity.
        ax_wd.legend(lines, labels, loc='upper center', bbox_to_anchor=(0.5, 1.2), ncol=3, prop={'size': 12})

    def plot_thermo(
        self,
        temperature_f: np.ndarray,
        dewpoint_f: np.ndarray,
        plot_range: Optional[tuple[float, float, float]] = None,
    ) -> None:
        """
        Plot air temperature and dewpoint temperature on the second subplot.

        Parameters
        ----------
        temperature_f : np.ndarray
            Array of air temperature values in degrees Fahrenheit ($^\circ$F).
        dewpoint_f : np.ndarray
            Array of dewpoint temperature values in degrees Fahrenheit ($^\circ$F).
        plot_range : Optional[tuple[float, float, float]], optional
            A tuple (min, max, step) defining the y-axis range and major tick
            interval for temperature. Defaults to (10, 90, 2) $^\circ$F.
        """
        plot_range = plot_range or (10, 90, 2)
        # Add the second subplot, sharing the x-axis with the wind plot.
        self.ax_temp = self.fig.add_subplot(4, 1, 2, sharex=self.ax_wind)
        # Plot air temperature as a red line.
        ln_temp = self.ax_temp.plot(self.dates, temperature_f, 'r-', label='Temperature')
        # Fill the area between temperature and dewpoint curves with red (indicating spread).
        self.ax_temp.fill_between(self.dates, temperature_f, dewpoint_f, color='r', alpha=0.3)

        # Plot dewpoint temperature as a green line.
        ln_dew = self.ax_temp.plot(self.dates, dewpoint_f, 'g-', label='Dewpoint')
        # Fill the area below the dewpoint curve with green (indicating moisture).
        self.ax_temp.fill_between(self.dates, dewpoint_f, self.ax_temp.get_ylim()[0], color='g', alpha=0.3)

        self.ax_temp.set_ylabel('Temperature\n($^\circ$F)', multialignment='center')
        self.ax_temp.set_ylim(plot_range[0], plot_range[1])
        # Add a horizontal grid for temperature/dewpoint values.
        self.ax_temp.grid(True, which='major', axis='y', color='k', linestyle='--', linewidth=0.5)

        # Create a twin y-axis for consistency, sharing the y-limits.
        ax_twin = self.ax_temp.twinx()
        ax_twin.set_ylim(plot_range[0], plot_range[1])
        # Ensure the x-axis formatter is also applied to this twin axis.
        ax_twin.xaxis.set_major_formatter(mpl.dates.DateFormatter('%d/%H UTC'))

        # Combine lines and labels for a single legend for temperature/dewpoint.
        lines = ln_temp + ln_dew
        labels = [line.get_label() for line in lines]
        self.ax_temp.legend(lines, labels, loc='upper center', bbox_to_anchor=(0.5, 1.2), ncol=2, prop={'size': 12})

    def plot_rh(
        self,
        relative_humidity: np.ndarray,
        plot_range: Optional[tuple[float, float, float]] = None,
    ) -> None:
        """
        Plot relative humidity on the third subplot.

        Parameters
        ----------
        relative_humidity : np.ndarray
            Array of relative humidity values in percent (%).
        plot_range : Optional[tuple[float, float, float]], optional
            A tuple (min, max, step) defining the y-axis range and major tick
            interval for relative humidity. Defaults to (0, 100, 4) percent.
        """
        plot_range = plot_range or (0, 100, 4)
        # Add the third subplot, sharing the x-axis.
        self.ax_rh = self.fig.add_subplot(4, 1, 3, sharex=self.ax_wind)
        # Plot relative humidity as a green line.
        self.ax_rh.plot(self.dates, relative_humidity, 'g-', label='Relative Humidity')
        # Fill the area below the relative humidity curve.
        self.ax_rh.fill_between(self.dates, relative_humidity, self.ax_rh.get_ylim()[0], color='g', alpha=0.3)
        self.ax_rh.set_ylabel('Relative Humidity\n(%)', multialignment='center')
        self.ax_rh.set_ylim(plot_range[0], plot_range[1])
        # Add a horizontal grid.
        self.ax_rh.grid(True, which='major', axis='y', color='k', linestyle='--', linewidth=0.5)
        self.ax_rh.legend(loc='upper center', bbox_to_anchor=(0.5, 1.22), prop={'size': 12})
        # Ensure the x-axis formatter is also applied.
        self.ax_rh.xaxis.set_major_formatter(mpl.dates.DateFormatter('%d/%H UTC'))

        # Create a twin y-axis for consistency.
        ax_twin = self.ax_rh.twinx()
        ax_twin.set_ylim(plot_range[0], plot_range[1])

    def plot_pressure(
        self,
        mean_slp_hpa: np.ndarray,
        plot_range: Optional[tuple[float, float, float]] = None,
    ) -> None:
        """
        Plot mean sea level pressure (MSLP) on the fourth (bottom) subplot.

        Parameters
        ----------
        mean_slp_hpa : np.ndarray
            Array of mean sea level pressure values in hectopascals (hPa) or millibars (mb).
        plot_range : Optional[tuple[float, float, float]], optional
            A tuple (min, max, step) defining the y-axis range and major tick
            interval for pressure. Defaults to (970, 1030, 2) hPa.
        """
        plot_range = plot_range or (970, 1030, 2)
        # Add the fourth subplot, sharing the x-axis.
        self.ax_pressure = self.fig.add_subplot(4, 1, 4, sharex=self.ax_wind)
        # Plot MSLP as a magenta line.
        self.ax_pressure.plot(self.dates, mean_slp_hpa, 'm', label='Mean Sea Level Pressure')
        self.ax_pressure.set_ylabel('Mean Sea\nLevel Pressure\n(mb)', multialignment='center')
        self.ax_pressure.set_ylim(plot_range[0], plot_range[1])
        # Add a horizontal grid.
        self.ax_pressure.grid(True, which='major', axis='y', color='k', linestyle='--', linewidth=0.5)

        # Create a twin y-axis for consistency.
        ax_twin = self.ax_pressure.twinx()
        ax_twin.set_ylim(plot_range[0], plot_range[1])
        # Fill the area below the MSLP curve.
        ax_twin.fill_between(self.dates, mean_slp_hpa, ax_twin.get_ylim()[0], color='m', alpha=0.3)
        # Ensure the x-axis formatter is also applied.
        ax_twin.xaxis.set_major_formatter(mpl.dates.DateFormatter('%d/%H UTC'))

        self.ax_pressure.legend(loc='upper center', bbox_to_anchor=(0.5, 1.2), prop={'size': 12})


def parse_date(date_bytes: bytes) -> dt.datetime:
    """
    Convert a date string byte array to a datetime object.

    This function expects the date string to be in 'YYYY-MM-DD HH:MM:SS' format.

    Parameters
    ----------
    date_bytes : bytes
        Date string in bytes format (e.g., b'2016-03-31 12:00:00').

    Returns
    -------
    datetime.datetime
        The parsed datetime object.

    Raises:
        UnicodeDecodeError: If `date_bytes` cannot be decoded using 'ascii'.
        ValueError: If the decoded date string does not match the expected format.
    """
    try:
        # Decode bytes to string using 'ascii' encoding.
        date_str = date_bytes.decode('ascii')
        # Parse the string into a datetime object.
        return dt.datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
    except UnicodeDecodeError as e:
        raise UnicodeDecodeError(
            f"Failed to decode date bytes '{date_bytes!r}' into ASCII string: {e}"
        ) from e
    except ValueError as e:
        raise ValueError(
            f"Failed to parse date string '{date_str}' with format '%Y-%m-%d %H:%M:%S': {e}"
        ) from e


def main() -> None:
    """
    Main function to load test meteorological data, process it, and generate a meteogram.

    This function fetches a sample dataset from MetPy's test data, performs
    necessary unit conversions and calculations (like dewpoint and MSLP),
    and then uses the `Meteogram` class to plot the results.
    """
    # Define a 24-hour plotting range, ending at a fixed datetime.
    # This helps in slicing the data if the input file contains more than 24 hours.
    end_time = dt.datetime(2016, 3, 31, 22, 0, 0)
    start_time = end_time - dt.timedelta(hours=24)

    # Station height above sea level in meters (m), crucial for MSLP calculation.
    station_height_m = 292.0

    # Load test data CSV from MetPy's internal test data directory.
    # `get_test_data` provides a convenient way to access sample datasets.
    csv_path = get_test_data('timeseries.csv', False)
    print(f"Loading data from MetPy test data: {csv_path}")

    # Load data from the CSV file using numpy.genfromtxt.
    # `names=True` reads the first row as column names.
    # `dtype=None` infers data types automatically.
    # `usecols` specifies which columns to load (here, columns 1 to 7).
    # `converters` applies the `parse_date` function to the 'DATE' column.
    # `encoding=None` lets `np.genfromtxt` handle the encoding based on converter's decode.
    try:
        test_data = np.genfromtxt(
            fname=csv_path,
            names=True,
            dtype=None,
            usecols=list(range(1, 8)),
            converters={'DATE': parse_date},
            delimiter=',',
            encoding=None,
        )
        print("Data successfully loaded using np.genfromtxt.")
    except (IOError, ValueError, TypeError) as e:
        print(f"Error loading data from '{csv_path}': {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred during data loading: {e}", file=sys.stderr)
        sys.exit(1)

    # Filter data to fit the desired 24-hour plotting range.
    # This ensures only relevant data points are used for the meteogram.
    mask = (test_data['DATE'] >= start_time) & (test_data['DATE'] <= end_time)
    filtered_data = test_data[mask]

    if filtered_data.size == 0:
        print("No data found within the specified time range. Please check date filters or input data.", file=sys.stderr)
        sys.exit(1)

    # Extract relevant columns from the filtered data.
    temperature_c = filtered_data['T']
    pressure_hpa = filtered_data['P']
    relative_humidity_pct = filtered_data['RH']
    wind_speed_ms = filtered_data['WS']
    wind_speed_max_ms = filtered_data['WSMAX']
    wind_direction_deg_raw = filtered_data['WD']  # Raw degrees, will be converted to MetPy units.
    dates = filtered_data['DATE']

    # Define the probe ID for the plot title.
    probe_id = '0102A'

    # Perform unit conversions and meteorological calculations using MetPy.
    # MetPy's `units` module ensures proper unit handling and conversion.
    wind_speed_knots = (wind_speed_ms * units('m/s')).to(units('knots')).magnitude
    wind_speed_max_knots = (wind_speed_max_ms * units('m/s')).to(units('knots')).magnitude
    # Attach units to wind direction.
    wind_direction_deg = wind_direction_deg_raw * units('degrees')

    # Calculate dewpoint from temperature and relative humidity.
    # Ensure units are attached before calculation and convert to desired output units.
    dewpoint_f = dewpoint_from_relative_humidity(
        (temperature_c * units.degC).to(units.K), relative_humidity_pct / 100.
    ).to(units.degF).magnitude

    # Convert temperature from Celsius to Fahrenheit.
    temperature_f = (temperature_c * units.degC).to(units.degF).magnitude

    # Calculate Mean Sea Level Pressure using the custom function.
    mean_slp_hpa = calc_mslp(temperature_c, pressure_hpa, station_height_m)
    # The `calc_mslp` function already returns plain NumPy array if inputs are plain NumPy,
    # so `.magnitude` might not be strictly needed, but it doesn't hurt.

    # Prepare data into a dictionary for easier passing to plotting functions.
    plot_data_dict = {
        'wind_speed': wind_speed_knots,
        'wind_speed_max': wind_speed_max_knots,
        'wind_direction': wind_direction_deg.magnitude,  # Pass magnitude as plot function expects raw numbers.
        'dewpoint': dewpoint_f,
        'air_temperature': temperature_f,
        'mean_slp': mean_slp_hpa,
        'relative_humidity': relative_humidity_pct,
        'times': dates,
    }

    # --- Plotting the Meteogram ---
    print("Generating meteogram plot...")
    try:
        # Create the main Matplotlib figure.
        fig = plt.figure(figsize=(20, 16))
        # Add the MetPy logo for branding.
        add_metpy_logo(fig, 250, 180)

        # Initialize the Meteogram plotter with the figure, dates, and probe ID.
        meteogram = Meteogram(fig, plot_data_dict['times'], probe_id)
        
        # Set the overall title for the entire figure.
        fig.suptitle(meteogram.title, fontsize=16, y=0.98)

        # Plot each meteorological parameter using the Meteogram class methods.
        meteogram.plot_winds(plot_data_dict['wind_speed'], plot_data_dict['wind_direction'], plot_data_dict['wind_speed_max'])
        meteogram.plot_thermo(plot_data_dict['air_temperature'], plot_data_dict['dewpoint'])
        meteogram.plot_rh(plot_data_dict['relative_humidity'])
        meteogram.plot_pressure(plot_data_dict['mean_slp'])

        # Adjust subplot parameters for a tight layout, preventing labels from overlapping.
        fig.subplots_adjust(hspace=0.5)
        
        # Display the plot.
        plt.show()
        print("Meteogram plot displayed successfully.")
    except Exception as e:
        print(f"An error occurred during plot generation or display: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[str]`)
    # and other modern syntax features (e.g., `from __future__ import annotations`).
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()