#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
NetCDF Data Inspection and CSV Generation
========================================

This script demonstrates basic operations with NetCDF files and NumPy arrays.
It includes functionality to:
1. Log detailed information about a NetCDF dataset to a text file,
   providing a summary similar to `ncdump`.
2. Create a sample NumPy array and save it to a CSV file.

This is useful for quick inspection of NetCDF metadata and for generating
sample data for other processing tasks.

Required libraries:
# pip install numpy netCDF4 matplotlib basemap
(Note: `matplotlib` and `basemap` are imported but not directly used in this script's
functions, though they might be relevant for other NetCDF-related tasks.)
"""

# --- Standard Library Imports ---
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Union

# --- Third-Party Imports ---
import numpy as np
from netCDF4 import Dataset, Variable # Specifically import Variable for type hinting
import matplotlib.pyplot as plt # Imported but not used in this script's functions
from mpl_toolkits.basemap import Basemap, addcyclic, shiftgrid # Imported but not used in this script's functions


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


def log_dataset_info(nc_file_path: Path, log_file_path: Path) -> None:
    """
    Logs comprehensive information about a NetCDF dataset to a text file.

    This function opens a NetCDF file, captures its global attributes,
    dimensions, and variable details, and writes this information to a
    specified log file. It also prints a summary to the console.

    Args:
        nc_file_path (Path): The `pathlib.Path` object pointing to the NetCDF (.nc) file.
        log_file_path (Path): The `pathlib.Path` object for the output log file.

    Raises:
        FileNotFoundError: If the NetCDF file does not exist.
        IOError: If there's an issue opening or writing to the log file.
        Exception: For any errors encountered while interacting with the NetCDF dataset.
    """
    if not nc_file_path.is_file():
        raise FileNotFoundError(f"NetCDF file not found at: {nc_file_path}")

    # Ensure the parent directory for the log file exists.
    log_file_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        # Open the NetCDF dataset in read mode using a `with` statement for proper closure.
        with Dataset(nc_file_path, mode="r") as dataset:
            # Open the log file in write mode using a `with` statement.
            with open(log_file_path, mode="w", encoding="utf-8") as log_file:
                # Convert the dataset object to a string representation, which includes
                # global attributes, dimensions, and variables.
                dataset_info_str = str(dataset)
                log_file.write(dataset_info_str)
                print(f"Dataset information logged to: {log_file_path}")

                # Additionally, print specific variable information if it exists.
                # This example checks for 'cdodnum'.
                if "cdodnum" in dataset.variables:
                    cdodnum_var: Variable = dataset.variables["cdodnum"]
                    # Print the string representation of the variable object.
                    print(f"\nInformation for variable 'cdodnum':\n{cdodnum_var}")
                else:
                    print("\nVariable 'cdodnum' not found in dataset. Skipping detailed print.")

                # Print the full dataset summary to the console as well.
                print("\n--- Full Dataset Info (Console Output) ---")
                print(dataset_info_str)
                print("------------------------------------------")

    except FileNotFoundError:
        raise  # Re-raise as it's already handled above
    except Exception as e:
        # Catch any other exceptions during NetCDF or file operations.
        raise RuntimeError(f"Error logging NetCDF dataset info for '{nc_file_path}': {e}") from e


def create_sample_array_and_save(csv_file_path: Path) -> None:
    """
    Creates a sample NumPy array and saves it to a CSV file.

    The array is a simple sequence of numbers reshaped into a 2D matrix.
    The CSV file includes a header line.

    Args:
        csv_file_path (Path): The `pathlib.Path` object for the output CSV file.

    Raises:
        IOError: If there's an issue writing to the CSV file.
        Exception: For any other unexpected errors during array creation or saving.
    """
    # Ensure the parent directory for the CSV file exists.
    csv_file_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        # Create a sample NumPy array.
        # `np.arange(0, 120, 3)` creates a 1D array from 0 to 117 with step 3.
        # `.reshape(5, 8)` reshapes it into a 5x8 2D array.
        sample_array: np.ndarray = np.arange(0, 120, 3).reshape(5, 8)

        # Save the NumPy array to a CSV file.
        # `fname` is the file path.
        # `X` is the array to save.
        # `delimiter` specifies the column separator.
        # `fmt` specifies the format string for writing array elements (integer with 3 spaces).
        # `header` adds a comment line at the top of the file.
        np.savetxt(
            fname=csv_file_path,
            X=sample_array,
            delimiter=",",
            fmt="%3i",
            header="Created by NumPy",
        )
        print(f"Sample NumPy array saved to CSV: {csv_file_path}")
    except Exception as e:
        raise RuntimeError(f"Error creating or saving sample array to CSV: {e}") from e


def main() -> None:
    """
    Main function to orchestrate NetCDF logging and CSV sample data generation.

    This function defines the input and output file paths and then calls
    the respective helper functions to perform the operations.
    """
    # --- Define File Paths ---
    # IMPORTANT: Replace "path-to-file/griddedcdod_MY32_v2-0.nc" with the actual
    # path to your NetCDF file for logging.
    input_nc_file_path: Path = Path("path-to-file/griddedcdod_MY32_v2-0.nc")

    # IMPORTANT: Replace "path-to-file/MY_32_DATA_info.TXT" with your desired
    # path for the NetCDF info log file.
    output_log_file_path: Path = Path("path-to-file/MY_32_DATA_info.TXT")

    # IMPORTANT: Replace "path-to-file/mydata.csv" with your desired
    # path for the sample CSV output file.
    output_csv_file_path: Path = Path("path-to-file/mydata.csv")

    print(f"Script started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # --- Log NetCDF Dataset Information ---
    print(f"\nAttempting to log NetCDF dataset info from: {input_nc_file_path}")
    try:
        log_dataset_info(nc_file_path=input_nc_file_path, log_file_path=output_log_file_path)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        print("Please ensure the NetCDF file exists at the specified path.", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error during NetCDF info logging: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred during NetCDF info logging: {e}", file=sys.stderr)
        sys.exit(1)

    # --- Create and Save Sample CSV Array ---
    print(f"\nAttempting to create and save sample array to CSV: {output_csv_file_path}")
    try:
        create_sample_array_and_save(csv_file_path=output_csv_file_path)
    except RuntimeError as e:
        print(f"Error during sample CSV generation: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred during sample CSV generation: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"\nScript finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[str]`, `Path`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()