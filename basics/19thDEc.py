#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]

# pip install --upgrade csv  # standard library; no install needed

from __future__ import annotations

import csv
from pathlib import Path


def read_gps_latitudes(file_path: Path) -> list[float]:
    """
    Reads GPS latitude values from a CSV file.

    Args:
        file_path (Path): Path to the CSV file.

    Returns:
        list[float]: A list of latitude coordinates extracted from the file.
    """
    latitudes: list[float] = []

    # Open the CSV file safely with UTF-8 encoding and proper newline handling
    with file_path.open(mode="r", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        # Validate presence of 'lat' column in CSV header
        match reader.fieldnames:
            case None:
                raise ValueError("CSV file has no header row.")
            case fieldnames if "lat" not in fieldnames:
                raise ValueError("CSV header missing required 'lat' column.")
            case _:
                pass  # Header contains 'lat'

        # Parse each row and collect latitude values
        for row in reader:
            try:
                latitudes.append(float(row["lat"]))
            except (ValueError, KeyError) as exc:
                # Skip rows with invalid or missing latitude values
                print(f"Skipping invalid row {row}: {exc}")

    return latitudes


def main() -> None:
    """
    Main execution function: reads GPS latitudes from CSV and prints them.
    """
    # Use placeholder path to generalize the code
    gps_file_path = Path("path-to-file")

    # Check if the file exists before processing
    if not gps_file_path.exists():
        print(f"Error: File not found at {gps_file_path}")
        return

    try:
        # Extract latitude coordinates from CSV
        latitudes = read_gps_latitudes(gps_file_path)
        print("Latitude coordinates:")
        for lat in latitudes:
            print(f"  {lat:.6f}")
    except Exception as exc:
        print(f"Failed to read GPS data: {exc}")


if __name__ == "__main__":
    main()
