#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install pandas matplotlib

"""
Plot Subplots from CSV Data
===========================

Loads data from a CSV file and visualizes selected columns using
a 3x4 grid of subplots with matplotlib.
"""

# === Standard Library Imports ===
from pathlib import Path

# === Third-Party Imports ===
import pandas as pd
import matplotlib.pyplot as plt


def load_csv_data(file_path: Path) -> pd.DataFrame:
    """
    Load CSV data from a file into a pandas DataFrame.

    Args:
        file_path (Path): Path to the CSV file.

    Returns:
        pd.DataFrame: Loaded DataFrame with numeric columns parsed.
    """
    df = pd.read_csv(
        file_path,
        header=1,                 # Skip metadata line
        sep=",",                  # Use comma as delimiter
        na_values=["-9999"],      # Treat "-9999" as NaN
        keep_default_na=False     # Don't use default NA values
    )

    # Attempt numeric conversion where possible
    return df.apply(pd.to_numeric, errors="ignore")


def plot_selected_subplots(df: pd.DataFrame) -> None:
    """
    Create a 3x4 grid of subplots using specified column pairs.

    Args:
        df (pd.DataFrame): DataFrame containing the data to plot.
    """
    fig, axes = plt.subplots(nrows=3, ncols=4, figsize=(15, 10))
    axes_flat = axes.flatten()

    # Define which column pairs to use in each subplot (by index)
    column_pairs = [(1, 10)] + [(13, 14)] * 11

    for ax, (x_idx, y_idx) in zip(axes_flat, column_pairs):
        # Check if column indices are valid
        if x_idx < df.shape[1] and y_idx < df.shape[1]:
            ax.plot(df.iloc[:, x_idx], df.iloc[:, y_idx])
            ax.set_xlabel(f"Column {x_idx}")
            ax.set_ylabel(f"Column {y_idx}")
            ax.grid(True)
        else:
            ax.text(0.5, 0.5, "Invalid columns", ha="center", va="center")
            ax.set_axis_off()

    fig.tight_layout()
    plt.show()


def main() -> None:
    """
    Main execution function: loads data and generates subplots.
    """
    file_path = Path("path-to-file/small_file_106.txt")

    if not file_path.exists():
        print(f"❌ Data file not found: {file_path}")
        return

    df = load_csv_data(file_path)
    print(df.head())  # Preview first few rows
    plot_selected_subplots(df)


if __name__ == "__main__":
    main()
