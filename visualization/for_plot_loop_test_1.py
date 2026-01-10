#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

"""
This script demonstrates two different plotting scenarios using NumPy and Matplotlib:
1. Plotting multiple linear functions on a single Cartesian plane.
2. Reading data from multiple text files (e.g., .dat files) specified in a CSV,
   and plotting 'average' vs 'sigma' for each file on a single figure,
   with a legend.

The code has been refactored for clarity, robustness, and adherence to modern
Python 3.10+ best practices, including type hinting, pathlib for path
manipulation, and improved error handling.
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from typing import List, Final, Union, Optional


# --- Configuration Constants for Plotting Data from Files ---
# Placeholder for the directory where your .dat files are located.
# IMPORTANT: Replace this with the actual path on your system, or create dummy files
# in a relative path for demonstration.
DATA_FILES_BASE_DIR: Final[Path] = Path("./dummy_data_for_plot")
SELECTED_CSV_FILENAME: Final[str] = "selected.csv"
DATA_FILE_EXTENSION: Final[str] = ".dat"

# Font size for the plots
GLOBAL_FONT_SIZE: Final[int] = 16


def plot_linear_functions(x_values: np.ndarray = np.arange(10)) -> None:
    """
    Plots multiple linear functions (y = a*x) on a single figure.

    Args:
        x_values: A NumPy array for the x-axis values. Defaults to np.arange(10).
    """
    print("\n--- Plotting Linear Functions ---")
    fig, ax = plt.subplots(figsize=(8, 6)) # Create a figure and a set of subplots
    ax.set_title("Linear Functions (y = a*x)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, linestyle='--', alpha=0.7)

    coefficients: List[float] = [1.0, 2.0, 3.0]

    for a in coefficients:
        ax.plot(x_values, a * x_values, label=f'a = {a:.1f}')

    ax.legend(loc='best') # Add a legend to differentiate the lines
    plt.show() # Display the plot and pause execution until closed
    print("--- Linear Functions Plot Displayed ---")


def create_dummy_data_files(
    base_dir: Path,
    selected_csv_name: str,
    data_ext: str,
    dat_files_content: Dict[str, str]
) -> None:
    """
    Creates dummy CSV and .dat files for demonstration purposes.
    """
    print("\n--- Setting up dummy data files for demonstration ---")
    base_dir.mkdir(parents=True, exist_ok=True)

    # Create selected.csv
    selected_csv_path = base_dir / selected_csv_name
    if not selected_csv_path.exists():
        csv_content = "Header\n" + "\n".join(dat_files_content.keys()) + "\n"
        selected_csv_path.write_text(csv_content)
        print(f"Created dummy CSV: {selected_csv_path}")
    else:
        print(f"Dummy CSV '{selected_csv_path.name}' already exists.")

    # Create .dat files
    for name, content in dat_files_content.items():
        dat_file_path = base_dir / f"{name}{data_ext}"
        if not dat_file_path.exists():
            dat_file_path.write_text(content)
            print(f"Created dummy DAT: {dat_file_path}")
        else:
            print(f"Dummy DAT '{dat_file_path.name}' already exists.")
    print("--- Dummy data setup complete ---")


def plot_data_from_files(
    base_directory: Path = DATA_FILES_BASE_DIR,
    selected_csv: str = SELECTED_CSV_FILENAME,
    data_file_ext: str = DATA_FILE_EXTENSION
) -> None:
    """
    Reads file names from a CSV, then reads 'average' and 'sigma' from
    corresponding data files, and plots them on a single figure.

    Args:
        base_directory: Path to the directory containing the CSV and data files.
        selected_csv: The name of the CSV file containing the list of data file names.
        data_file_ext: The extension of the data files (e.g., ".dat").
    """
    print("\n--- Plotting Data from Files ---")

    # Temporarily set font size for this plot. rc_context ensures settings revert after 'with' block.
    with plt.rc_context({"font.size": GLOBAL_FONT_SIZE}):
        try:
            # Use numpy.genfromtxt to read file names from the CSV.
            # dtype=str is preferred over np.str (deprecated).
            # `max_rows` ensures only data rows after `skiprows` are read.
            names: np.ndarray = np.genfromtxt(
                base_directory / selected_csv,
                delimiter=" ",
                dtype=str,
                skip_header=1 # Use skip_header for header rows
            )
            # Ensure names is an array of strings, even if only one name
            if names.ndim == 0: # Handle single name case
                names = np.array([str(names)])

        except FileNotFoundError:
            print(f"Error: CSV file '{selected_directory / selected_csv}' not found.")
            print("Please ensure the file exists or update the 'base_directory' variable.")
            return
        except Exception as e:
            print(f"Error reading '{selected_csv}': {e}")
            return

        fig, ax = plt.subplots(figsize=(10, 8)) # Create a figure and an axes object
        ax.set_xlabel('Magnitude (average)')
        ax.set_ylabel('$\sigma$') # LaTeX-like formatting for sigma

        if names.size == 0:
            print(f"No file names found in '{selected_csv}'.")
            ax.set_title("No Data Files to Plot")
        else:
            ax.set_title("Magnitude vs. Sigma for Selected Files")
            # Loop over each name to read and plot the corresponding data file
            for name in names:
                data_filename: Path = base_directory / f"{name}{data_file_ext}"

                try:
                    # Use genfromtxt for robust data reading
                    # usecols=(0,1) reads the first two columns (0-indexed)
                    # unpack=True assigns columns directly to variables
                    average, sigma = np.genfromtxt(
                        data_filename,
                        usecols=(0, 1),
                        unpack=True,
                        delimiter=' '
                    )
                    # Plot the data
                    ax.plot(average, sigma, marker='+', linestyle='', label=name)
                except FileNotFoundError:
                    print(f"Warning: Data file '{data_filename}' not found. Skipping.")
                except Exception as e:
                    print(f"Error reading or plotting '{data_filename}': {e}")

        ax.legend(loc='best', fontsize=GLOBAL_FONT_SIZE * 0.8) # Place legend optimally
        ax.grid(True, linestyle=':', alpha=0.6)
        plt.tight_layout() # Adjust layout to prevent labels/titles from overlapping
        plt.show() # Display the plot
        print("--- Data from Files Plot Displayed ---")


def main() -> None:
    """
    Orchestrates the execution of both plotting demonstrations.
    """
    print("=" * 70)
    print("Starting Matplotlib & NumPy Plotting Demonstrations")
    print("=" * 70)

    # --- Part 1: Linear Functions ---
    plot_linear_functions()

    # --- Part 2: Data from Files ---
    # Define dummy data for the .dat files
    dummy_dat_contents: Dict[str, str] = {
        "fileA": "1 10.5\n2 12.3\n3 15.1\n4 18.0\n",
        "fileB": "5 20.1\n6 22.5\n7 25.0\n8 28.2\n",
        "fileC": "9 30.0\n10 32.1\n11 35.5\n12 38.0\n"
    }
    create_dummy_data_files(DATA_FILES_BASE_DIR, SELECTED_CSV_FILENAME, DATA_FILE_EXTENSION, dummy_dat_contents)

    plot_data_from_files(
        base_directory=DATA_FILES_BASE_DIR,
        selected_csv=SELECTED_CSV_FILENAME,
        data_file_ext=DATA_FILE_EXTENSION
    )

    print("\n" + "=" * 70)
    print("All Plotting Demonstrations Complete")
    print("=" * 70)

    # Optional: Clean up dummy files and directory
    # import shutil
    # if DATA_FILES_BASE_DIR.exists():
    #     print(f"\nCleaning up dummy directory: {DATA_FILES_BASE_DIR}")
    #     shutil.rmtree(DATA_FILES_BASE_DIR)


if __name__ == '__main__':
    main()