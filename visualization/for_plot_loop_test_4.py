#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-06-2025-07-24

"""
This script demonstrates reading a CSV file into a pandas DataFrame,
handling specific NA values, attempting to convert columns to numeric types,
and then visualizing selected data columns across multiple subplots using Matplotlib.

It addresses key issues from the original Python 2 code, including:
- Hardcoded absolute paths replaced with relative paths for portability.
- Correct assignment of DataFrame type conversion results.
- Dynamic generation of subplots for readability and maintainability.
- Robust error handling for file operations and data access.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Final, List, Tuple, Union

# pip install pandas matplotlib

# --- Configuration Constants ---
INPUT_FILENAME: Final[str] = "path-to-file"  # Relative path for portability
CSV_HEADER_ROW: Final[int] = 1  # Row to use as header (0-indexed, so 1 means the 2nd row)
CSV_SEPARATOR: Final[str] = ','  # Delimiter for CSV files
QUOTE_CHARACTER: Final[str] = '"'  # Character used for quoting fields
NA_VALUES_LIST: Final[List[str]] = ['-9999']  # NA values to interpret as NaN
KEEP_DEFAULT_NA: Final[bool] = False  # Whether to keep pandas' default NA values

# Subplot grid layout (rows, columns)
SUBPLOT_GRID: Final[Tuple[int, int]] = (3, 4)

# Configuration for plotting specific columns
PLOT_CONFIG: Final[List[Tuple[int, int, int]]] = [
    (1, 1, 10), (2, 13, 14), (3, 13, 14), (4, 13, 14),
    (5, 13, 14), (6, 13, 14), (7, 13, 14), (8, 13, 14),
    (9, 13, 14), (10, 13, 14), (11, 13, 14), (12, 13, 14),
]

def create_dummy_data_file(filename: str) -> None:
    """
    Creates a dummy CSV file for demonstration purposes if it doesn't exist.
    The file contains enough columns and includes NA values as specified.
    """
    file_path: Path = Path(filename)
    if not file_path.exists():
        print(f"Creating dummy file: '{filename}'...")
        content = (
            "H0,H1,H2,H3,H4,H5,H6,H7,H8,H9,H10,H11,H12,H13,H14\n"
            "Col_A,Col_B,Col_C,Col_D,Col_E,Col_F,Col_G,Col_H,Col_I,Col_J,Col_K,Col_L,Col_M,Col_N,Col_O\n"
            "1,1.1,2.1,3.1,4.1,5.1,6.1,7.1,8.1,9.1,10.1,11.1,12.1,13.1,14.1\n"
            "2,2.2,3.2,4.2,5.2,6.2,7.2,8.2,9.2,10.2,11.2,12.2,13.2,14.2\n"
            "3,3.3,-9999,5.3,6.3,7.3,8.3,9.3,10.3,11.3,12.3,13.3,14.3\n"
            "4,4.4,5.4,6.4,7.4,8.4,9.4,10.4,11.4,12.4,13.4,14.4\n"
            "5,5.5,6.5,7.5,8.5,9.5,10.5,11.5,12.5,13.5,14.5\n"
            "6,6.6,7.6,8.6,9.6,10.6,11.6,12.6,13.6,14.6,15.6,16.6,17.6,18.6,19.6\n"
        )
        file_path.write_text(content)
        print(f"Dummy file '{filename}' created successfully.")
    else:
        print(f"Dummy file '{filename}' already exists.")

def main() -> None:
    """
    Main function to execute the data loading, processing, and plotting.
    """
    create_dummy_data_file(INPUT_FILENAME)

    print(f"\n--- Reading data from '{INPUT_FILENAME}' ---")
    try:
        df1 = pd.read_csv(
            Path(INPUT_FILENAME),
            header=CSV_HEADER_ROW,
            sep=CSV_SEPARATOR,
            quotechar=QUOTE_CHARACTER,
            na_values=NA_VALUES_LIST,
            keep_default_na=KEEP_DEFAULT_NA
        )
        print("DataFrame loaded successfully. Initial 5 rows:")
        print(df1.head())
        print(f"\nDataFrame shape: {df1.shape}")

    except FileNotFoundError:
        print(f"Error: The file '{INPUT_FILENAME}' was not found.")
        return
    except pd.errors.EmptyDataError:
        print(f"Error: The file '{INPUT_FILENAME}' is empty.")
        return
    except Exception as e:
        print(f"An unexpected error occurred during file reading: {e}")
        return

    print("\n--- Attempting to convert DataFrame columns to numeric types ---")
    # CRITICAL FIX: The result of .apply() must be assigned back to the DataFrame
    df1 = df1.apply(lambda col: pd.to_numeric(col, errors='ignore'))
    print("\nDataFrame after attempting numeric conversion (first 5 rows):")
    print(df1.head())
    print("\nDataFrame dtypes after conversion:")
    print(df1.dtypes)

    print(f"\n--- Generating {SUBPLOT_GRID[0]}x{SUBPLOT_GRID[1]} subplots ---")
    fig, axs = plt.subplots(
        nrows=SUBPLOT_GRID[0],
        ncols=SUBPLOT_GRID[1],
        figsize=(SUBPLOT_GRID[1] * 4, SUBPLOT_GRID[0] * 3),  # Adjust figsize dynamically
        constrained_layout=True  # Automatically adjust subplot params for a tight layout
    )
    axs_flat = axs.flatten()

    for i, (subplot_pos, x_col_idx, y_col_idx) in enumerate(PLOT_CONFIG):
        ax = axs_flat[i]

        try:
            x_data = df1.iloc[:, x_col_idx]
            y_data = df1.iloc[:, y_col_idx]

            # Drop NaNs for plotting, as plot() might not handle them gracefully
            plot_df = pd.DataFrame({'x': x_data, 'y': y_data}).dropna()

            if not plot_df.empty:
                ax.plot(plot_df['x'], plot_df['y'], marker='o', linestyle='-', markersize=4)
                ax.set_title(f'Plot {subplot_pos}: Col {x_col_idx} vs {y_col_idx}')
                ax.set_xlabel(f'Column {x_col_idx}')
                ax.set_ylabel(f'Column {y_col_idx}')
                ax.grid(True, linestyle=':', alpha=0.6)
            else:
                ax.text(0.5, 0.5, 'No data to plot (all NaN)', horizontalalignment='center',
                        verticalalignment='center', transform=ax.transAxes, color='gray')
                ax.set_title(f'Plot {subplot_pos}: Col {x_col_idx} vs {y_col_idx}')
                ax.set_xlabel(f'Column {x_col_idx}')
                ax.set_ylabel(f'Column {y_col_idx}')

        except IndexError:
            ax.text(0.5, 0.5, 'Column(s) out of bounds', horizontalalignment='center',
                    verticalalignment='center', transform=ax.transAxes, color='red')
            ax.set_title(f'Plot {subplot_pos} (Error)')
            ax.set_xlabel(f'Column {x_col_idx}')
            ax.set_ylabel(f'Column {y_col_idx}')
            print(f"Warning: Column index out of bounds for subplot {subplot_pos} (x:{x_col_idx}, y:{y_col_idx}).")
        except Exception as e:
            ax.text(0.5, 0.5, f'Plotting Error: {e}', horizontalalignment='center',
                    verticalalignment='center', transform=ax.transAxes, color='red', fontsize=8)
            ax.set_title(f'Plot {subplot_pos} (Error)')
            print(f"Error plotting subplot {subplot_pos} (x:{x_col_idx}, y:{y_col_idx}): {e}")

    fig.suptitle(f'Data Visualization from {INPUT_FILENAME}', fontsize=16)
    plt.show()
    print("\n--- Plots displayed. Script finished.")

    # Optional: Clean up the dummy file after the demonstration
    # file_path = Path(INPUT_FILENAME)
    # if file_path.exists():
    #     print(f"Removing dummy file: '{INPUT_FILENAME}'.")
    #     file_path.unlink()

if __name__ == "__main__":
    main()
