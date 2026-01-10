#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
CSV File Splitter by Line Count
========================================

This script provides a utility to split a large CSV file into multiple
smaller text files, each containing a fixed number of lines. It is useful for
breaking down large datasets into more manageable chunks for further processing.

No external packages are required beyond the standard Python library.
"""

# --- Standard Library Imports ---
import sys
from pathlib import Path


def split_csv_by_lines(
    input_csv: Path,
    output_dir: Path,
    lines_per_file: int = 106,
    filename_prefix: str = "small_file",
) -> None:
    """
    Splits a CSV file into multiple smaller text files, each containing a fixed number of lines.

    Each output file will be named using the provided `filename_prefix` followed by a
    sequential, zero-padded number (e.g., 'small_file_0001.txt', 'small_file_0002.txt').
    The original file's extension is not preserved in the output chunks, as they are
    treated as generic text files.

    Args:
        input_csv (Path): The `pathlib.Path` object pointing to the input CSV file.
        output_dir (Path): The `pathlib.Path` object specifying the directory
                           where the output chunk files will be saved.
        lines_per_file (int): The maximum number of lines to write into each
                              output file. Defaults to 106. Must be a positive integer.
        filename_prefix (str): A string prefix for the names of the output chunk files.
                               Defaults to "small_file".

    Raises:
        FileNotFoundError: If the specified `input_csv` file does not exist.
        ValueError: If `lines_per_file` is not a positive integer.
        IOError: If there's an issue reading the input file or writing to output files.
    """
    # Validate input arguments.
    if not input_csv.is_file():
        raise FileNotFoundError(f"Input CSV file not found: {input_csv}")
    if not isinstance(lines_per_file, int) or lines_per_file <= 0:
        raise ValueError("`lines_per_file` must be a positive integer.")

    # Ensure the output directory exists. If it doesn't, create it and any necessary
    # parent directories.
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Output directory ensured: {output_dir}")

    current_output_file = None  # Initialize file handle for the current output chunk.
    file_index = 0  # Counter for the output chunk files (0-based for internal logic).

    try:
        # Open the large input CSV file for reading. Using 'utf-8' encoding is
        # generally recommended for text files.
        with input_csv.open("r", encoding="utf-8") as bigfile:
            # Iterate through each line of the input file, keeping track of the line number.
            for lineno, line in enumerate(bigfile):
                # If it's the first line of a new chunk, or the very first line of the file,
                # close the previous file (if any) and open a new one.
                if lineno % lines_per_file == 0:
                    # Close the previously opened small file, if one exists.
                    if current_output_file:
                        current_output_file.close()

                    # Calculate the 1-based file number for the output filename.
                    display_file_number = file_index + 1
                    # Construct the filename for the new chunk, using zero-padding for consistency.
                    output_filename = output_dir / f"{filename_prefix}_{display_file_number:04d}.txt"
                    
                    # Open the new output file for writing.
                    current_output_file = output_filename.open("w", encoding="utf-8")
                    print(f"Creating new chunk file: {output_filename}")
                    file_index += 1  # Increment the internal chunk file index.

                # Write the current line from the big file to the current small file.
                # This check ensures we don't try to write before a file is opened (e.g., if input is empty).
                if current_output_file:
                    current_output_file.write(line)
                else:
                    # This case should ideally not be reached given the logic, but acts as a safeguard.
                    raise IOError("Internal error: No output file was opened for writing.")

    except IOError as e:
        # Catch and report I/O specific errors during file operations.
        print(f"An I/O error occurred during file splitting: {e}", file=sys.stderr)
        raise  # Re-raise the exception after printing for external handling.
    except Exception as e:
        # Catch any other unexpected errors during the process.
        print(f"An unexpected error occurred during file splitting: {e}", file=sys.stderr)
        raise
    finally:
        # Ensure the last opened output file is closed, even if an error occurred.
        if current_output_file:
            current_output_file.close()
            print("All chunk files closed.")


def main() -> None:
    """
    Main function to execute the CSV file splitting process.

    This function defines the input CSV file path, the output directory for chunks,
    and the splitting parameters (lines per file, filename prefix), then calls
    the `split_csv_by_lines` function.
    """
    # Define the path to the input CSV file that needs to be split.
    # IMPORTANT: Replace "path-to-file/input_data.csv" with the actual
    # absolute or relative path to your large CSV file.
    input_csv_file = Path("path-to-file/input_data.csv")

    # Define the directory where the smaller chunk files will be saved.
    # IMPORTANT: Replace "path-to-file/output_chunks" with your desired
    # output directory.
    output_chunks_directory = Path("path-to-file/output_chunks")

    print(f"Initiating split for '{input_csv_file}' into chunks in '{output_chunks_directory}'.")
    try:
        split_csv_by_lines(
            input_csv=input_csv_file,
            output_dir=output_chunks_directory,
            lines_per_file=106,      # Number of lines per output file.
            filename_prefix="data_chunk",  # Prefix for the output filenames.
        )
        print("CSV file splitting completed successfully.")
    except (FileNotFoundError, ValueError, IOError) as e:
        # Catch specific errors from the splitting function and report them to the user.
        print(f"File splitting failed: {e}", file=sys.stderr)
        sys.exit(1)  # Exit with an error code.
    except Exception as e:
        # Catch any other unexpected errors.
        print(f"An unhandled error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `Path`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()