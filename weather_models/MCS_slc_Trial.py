#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
File Header Reader and Astropy Data Loader
========================================

This script is designed to demonstrate how to:
1. Read the first few header lines from a text file.
2. Load the entire data content of the file as an Astropy Table,
   which is particularly useful for astronomical data files (e.g., FITS, ASCII tables).

It expects the file path as a command-line argument.

Required libraries:
# pip install astropy
"""

# --- Standard Library Imports ---
import sys
from pathlib import Path

# --- Third-Party Imports ---
from astropy.io import ascii
# Astropy is a core Python package for astronomy.
# `astropy.io.ascii` is used for reading and writing ASCII tables.


def read_headers(file_path: Path, num_lines: int = 4) -> list[str]:
    """
    Reads a specified number of header lines from the beginning of a file.

    This function opens the file and reads `num_lines` from the start,
    stripping leading/trailing whitespace from each line.

    Args:
        file_path (Path): The `pathlib.Path` object pointing to the input file.
        num_lines (int): The number of lines to read as headers. Defaults to 4.

    Returns:
        list[str]: A list containing the read header lines. Each line is stripped
                   of leading/trailing whitespace.

    Raises:
        FileNotFoundError: If the specified `file_path` does not exist.
        IOError: If there's an issue reading the file (e.g., permissions).
    """
    if not file_path.is_file():
        raise FileNotFoundError(f"File not found at: {file_path}")

    headers: list[str] = []
    try:
        # Open the file in read mode with 'utf-8' encoding.
        with file_path.open("r", encoding="utf-8") as f:
            for _ in range(num_lines):
                line = f.readline()
                if not line:  # Stop if end of file is reached prematurely.
                    break
                headers.append(line.strip())  # Strip whitespace and add to list.
        print(f"Successfully read {len(headers)} header lines from '{file_path}'.")
        return headers
    except FileNotFoundError:
        # Re-raise FileNotFoundError explicitly.
        raise
    except IOError as e:
        # Catch other input/output errors (e.g., permission denied).
        raise IOError(f"An I/O error occurred while reading '{file_path}': {e}")
    except Exception as e:
        # Catch any other unexpected errors during header reading.
        raise RuntimeError(f"An unexpected error occurred while reading headers from '{file_path}': {e}")


def main() -> None:
    """
    Main entry point for the script.

    It processes command-line arguments, reads file headers, and attempts to
    load the full data table using Astropy's ASCII reader.
    """
    # Check if a file path argument is provided.
    if len(sys.argv) < 2:
        print("Usage: python script_name.py <file_path>")
        print("Example: python script_name.py path-to-file/my_data.txt")
        sys.exit(1)

    # Get the file path from the command-line arguments.
    file_path_str = sys.argv[1]
    input_file = Path(file_path_str)

    # Validate if the provided path exists and is a file.
    if not input_file.is_file():
        print(f"Error: The specified file '{input_file}' does not exist or is not a file.", file=sys.stderr)
        sys.exit(1)

    print(f"Processing file: {input_file}")

    # --- Read Headers ---
    file_headers: list[str] = []
    try:
        file_headers = read_headers(input_file, num_lines=4)
        if file_headers:
            print("\n--- Header lines from the file ---")
            for h_line in file_headers:
                print(h_line)
            print("----------------------------------\n")
        else:
            print("No header lines could be read or the file is empty.")
    except (FileNotFoundError, IOError, RuntimeError) as e:
        print(f"Error reading headers: {e}", file=sys.stderr)
        sys.exit(1)  # Exit if headers cannot be read.

    # --- Load Data using Astropy ---
    print(f"Attempting to load full data table using Astropy from '{input_file}'...")
    try:
        # `ascii.read` is a versatile function that can automatically detect
        # many ASCII table formats.
        data_table = ascii.read(input_file)
        print(f"Data loaded successfully into an Astropy Table.")
        print(f"Number of rows: {len(data_table)}")
        print(f"Number of columns: {len(data_table.colnames)}")
        print("First 5 rows of the loaded data:\n", data_table[:5])
    except Exception as e:
        # Catch a general Exception from `ascii.read` as it can raise various
        # specific errors depending on parsing issues.
        print(f"Error reading data table from '{input_file}' with Astropy: {e}", file=sys.stderr)
        print("Please ensure the file is a valid ASCII table format that Astropy can parse.", file=sys.stderr)
        sys.exit(1)  # Exit if data loading fails.


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[str]`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()