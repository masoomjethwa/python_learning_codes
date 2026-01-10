#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install matplotlib

import csv
import os
from pathlib import Path
from typing import List, Dict, Optional

import matplotlib.pyplot as plt


class RoadDataPlotter:
    """
    Reads road data (IRI, Rut) from CSV files and generates plots.
    """

    def __init__(
        self,
        data_directory: Path = Path("path-to-file"),
        right_iri_title: str = "Right IRI data per mile for 2016 calibrations:",
        left_iri_title: str = "Left IRI data per mile for 2016 calibrations:",
        iri_y_label: str = "IRI value",
        rut_y_label: str = "Rutting value",
        font_size_labels: int = 12,
        font_size_ticks: int = 8,
    ) -> None:
        """
        Initialize the RoadDataPlotter with configuration.

        Args:
            data_directory (Path): Directory containing CSV data files.
            right_iri_title (str): Title for the Right IRI subplot.
            left_iri_title (str): Title for the Left IRI subplot.
            iri_y_label (str): Y-axis label for IRI plots.
            rut_y_label (str): Y-axis label for Rutting plots.
            font_size_labels (int): Font size for axis labels.
            font_size_ticks (int): Font size for axis tick labels.
        """
        self.data_directory = data_directory
        self.right_iri_title = right_iri_title
        self.left_iri_title = left_iri_title
        self.iri_y_label = iri_y_label
        self.rut_y_label = rut_y_label
        self.font_size_labels = font_size_labels
        self.font_size_ticks = font_size_ticks

    def _configure_subplot(
        self, ax: plt.Axes, title: str, ylabel: str
    ) -> None:
        """
        Configure subplot appearance.

        Args:
            ax (plt.Axes): The subplot axes.
            title (str): Title for the subplot.
            ylabel (str): Y-axis label for the subplot.
        """
        ax.grid(True)
        ax.set_ylabel(ylabel, fontsize=self.font_size_labels)
        ax.set_title(title)
        ax.tick_params(axis="both", which="major", labelsize=self.font_size_ticks)

    def plot_iri_and_rut_data(self) -> None:
        """
        Reads CSV files from the data directory and plots Right IRI data.
        Left IRI and Rutting plots are included as commented code for easy enablement.
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

        self._configure_subplot(ax1, self.right_iri_title, self.iri_y_label)
        self._configure_subplot(ax2, self.left_iri_title, self.iri_y_label)

        if not self.data_directory.is_dir():
            print(f"Error: Data directory '{self.data_directory}' does not exist.")
            return

        for filename in os.listdir(self.data_directory):
            file_path = self.data_directory / filename
            if file_path.suffix.lower() != ".csv":
                continue  # Skip non-CSV files

            start_points: List[float] = []
            iri_right_values: List[float] = []
            iri_left_values: List[float] = []  # For left IRI plotting
            rut_values: List[float] = []  # For rutting plotting

            try:
                with file_path.open("r", newline="", encoding="utf-8") as file:
                    reader = csv.DictReader(file)

                    # Normalize and map columns, case-insensitive and strip spaces
                    columns_map: Dict[str, Optional[str]] = {
                        "start-out": None,
                        "iri r e": None,
                        "iri lwp": None,
                        "rut data": None,
                    }

                    if reader.fieldnames:
                        lowered_fields = {f.lower().strip(): f for f in reader.fieldnames}
                        for key in columns_map.keys():
                            columns_map[key] = lowered_fields.get(key)

                    for row in reader:
                        try:
                            if columns_map["start-out"] and row.get(columns_map["start-out"]):
                                start_points.append(float(row[columns_map["start-out"]]))
                            if columns_map["iri r e"] and row.get(columns_map["iri r e"]):
                                iri_right_values.append(float(row[columns_map["iri r e"]]))
                            # Uncomment to enable Left IRI plotting:
                            # if columns_map["iri lwp"] and row.get(columns_map["iri lwp"]):
                            #     iri_left_values.append(float(row[columns_map["iri lwp"]]))
                            # Uncomment to enable Rutting plotting:
                            # if columns_map["rut data"] and row.get(columns_map["rut data"]):
                            #     rut_values.append(float(row[columns_map["rut data"]]))

                        except (ValueError, KeyError) as e:
                            print(f"Skipping row due to conversion error in {filename}: {row} - {e}")
                            continue

                if start_points and iri_right_values:
                    ax1.plot(start_points, iri_right_values, label=filename)
                # Uncomment to plot Left IRI:
                # if start_points and iri_left_values:
                #     ax2.plot(start_points, iri_left_values, label=filename)
                # Uncomment to plot Rutting on a third subplot (requires creation of ax3):
                # if start_points and rut_values:
                #     ax3.plot(start_points, rut_values, label=filename)

            except Exception as e:
                print(f"Error processing file {filename}: {e}")

        ax1.legend()
        ax2.legend()
        plt.tight_layout()
        plt.show()
        plt.close("all")


if __name__ == "__main__":
    # Replace 'path-to-file' with the actual path containing CSV files.
    data_folder = Path("path-to-file")
    plotter = RoadDataPlotter(data_directory=data_folder)
    plotter.plot_iri_and_rut_data()
