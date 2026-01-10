#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install astropy

from pathlib import Path
from typing import List


def read_file_header(file_path: Path, header_lines: int = 1) -> List[str]:
    """
    Read and return a specified number of header lines from a text file.

    Args:
        file_path (Path): Path to the input file.
        header_lines (int): Number of header lines to read.

    Returns:
        List[str]: List of header lines as strings without trailing newline characters.
    """
    with file_path.open("r", encoding="utf-8") as file:
        return [file.readline().rstrip("\n") for _ in range(header_lines)]


def main() -> None:
    """
    Main function to read and print header lines from a specified file.
    """
    # Replace 'path-to-file' with the actual path where the file resides
    file_path = Path("path-to-file") / "small_file_106.txt"

    headers = read_file_header(file_path)
    for idx, line in enumerate(headers, start=1):
        print(f"Header line {idx}: {line}")


if __name__ == "__main__":
    main()
