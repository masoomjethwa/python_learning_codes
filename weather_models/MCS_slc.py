#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
========================================
MRO Mars Climate Sounder Data Visualization
========================================

This script loads Mars Climate Sounder (MCS) data from a CSV file,
then visualizes specified parameters in a grid of time-series plots.

It demonstrates data loading with pandas and plotting with matplotlib and seaborn.

Required libraries:
# pip install pandas matplotlib seaborn numpy
"""

# --- Standard Library Imports ---
import sys
from pathlib import Path
from typing import Union

# --- Third-Party Imports ---
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np  # Imported but not explicitly used in the plotting logic, kept for general numerical operations.
import seaborn as sns

# Set a global plot style for all figures using seaborn.
# 'darkgrid' provides a dark background with a grid, enhancing readability.
sns.set(style="darkgrid")


def load_mcs_data(file_path: Path) -> pd.DataFrame:
    """
    Load Mars Climate Sounder (MRO MCS) data from a CSV file into a pandas DataFrame.

    This function provides robust file loading with error handling for common issues.

    Args:
        file_path (Path): The `pathlib.Path` object pointing to the input CSV file.

    Returns:
        pd.DataFrame: A pandas DataFrame containing the loaded data.

    Raises:
        FileNotFoundError: If the specified CSV file does not exist.
        RuntimeError: If there's any other error during the CSV reading process.
    """
    if not file_path.is_file():
        raise FileNotFoundError(f"Data file not found at: {file_path}")

    try:
        # Attempt to read the CSV file. pandas handles various CSV formats.
        df = pd.read_csv(file_path)
        if df.empty:
            print(f"Warning: The CSV file '{file_path}' was loaded but is empty.", file=sys.stderr)
        print(f"Successfully loaded data from: {file_path}")
        print(f"DataFrame shape: {df.shape}")
        return df
    except pd.errors.EmptyDataError:
        raise RuntimeError(f"The CSV file '{file_path}' is empty or contains no parsable data.")
    except pd.errors.ParserError as e:
        raise RuntimeError(f"Failed to parse CSV file '{file_path}'. Check file format: {e}")
    except Exception as e:
        # Catch any other general exceptions during file loading.
        raise RuntimeError(f"An unexpected error occurred while loading data from {file_path}: {e}")


def plot_mcs_parameters(
    data: pd.DataFrame, parameters: list[str], output_file: Path | None = None
) -> None:
    """
    Plot selected MCS parameters as time series in a 2x3 grid layout.

    Each parameter will be plotted against its index (representing time order),
    providing a visual overview of data trends.

    Args:
        data (pd.DataFrame): The pandas DataFrame containing the MCS data.
                             It must include the columns specified in `parameters`.
        parameters (list[str]): A list of column names (strings) from the DataFrame
                                to be plotted. Exactly 6 parameters are required
                                to fit the 2x3 grid layout.
        output_file (Path | None): If provided, the generated figure will be saved
                                   to this file path (e.g., as a PNG). If `None`,
                                   the plot will be displayed interactively.
    Raises:
        ValueError: If the number of parameters is not exactly 6.
        KeyError: If any specified parameter column is not found in the DataFrame.
    """
    if len(parameters) != 6:
        raise ValueError(
            f"Expected exactly 6 parameters for a 2x3 plot layout, but got {len(parameters)}."
        )

    # Create a figure and a 2x3 grid of subplots.
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    # Flatten the 2D array of axes objects into a 1D array for easier iteration.
    axes = axes.flatten()

    # Iterate through each parameter and plot it on a separate subplot.
    for idx, param in enumerate(parameters):
        if param not in data.columns:
            # Raise an error if a requested parameter column is missing from the data.
            raise KeyError(f"Parameter column '{param}' not found in the loaded data.")

        # Plot the parameter data. Assuming 'index' represents time or observation order.
        axes[idx].plot(data.index, data[param], label=param, linewidth=1.5)
        axes[idx].set_title(f"{param} over Observation Index")  # Set subplot title.
        axes[idx].set_xlabel("Observation Index")  # X-axis label.
        axes[idx].set_ylabel(param)  # Y-axis label.
        axes[idx].legend(loc="best")  # Display legend for the parameter.
        axes[idx].grid(True)  # Ensure grid is visible as per 'darkgrid' style.

    # Adjust subplot parameters for a tight layout, preventing labels from overlapping.
    plt.tight_layout()

    # Save or show the plot based on the `output_file` argument.
    if output_file:
        try:
            # Ensure the output directory exists before saving.
            output_file.parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_file, dpi=300, bbox_inches="tight")
            print(f"Plot saved successfully to: {output_file}")
        except Exception as e:
            print(f"Error saving plot to '{output_file}': {e}", file=sys.stderr)
    else:
        plt.show()


def main() -> None:
    """
    Main entry point for the MCS data visualization script.

    This function handles:
    1. Defining the path to the MCS CSV data file.
    2. Specifying the parameters to be plotted.
    3. Loading the data.
    4. Calling the plotting function.
    """
    # Define the path to the MCS CSV data file.
    # IMPORTANT: Replace "path/to/mcs/csvs/example_mcs_data.csv" with the actual
    # absolute or relative path to your Mars Climate Sounder CSV file.
    data_file_path = Path("path/to/mcs/csvs/example_mcs_data.csv")

    # Define the list of parameters (column names) from the CSV to be plotted.
    # Ensure these names exactly match the column headers in your CSV file.
    # Exactly 6 parameters are required for the 2x3 plot layout.
    parameters_to_plot = [
        "temperature",
        "pressure",
        "altitude",
        "latitude",
        "longitude",
        "dust_opacity",
    ]

    print(f"Attempting to load data from: {data_file_path}")
    try:
        mcs_data = load_mcs_data(data_file_path)
    except (FileNotFoundError, RuntimeError) as e:
        print(f"Critical error: {e}", file=sys.stderr)
        sys.exit(1)  # Exit with an error code if data loading fails.

    print(f"Attempting to plot parameters: {parameters_to_plot}")
    try:
        # Call the plotting function. To save the plot, provide an output file path:
        # output_plot_path = Path("./mcs_parameters_plot.png")
        # plot_mcs_parameters(mcs_data, parameters_to_plot, output_file=output_plot_path)
        plot_mcs_parameters(mcs_data, parameters_to_plot)
    except (ValueError, KeyError) as e:
        print(f"Plotting error: {e}", file=sys.stderr)
        sys.exit(1)  # Exit with an error code if plotting fails due to invalid parameters.


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[str]`, `Path | None`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()