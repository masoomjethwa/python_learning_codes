#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-06-2025-07-24

"""
This script demonstrates how to read a CSV (or text) file into a pandas DataFrame,
specifying various parsing options such as column separator, quote character,
handling of missing values, and selecting specific columns.
It then prints the first few records of the loaded DataFrame.
"""

import pandas as pd
from pathlib import Path
from typing import Final, Union, List

# pip install pandas

# --- Configuration Constants ---
INPUT_FILENAME: Final[str] = "path-to-file"
COLUMN_SEPARATOR: Final[str] = ","
QUOTE_CHARACTER: Final[str] = '"'
NA_VALUES: Final[Union[int, List[int]]] = -9999  # Values to be interpreted as NaN
USE_COLUMNS: Final[List[int]] = [0, 1, 2, 3]  # Columns to parse
DECIMAL_SEPARATOR: Final[str] = "."  # Character to recognize as decimal point


def create_dummy_data_file(filename: str) -> None:
    """
    Creates a dummy CSV/text file for demonstration purposes if it doesn't exist.
    This file will contain data that mimics the expected input, including
    missing values represented by NA_VALUES.
    """
    file_path = Path(filename)
    
    if not file_path.exists():
        print(f"Creating dummy file: '{filename}'...")

        content = (
            "ColA,ColB,ColC,ColD,ColE\n"
            "Name1,100,10.5,-9999,ExtraData1\n"
            "Name2,200,20.1,45.6,ExtraData2\n"
            "Name3,-9999,30.0,55.0,ExtraData3\n"
            "Name4,400,40.9,-9999,ExtraData4\n"
            "Name5,500,50.2,65.3,ExtraData5\n"
        )
        file_path.write_text(content)
        print(f"Dummy file '{filename}' created successfully.")
    else:
        print(f"Dummy file '{filename}' already exists.")


def read_and_process_csv(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file into a pandas DataFrame with specific options for handling 
    missing values, delimiters, and column selection.
    
    Args:
        file_path: Path to the CSV file.

    Returns:
        pd.DataFrame: DataFrame containing the loaded data.
    """
    try:
        df = pd.read_csv(
            file_path,
            sep=COLUMN_SEPARATOR,
            quotechar=QUOTE_CHARACTER,
            na_values=NA_VALUES,
            usecols=USE_COLUMNS,
            decimal=DECIMAL_SEPARATOR,
        )
        return df

    except FileNotFoundError:
        raise FileNotFoundError(f"Error: The file '{file_path}' was not found.")
    except pd.errors.EmptyDataError:
        raise ValueError(f"Error: The file '{file_path}' is empty.")
    except pd.errors.ParserError as e:
        raise ValueError(f"Error: Parsing issue with '{file_path}': {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error occurred: {e}")


def print_dataframe_info(df: pd.DataFrame) -> None:
    """
    Prints basic information and statistics of the DataFrame for inspection.
    
    Args:
        df: pandas DataFrame to be inspected.
    """
    print("\nSuccessfully loaded DataFrame.")
    print("First 5 records:")
    print(df.head())  # Print first 5 records

    print("\nDataFrame Info:")
    df.info()  # Show metadata of the DataFrame

    print("\nDataFrame Description:")
    print(df.describe())  # Print summary statistics


def main() -> None:
    """
    Main function to demonstrate reading and processing a CSV file.
    It ensures the dummy file exists, reads it into a DataFrame, and prints its details.
    """
    # Ensure the dummy file exists for the demonstration
    create_dummy_data_file(INPUT_FILENAME)

    print(f"\n--- Reading data from '{INPUT_FILENAME}' ---")
    
    try:
        # Read the data into a DataFrame
        df = read_and_process_csv(INPUT_FILENAME)

        # Print DataFrame information
        print_dataframe_info(df)

    except (FileNotFoundError, ValueError, RuntimeError) as e:
        print(f"Error: {e}")

    print("\n--- Script execution finished ---")

    # Optional: Clean up the dummy file after the demonstration
    # file_path = Path(INPUT_FILENAME)
    # if file_path.exists():
    #     print(f"Removing dummy file: '{INPUT_FILENAME}'.")
    #     file_path.unlink()


if __name__ == "__main__":
    main()
