#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
Numerical Data Loading and Subplotting
========================================

This script is designed to load numerical data from a CSV-like file,
skipping a header row, and then visualize selected columns in a
multi-subplot grid using Matplotlib and NumPy.

It's particularly useful for quickly inspecting relationships between
various data series in a structured numerical file.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from pathlib import Path

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np


def load_data(file_path: Path) -> np.ndarray:
    """
    Loads numerical data from a text file, typically a CSV, skipping the first row (header).

    It expects a delimiter-separated values file where all data can be converted to numbers.

    Args:
        file_path (Path): The `pathlib.Path` object pointing to the data file.
                          Expected to be a delimited text file (e.g., CSV).

    Returns:
        np.ndarray: A NumPy array containing the loaded numerical data.
                    The array will be 2-dimensional (rows x columns).

    Raises:
        FileNotFoundError: If the specified `file_path` does not exist.
        ValueError: If data in the file cannot be converted to numbers (e.g., non-numeric data).
        IOError: For other input/output related errors during file reading.
    """
    if not file_path.is_file():
        raise FileNotFoundError(f"Data file not found at: {file_path}")

    try:
        # Use np.loadtxt to efficiently load data from a text file.
        # `delimiter=','` specifies CSV format.
        # `skiprows=1` tells NumPy to ignore the first line (header).
        data = np.loadtxt(file_path, delimiter=',', skiprows=1)
        print(f"Successfully loaded data from: {file_path}")
        print(f"Loaded data shape: {data.shape}")
        return data
    except FileNotFoundError:
        # Re-raise FileNotFoundError explicitly.
        raise
    except ValueError as e:
        # Catch errors if numerical conversion fails (e.g., string in data).
        raise ValueError(
            f"Error converting data in '{file_path}' to numbers. "
            f"Ensure all values (after skipping header) are numeric and delimited by commas: {e}"
        )
    except IOError as e:
        # Catch other I/O errors (e.g., permission issues).
        raise IOError(f"An I/O error occurred while reading '{file_path}': {e}")
    except Exception as e:
        # Catch any other unexpected errors during loading.
        raise RuntimeError(f"An unexpected error occurred while loading '{file_path}': {e}")


def plot_data(data: np.ndarray) -> None:
    """
    Plots various subplots of the data using Matplotlib.

    This function creates a 3x4 grid of plots. Each subplot visualizes a selected
    column from the input `data` array against a fixed reference column (column 13).

    Args:
        data (np.ndarray): The 2-dimensional NumPy array containing the data to be plotted.
                           Expected shape: (number_of_rows, number_of_columns).
                           Requires at least 15 columns for the hardcoded indices to work.
    Raises:
        ValueError: If the input `data` is empty or does not have enough columns
                    for the specified plotting indices.
    """
    # Check if data is empty.
    if data.size == 0:
        print("No data provided for plotting.", file=sys.stderr)
        return

    # Check if data has enough columns for the hardcoded indices.
    # The highest index used is 14 (from `plot_indices`) and 13 (from `data[:, 13]`).
    min_required_columns = max(max(plot_indices) if plot_indices else 0, 13) + 1
    if data.shape[1] < min_required_columns:
        raise ValueError(
            f"Not enough columns in data for plotting. "
            f"Expected at least {min_required_columns} columns, but got {data.shape[1]}."
        )

    # Create a figure and a 3x4 grid of subplots.
    fig, axs = plt.subplots(3, 4, figsize=(15, 10))
    # Flatten the 2D array of axes objects into a 1D array for easier iteration.
    axs = axs.flatten()

    # Define the 0-indexed column indices from the data to be plotted on the X-axis.
    # These indices are hardcoded based on the original script's intent.
    plot_indices = [1, 2, 2, 4, 5, 6, 7, 8, 9, 10, 12, 14]
    # Define the 0-indexed column which will be consistently used for the Y-axis.
    # This is also hardcoded based on the original script's intent.
    y_axis_column_index = 13

    # Iterate through the specified column indices and plot each against the Y-axis column.
    for i, x_col_idx in enumerate(plot_indices):
        # Calculate the row and column in the subplot grid for the current plot.
        row, col = divmod(i, 4)
        
        # Plot the data: data[:, x_col_idx] selects all rows for the x_col_idx-th column,
        # and data[:, y_axis_column_index] selects all rows for the y_axis_column_index-th column.
        axs[row, col].plot(data[:, x_col_idx], data[:, y_axis_column_index])
        
        # Set titles and labels for clarity.
        axs[row, col].set_title(f"Col {x_col_idx} vs Col {y_axis_column_index}")
        axs[row, col].set_xlabel(f"Column {x_col_idx}")
        axs[row, col].set_ylabel(f"Column {y_axis_column_index}")
        axs[row, col].grid(True) # Add grid for better readability.

    # Adjust subplot parameters for a tight layout, preventing labels from overlapping.
    plt.tight_layout()
    plt.show() # Display the generated plots.


def main() -> None:
    """
    Main function to orchestrate the data loading and plotting process.

    It defines the input data file path, loads the data, and then calls the
    plotting function.
    """
    # Define the path to the input data file.
    # IMPORTANT: Replace "path-to-file/input_data.csv" with the actual
    # absolute or relative path to your delimited data file.
    # Ensure this file is a CSV or similar, with numeric data and a header row.
    data_file_path = Path("path-to-file/input_data.csv")

    print(f"Starting data processing for: {data_file_path}")
    loaded_data: np.ndarray = np.array([])
    try:
        # Attempt to load the data.
        loaded_data = load_data(data_file_path)
    except (FileNotFoundError, ValueError, IOError, RuntimeError) as e:
        # Catch specific errors during loading and report them.
        print(f"Critical error during data loading: {e}", file=sys.stderr)
        sys.exit(1)  # Exit the script with an error code.

    print("Attempting to plot loaded data...")
    try:
        # Attempt to plot the loaded data.
        plot_data(loaded_data)
        print("Plotting complete.")
    except ValueError as e:
        # Catch errors specific to plotting (e.g., insufficient data dimensions).
        print(f"Plotting error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        # Catch any other unexpected errors during plotting.
        print(f"An unexpected error occurred during plotting: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `Path`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()