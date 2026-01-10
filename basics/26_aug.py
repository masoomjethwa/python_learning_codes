#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-25072025

# pip install astropy

import struct
from pathlib import Path
from sys import argv

from astropy.io import ascii


def skip_header_lines(file_path: Path, num_lines: int = 1) -> list[str]:
    """
    Reads and returns the specified number of header lines from a file.

    Args:
        file_path (Path): Path to the input file.
        num_lines (int): Number of header lines to read.

    Returns:
        list[str]: List of header lines without trailing newlines.
    """
    headers = []
    try:
        with file_path.open('r', encoding='utf-8') as file:
            for _ in range(num_lines):
                headers.append(file.readline().rstrip('\n'))
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as error:
        print(f"Unexpected error while reading headers: {error}")
    return headers


def process_data_file(file_path: Path, header_lines: int = 1) -> None:
    """
    Reads a data file, skipping header lines, and prepares for further processing.

    Args:
        file_path (Path): Path to the data file.
        header_lines (int): Number of header lines to skip.
    """
    headers = skip_header_lines(file_path, header_lines)
    for i, line in enumerate(headers, start=1):
        print(f"Skipped header line {i}: {line}")

    # Placeholder for further data processing
    # Example: Read the remaining file content or use astropy to parse the file.
    # with file_path.open('r', encoding='utf-8') as file:
    #     next(file)  # Skip headers
    #     data = ascii.read(file)
    #     print(f"Loaded data with Astropy:\n{data}")


def main() -> None:
    """
    Main entry point of the script. Handles command line arguments for input file path.
    Defaults to a placeholder path if none provided.
    """
    input_file = Path(argv[1]) if len(argv) > 1 else Path("path-to-file")
    if not input_file.is_file():
        print(f"Error: File '{input_file}' does not exist.")
        return

    # Example for reading a separate data file using Astropy:
    # ddr_file = Path("path-to-file")
    # try:
    #     data = ascii.read(ddr_file)
    #     print(f"DDR data loaded from '{ddr_file}'")
    # except Exception as exc:
    #     print(f"Failed to load DDR data: {exc}")

    process_data_file(input_file)


if __name__ == "__main__":
    main()
