#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-2025-07-26

"""
================================
Damped Sine Wave Visualization
================================

This script generates and visualizes a damped sine wave using NumPy
for numerical calculations and Matplotlib for plotting.
"""

# --- Standard Library Imports ---
import sys
from typing import Literal

# --- Third-Party Imports ---
# pip install numpy matplotlib
import matplotlib.pyplot as plt
import numpy as np


def generate_damped_sine_wave(
    start: float, end: float, num_points: int, damping_factor: float
) -> tuple[np.ndarray, np.ndarray]:
    """
    Generate x and y coordinates for a damped sine wave.

    The function calculates `num_points` equally spaced values for `x`
    within the specified range and then computes the corresponding `y` values
    using the formula: `y = sin(x) * exp(-x / damping_factor)`.

    Args:
        start (float): The starting value for the x-axis range.
        end (float): The ending value for the x-axis range.
        num_points (int): The number of data points to generate.
        damping_factor (float): A factor controlling the rate of damping.
                                Larger values mean slower damping.

    Returns:
        tuple[np.ndarray, np.ndarray]: A tuple containing two NumPy arrays:
                                       (x_coordinates, y_coordinates).
    """
    x_coordinates = np.linspace(start, end, num_points)
    y_coordinates = np.sin(x_coordinates) * np.exp(-x_coordinates / damping_factor)
    return x_coordinates, y_coordinates


def plot_damped_sine_wave(x_data: np.ndarray, y_data: np.ndarray) -> None:
    """
    Plot the generated damped sine wave.

    Args:
        x_data (np.ndarray): The x-coordinates of the wave.
        y_data (np.ndarray): The y-coordinates of the wave.
    """
    # Create a new figure with a specified size for better visualization.
    plt.figure(figsize=(10, 6))
    # Plot the damped sine wave using a blue line.
    plt.plot(x_data, y_data, label="Damped Sine Wave", color="blue", linewidth=1.5)

    # Set the title and axis labels for clarity.
    plt.title("Damped Sine Wave", fontsize=16)
    plt.xlabel("X-axis", fontsize=12)
    plt.ylabel("Y-axis", fontsize=12)

    # Add a grid for easier reading of values and a horizontal line at y=0.
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.axhline(0, color="black", linewidth=0.5)

    # Display the legend and adjust the plot layout.
    plt.legend()
    plt.tight_layout()  # Adjust layout to prevent labels from overlapping.
    plt.show()


def main() -> None:
    """
    Main function to generate and plot the damped sine wave.

    This function defines the parameters for the wave, generates the data,
    and then calls the plotting function to visualize it.
    """
    # Define parameters for the damped sine wave characteristics.
    x_start: float = 0.0
    x_end: float = 10.0 * np.pi  # End the wave after 10 full cycles (2pi per cycle).
    number_of_points: int = 500  # Number of data points to ensure a smooth curve.
    damping_factor: float = 10.0  # Controls how quickly the amplitude decays.

    # Generate the x and y values for the damped sine wave.
    x_values, y_values = generate_damped_sine_wave(
        x_start, x_end, number_of_points, damping_factor
    )

    # Plot the generated data.
    plot_damped_sine_wave(x_values, y_values)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `list[str]`)
    # and other modern syntax features used in this code.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()