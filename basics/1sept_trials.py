#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install typing  # Note: typing is included in Python 3.5+, this line is optional

"""
Split Large Text Files into Smaller Parts
=========================================

Prompts the user for file names and splits each file into parts with a specified
number of lines per part. Each part includes the original header.
"""

# === Standard Library Imports ===
from pathlib import Path


def get_input_file_paths() -> list[Path]:
    """
    Prompt the user to input file names until 'Done' is entered.

    Returns:
        list[Path]: List of file paths to process.
    """
    file_paths: list[Path] = []
    count = 1

    while True:
        file_name = input(f"File Name {count} (enter 'Done' to finish): ").strip()

