#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
File Splitter by Line Count
========================================

This script provides a utility to split a large text file into multiple
smaller files, each containing a fixed number of lines. It is useful for
processing large datasets in manageable chunks.

No external packages are required beyond the standard Python library.
"""

# --- Standard Library Imports ---
import sys
from pathlib import Path


def split_file_by_lines(
    input_file: Path,
    output_dir: Path,
    lines_per_file: int = 106,
    prefix: str = "chunk",
) -> None:
    """
    Split a large text file into smaller files, each containing a fixed number of lines.

    Each output file will be named using the provided `prefix` followed by a
    sequential index (e.g., 'chunk_0000.txt', 'chunk_0001.txt').

    Args:
        input_file (Path): The `pathlib.Path` object pointing to the input text file.
        output_dir (Path): The `pathlib.Path` object specifying the directory
                           where the output chunk files will be saved.
        lines_per_file (int): The maximum number of lines to write into each
                              output file. Defaults to 106.
        prefix (str): A string prefix for the names of the output chunk files.
                      Defaults to "chunk".
    Raises:
        FileNotFoundError: If the specified `input_file` does not exist.
        IOError: If there's an issue reading the input file or writing to output files.
    """
    # Ensure the output directory exists. If it doesn't, create it and any necessary
    # parent directories.
    output_dir.mkdir(parents=True, exist_ok=True)

    # Check if the input file exists before attempting to open it.
    if not input_file.is_file():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    current_output_file = None  # Initialize file handle for the current output chunk.
    file_index = 0  # Counter for the output chunk files.

    try:
        # Open the large input file for reading. Using 'utf-8' encoding is good practice
        # for general text files.
        with input_file.open("r", encoding="utf-8") as bigfile:
            # Iterate through each line of the input file, keeping track of the line number.
            for lineno, line in enumerate(bigfile):
                # Check if it's time to start a new output file (i.e., every `lines_per_file` lines).
                if lineno % lines_per_file == 0:
                    # If an output file is currently open, close it before starting a new one.
                    if current_output_file:
                        current_output_file.close()

                    # Construct the filename for the new chunk.
                    # Use f-string formatting with zero-padding for the file index.
                    output_filename = output_dir / f"{prefix}_{file_index:04d}.txt"
                    # Open the new output file for writing.
                    current_output_file = output_filename.open("w", encoding="utf-8")
                    print(f"Created new chunk file: {output_filename}")
                    file_index += 1  # Increment the chunk file index.

                # Write the current line from the big file to the current small file.
                if current_output_file:  # Ensure a file is open before writing.
                    current_output_file.write(line)
                else:
                    # This case should ideally not be reached if `lines_per_file` is > 0.
                    raise IOError("Failed to open the first output chunk file.")

    except IOError as e:
        print(f"An I/O error occurred: {e}", file=sys.stderr)
        raise  # Re-raise the exception after printing.
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        raise
    finally:
        # Ensure the last opened output file is closed, even if an error occurred.
        if current_output_file:
            current_output_file.close()
            print("All chunk files closed.")


def main() -> None:
    """
    Main function to execute the file splitting process.

    This function defines the input file path, output directory, and splitting
    parameters, then calls the `split_file_by_lines` function.
    """
    # Define the path to the input file that needs to be split.
    # IMPORTANT: Replace "path-to-file/input_data.TAB" with the actual
    # absolute or relative path to your large text file.
    input_data_file = Path("path-to-file/input_data.TAB")

    # Define the directory where the smaller chunk files will be saved.
    # IMPORTANT: Replace "path-to-file/output_chunks" with your desired
    # output directory.
    output_chunks_directory = Path("path-to-file/output_chunks")

    print(f"Attempting to split '{input_data_file}' into chunks in '{output_chunks_directory}'.")
    try:
        split_file_by_lines(
            input_file=input_data_file,
            output_dir=output_chunks_directory,
            lines_per_file=106,  # Number of lines per output file.
            prefix="data_chunk",  # Prefix for the output filenames.
        )
        print("File splitting completed successfully.")
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)  # Exit with an error code.
    except IOError as e:
        print(f"Error during file operation: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `Path`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()