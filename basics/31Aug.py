#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-25072025
# pip install numpy

from pathlib import Path
import numpy as np


def create_and_save_array(file_path: Path) -> None:
    """
    Creates a 5x8 NumPy array with values from 0 to 117 stepping by 3,
    and saves it as a CSV file with a header.

    Args:
        file_path (Path): Path to save the CSV file.
    """
    # Generate array values from 0 to 117 with step size 3 and reshape to 5 rows, 8 columns
    array = np.arange(0, 120, 3).reshape(5, 8)
    # Save array to CSV, removing default '#' comment prefix in header
    np.savetxt(
        file_path,
        array,
        delimiter=",",
        fmt="%3i",
        header="Created by NumPy",
        comments="",
    )


def main() -> None:
    """
    Main function to create the array and save it to the specified path.
    """
    output_path = Path("path-to-file")
    create_and_save_array(output_path)
    print(f"Array saved successfully to {output_path}")


if __name__ == "__main__":
    main()
