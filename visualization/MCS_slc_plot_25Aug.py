#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
CSV Data Extraction and Plotting
========================================

This script demonstrates how to load data from a CSV file, extract specific
columns, and then plot these columns using Matplotlib and NumPy.
It is designed for handling simple CSV structures where data can be
read line by line and processed.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import csv
import sys
from pathlib import Path
from typing import List

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np


def load_csv(file_path: Path) -> List[List[str]]:
    """
    Load all rows from a CSV file into a list of lists of strings.

    Args:
        file_path (Path): The `pathlib.Path` object pointing to the CSV file.

    Returns:
        list[list[str]]: A list where each inner list represents a row from the CSV,
                         with each element being a string cell value.
                         Returns an empty list if the file cannot be read.

    Raises:
        FileNotFoundError: If the specified CSV file does not exist.
        csv.Error: If there is an issue parsing the CSV file's format.
        IOError: For other I/O related errors during file reading.
    """
    if not file_path.is_file():
        raise FileNotFoundError(f"CSV file not found at: {file_path}")

    try:
        # Open the file in read mode with 'utf-8' encoding for broad compatibility.
        with file_path.open("r", encoding="utf-8", newline="") as f:
            # `newline=''` is crucial for `csv.reader` to prevent issues with
            # line endings, especially on Windows.
            reader = csv.reader(f)
            data = list(reader)  # Read all rows into a list.
            if not data:
                print(f"Warning: The CSV file '{file_path}' is empty.", file=sys.stderr)
            return data
    except FileNotFoundError:
        # This specific error is already handled above, but good to keep the structure.
        raise
    except csv.Error as e:
        # Catch errors related to CSV parsing (e.g., malformed lines).
        raise csv.Error(f"Failed to parse CSV file '{file_path}': {e}")
    except IOError as e:
        # Catch other input/output errors (e.g., permission denied).
        raise IOError(f"An I/O error occurred while reading '{file_path}': {e}")
    except Exception as e:
        # Catch any other unexpected errors during file reading.
        raise RuntimeError(f"An unexpected error occurred while loading '{file_path}': {e}")


def extract_and_plot(csv_data: List[List[str]]) -> None:
    """
    Extract data from specific columns (2 and 12, 0-indexed) of the loaded CSV data
    and generate a scatter plot.

    Assumes the first row of `csv_data` is a header and subsequent rows contain numerical data.
    The script expects columns 2 and 12 to contain values convertible to floats.

    Args:
        csv_data (list[list[str]]): A list of lists representing rows from a CSV file.
    """
    if not csv_data:
        print("No data provided for processing and plotting.", file=sys.stderr)
        return

    # Separate header from actual data rows.
    header = csv_data[0]
    rows = csv_data[1:]

    # Print a portion of the header for user's context.
    print("Header (first 15 columns):", header[:15])

    # Define the 0-indexed column numbers to be plotted.
    # Column 2 will be the X-axis, Column 12 will be the Y-axis.
    x_column_index = 2
    y_column_index = 12

    # Check if necessary columns exist in the header to provide more informative errors.
    if len(header) <= x_column_index or len(header) <= y_column_index:
        print(f"Error: CSV header does not have enough columns for indices {x_column_index} and {y_column_index}.", file=sys.stderr)
        return

    x_vals_list = []
    y_vals_list = []

    # Iterate through data rows and extract values from specified columns.
    for i, row in enumerate(rows):
        # Ensure the row has enough columns before attempting to access them.
        if len(row) > max(x_column_index, y_column_index):
            try:
                # Attempt to convert string values to float and append.
                x_vals_list.append(float(row[x_column_index]))
                y_vals_list.append(float(row[y_column_index]))
            except ValueError as e:
                print(f"Warning: Could not convert data to float in row {i+2} (1-indexed) for columns {x_column_index} or {y_column_index}: {e}. Skipping row.", file=sys.stderr)
            except IndexError:
                # This case should ideally be caught by `len(row) > max(...)` but acts as a safeguard.
                print(f"Warning: Row {i+2} is malformed and does not have enough columns. Skipping row.", file=sys.stderr)
        else:
            print(f"Warning: Row {i+2} (1-indexed) does not have enough columns for plotting. Skipping row.", file=sys.stderr)

    if not x_vals_list or not y_vals_list:
        print("No valid numerical data extracted for plotting after filtering.", file=sys.stderr)
        return

    # Convert lists to NumPy arrays for efficient plotting.
    x_vals = np.array(x_vals_list)
    y_vals = np.array(y_vals_list)

    # --- Plotting Section ---
    plt.figure(figsize=(10, 6))  # Create a figure with a specified size.
    plt.plot(x_vals, y_vals, label="Data Points", marker='o', linestyle='-', markersize=4, alpha=0.7)
    plt.xlabel(f"{header[x_column_index]} (Column {x_column_index + 1})")  # Use header for label if available.
    plt.ylabel(f"{header[y_column_index]} (Column {y_column_index + 1})")
    plt.title("Interesting Graph: Data from CSV Columns\nCheck it out!")
    plt.legend()  # Display the legend.
    plt.grid(True)  # Add a grid for better readability.
    plt.tight_layout()  # Adjust plot parameters for a tight layout.
    plt.show()


def main() -> None:
    """
    Main function to orchestrate the CSV data processing and plotting.

    It defines the input file path, loads the data, and then calls the
    extraction and plotting function.
    """
    # Define the path to the input CSV file.
    # IMPORTANT: Replace "path-to-file/example_data.csv" with the actual
    # absolute or relative path to your CSV file.
    input_file_path = Path("path-to-file/example_data.csv")

    print(f"Attempting to load data from: {input_file_path}")
    csv_data: List[List[str]] = []
    try:
        csv_data = load_csv(input_file_path)
    except (FileNotFoundError, csv.Error, IOError, RuntimeError) as e:
        print(f"Critical error during file loading: {e}", file=sys.stderr)
        sys.exit(1)  # Exit the script with an error code.

    print("Attempting to extract and plot data...")
    try:
        extract_and_plot(csv_data)
        print("Plotting complete.")
    except Exception as e:
        # Catch any unexpected errors during extraction or plotting.
        print(f"An error occurred during data extraction or plotting: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[list[str]]`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()