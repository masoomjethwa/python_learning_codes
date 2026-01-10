#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install typing

"""
Extract and Save Regex-Matched Chunks from CSV File
===================================================

Reads a CSV file, extracts text chunks matching a regex pattern, and saves
each chunk as a separate CSV file in the output directory.
"""

from pathlib import Path
import re
from typing import List


def extract_and_save_chunks(
    input_file: Path, output_dir: Path, pattern: str
) -> None:
    """
    Extract text chunks matching the regex pattern from the input file
    and save each chunk into separate numbered CSV files in the output directory.

    Args:
        input_file (Path): Path to the input CSV file.
        output_dir (Path): Directory where output files will be saved.
        pattern (str): Regex pattern to extract chunks.
    """
    if not input_file.exists():
        print(f"❌ Input file not found: {input_file}")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    data = input_file.read_text(encoding="utf-8")

    # Extract matching chunks using multiline and dotall flags for correct matching across lines
    found_chunks: List[str] = re.findall(pattern, data, flags=re.M | re.S)

    if not found_chunks:
        print("⚠️ No matching data found with the provided pattern.")
        return

    for idx, chunk in enumerate(found_chunks, start=1):
        output_file = output_dir / f"{idx}.csv"
        output_file.write_text(chunk, encoding="utf-8")
        print(f"✔️ Wrote chunk {idx} to {output_file}")


def main() -> None:
    """
    Main routine to run the extraction and saving process.
    """
    input_path = Path("path-to-file/MGS_1999.csv")
    output_folder = Path("path-to-file/output_chunks")

    # Regex pattern to match chunks starting with ',1999' and ending before the next ',1999'
    regex_pattern = r"\n*(,1999.*?\n,1999)\n*"

    extract_and_save_chunks(input_path, output_folder, regex_pattern)


if __name__ == "__main__":
    main()
