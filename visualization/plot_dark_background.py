#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Dark-Themed Sine Wave Plotter
========================================

This script demonstrates how to plot multiple sine curves with different
phase shifts using Matplotlib's 'dark_background' style. It showcases
how to leverage Matplotlib's default color cycle for visually distinct
lines and how to manage plot elements like labels, titles, legends,
and grids for clear presentation.

The 'dark_background' style is particularly useful for presentations
or environments where a dark theme is preferred, making plots pop.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np
from numpy.typing import NDArray # Specific type hint for NumPy arrays


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


def plot_dark_sine_curves(length: float = 6.0, num_points: int = 50) -> None:
    """
    Generates and plots a series of sine curves with incremental phase shifts
    against a dark background.

    This function sets the Matplotlib style to 'dark_background', generates
    data for sine waves, applies phase shifts based on the default color cycle
    length, and then plots each wave. It includes common plot enhancements
    such as labels, title, legend, and a grid.

    Parameters:
        length (float): The length of the x-axis range (from 0 to `length`).
                        Defaults to 6.0.
        num_points (int): The number of data points to generate along the x-axis.
                          A higher number results in smoother curves. Defaults to 50.
    """
    # Apply the 'dark_background' style. This affects the colors of text, axes,
    # and the background, making them suitable for a dark theme.
    plt.style.use("dark_background")

    # Generate x-axis data: a linearly spaced array from 0 to `length`.
    x: NDArray[np.float64] = np.linspace(0, length, num=num_points)

    # Retrieve the default color cycle from Matplotlib's rcParams.
    # This ensures that each plotted line gets a distinct color automatically.
    color_cycle: list[str] = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    # Calculate phase shifts. We create as many shifts as there are colors
    # in the cycle, distributing them evenly over the `length` of the x-axis.
    phase_shifts: NDArray[np.float64] = np.linspace(0, length, len(color_cycle), endpoint=False)

    # Create a new figure and axes for the plot.
    # It's good practice to explicitly create figure and axes, though plt.plot will do it implicitly.
    fig, ax = plt.subplots()

    # Iterate through each phase shift and plot a sine wave.
    for shift in phase_shifts:
        # Compute y-axis data for the sine wave with the current phase shift.
        y: NDArray[np.float64] = np.sin(x + shift)
        
        # Plot the sine wave. 'o-' creates markers at each point and connects them with a line.
        # The `label` is used for the legend.
        ax.plot(x, y, "o-", label=f"shift = {shift:.2f}")

    # Set labels for the x and y axes for clarity.
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    
    # Set the title of the plot.
    ax.set_title("Sine Waves with Phase Shifts on Dark Background")
    
    # Add a legend to identify each sine wave by its phase shift.
    # 'loc="upper right"' places the legend in the upper right corner.
    ax.legend(loc="upper right")
    
    # Enable the grid for easier reading of values.
    ax.grid(True)
    
    # Adjust plot parameters for a tight layout, preventing labels from overlapping.
    plt.tight_layout()
    
    # Display the plot.
    plt.show()


def main() -> None:
    """
    Main function to execute the sine wave plotting demonstration.
    """
    print("Generating dark-themed sine curve plots...")
    plot_dark_sine_curves(length=6.0, num_points=100) # Using slightly more points for smoother curves
    print("Plots generated successfully.")


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (`list[str]`, `NDArray`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()