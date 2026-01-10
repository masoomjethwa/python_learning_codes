#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

"""
This script processes multiple CSV files found in the current directory,
reads data using pandas, and generates two subplots for each CSV file
using matplotlib. Each plot is displayed sequentially, pausing the script
until the current plot window is closed.
"""

import glob
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from typing import List, Final


# --- Configuration Constants ---
CSV_FILE_PATTERN: Final[str] = '*.csv'  # Pattern to find CSV files
CSV_HEADER_ROW: Final[int] = 1          # Row to use as header (0-indexed, so 1 means the 2nd row)
CSV_SEPARATOR: Final[str] = ','         # Delimiter for CSV files

# Column indices for plotting (0-indexed)
X1_COLUMN_INDEX: Final[int] = 1
Y1_COLUMN_INDEX: Final[int] = 2
X2_COLUMN_INDEX: Final[int] = 3
Y2_COLUMN_INDEX: Final[int] = 4


def create_dummy_csv_files(num_files: int = 2) -> None:
    """
    Creates dummy CSV files for demonstration purposes if they don't exist.
    """
    print("--- Setting up dummy CSV files for demonstration ---")
    for i in range(1, num_files + 1):
        file_name = f"data_{i}.csv"
        file_path = Path(file_name)
        if not file_path.exists():
            print(f"Creating dummy file: {file_name}")
            content = "DummyColumnA,X_Plot1,Y_Plot1,X_Plot2,Y_Plot2\n" \
                      "ID,Value1,Value2,Value3,Value4\n"
            for j in range(1, 6):  # 5 data rows
                content += f"{j},{j*10 + i},{j*100 + i},{j*20 + i},{j*200 + i}\n"
            file_path.write_text(content)
        else:
            print(f"Dummy file '{file_name}' already exists.")
    print("--- Dummy CSV setup complete ---")


def main() -> None:
    """
    Main function to find CSV files, read them, and plot specified columns.
    For each CSV file found, it generates a new figure with two subplots
    and displays it. The script pauses until each plot window is closed.
    """
    create_dummy_csv_files()  # Ensure dummy files exist for the demo

    # Use pathlib.Path.glob for a modern and robust way to find files
    csv_files: List[Path] = list(Path('.').glob(CSV_FILE_PATTERN))

    if not csv_files:
        print(f"No CSV files found matching '{CSV_FILE_PATTERN}' in the current directory.")
        return

    print(f"\n--- Found {len(csv_files)} CSV file(s). Processing... ---")

    for file_path in csv_files:
        print(f"\nProcessing file: '{file_path.name}'")
        try:
            df = pd.read_csv(file_path, header=CSV_HEADER_ROW, sep=CSV_SEPARATOR)

            required_cols = max(X1_COLUMN_INDEX, Y1_COLUMN_INDEX, X2_COLUMN_INDEX, Y2_COLUMN_INDEX) + 1
            if df.shape[1] < required_cols:
                print(f"  Error: '{file_path.name}' has only {df.shape[1]} columns, but {required_cols} are required for plotting.")
                continue  # Skip to the next file

            fig, axs = plt.subplots(nrows=2, ncols=1, figsize=(10, 8))
            fig.suptitle(f'Data from {file_path.name}', fontsize=16)

            # Plot 1: X1 vs Y1
            axs[0].plot(df.iloc[:, X1_COLUMN_INDEX], df.iloc[:, Y1_COLUMN_INDEX])
            axs[0].set_title(f'Plot 1: X{X1_COLUMN_INDEX} vs Y{Y1_COLUMN_INDEX}')
            axs[0].set_xlabel(f'Column {X1_COLUMN_INDEX}')
            axs[0].set_ylabel(f'Column {Y1_COLUMN_INDEX}')
            axs[0].grid(True, linestyle=':', alpha=0.7)

            # Plot 2: X2 vs Y2
            axs[1].plot(df.iloc[:, X2_COLUMN_INDEX], df.iloc[:, Y2_COLUMN_INDEX])
            axs[1].set_title(f'Plot 2: X{X2_COLUMN_INDEX} vs Y{Y2_COLUMN_INDEX}')
            axs[1].set_xlabel(f'Column {X2_COLUMN_INDEX}')
            axs[1].set_ylabel(f'Column {Y2_COLUMN_INDEX}')
            axs[1].grid(True, linestyle=':', alpha=0.7)

            plt.tight_layout(rect=[0, 0.03, 1, 0.95])  # Adjust layout
            plt.show()

        except pd.errors.EmptyDataError:
            print(f"  Warning: '{file_path.name}' is empty and could not be processed.")
        except pd.errors.ParserError as e:
            print(f"  Error: Could not parse '{file_path.name}'. Details: {e}")
        except KeyError as e:
            print(f"  Error: Missing expected column in '{file_path.name}'. Details: {e}")
        except Exception as e:
            print(f"  An unexpected error occurred while processing '{file_path.name}': {e}")

    print("\n--- All CSV files processed. ---")


if __name__ == '__main__':
    main()
