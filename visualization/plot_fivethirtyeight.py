#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
FiveThirtyEight Style Plot Demonstration
========================================

This script demonstrates the "fivethirtyeight" styling for Matplotlib plots,
aiming to replicate the distinctive aesthetic of FiveThirtyEight.com's data
visualizations. This style is characterized by a unique color palette,
font choices, and grid appearance, making plots suitable for data journalism.

The example plot showcases three lines with randomly generated noise,
mimicking real-world data trends that might be presented in such a style.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys

# --- Third-Party Imports ---
import numpy as np
from matplotlib import pyplot as plt
from numpy.typing import NDArray


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
# Name of the Matplotlib style to apply
FIVETHIRTYEIGHT_STYLE: str = 'fivethirtyeight'
# Number of data points for the x-axis, ensuring consistent plot resolution
NUM_POINTS: int = 50
# Dimensions of the figure in inches (width, height)
FIG_SIZE: tuple[float, float] = (10, 6)


def plot_fivethirtyeight_style() -> None:
    """
    Generates and displays a plot using the 'fivethirtyeight' Matplotlib style.

    The plot visualizes three synthetic data series, each with a sinusoidal
    component, a linear trend, and added random noise. This setup is designed
    to create a dynamic visual typical of data analysis plots, showcasing
    the aesthetic enhancements provided by the 'fivethirtyeight' style.
    """
    # Generate x-axis data: a linearly spaced array from 0 to 10.
    x: NDArray[np.float64] = np.linspace(0, 10, NUM_POINTS)

    # Use `plt.style.context` to apply the 'fivethirtyeight' style temporarily.
    # This ensures that the style is applied only within this block and does
    # not affect subsequent plots if other styles are loaded globally.
    with plt.style.context(FIVETHIRTYEIGHT_STYLE):
        # Create a new figure with a specified size for better presentation.
        # This is optional but good for consistent output.
        plt.figure(figsize=FIG_SIZE)

        # Plot three distinct lines. Each line combines a sine wave component,
        # a linear trend (with different slopes), and random noise for realism.
        plt.plot(x, np.sin(x) + x + np.random.randn(len(x)), label='Line 1')
        plt.plot(x, np.sin(x) + 0.5 * x + np.random.randn(len(x)), label='Line 2')
        plt.plot(x, np.sin(x) + 2 * x + np.random.randn(len(x)), label='Line 3')

        # Set the title of the plot. The 'fivethirtyeight' style often uses
        # a distinct font and placement for titles.
        plt.title('Example Plot with FiveThirtyEight Style')
        
        # Add labels to the x and y axes for clarity.
        plt.xlabel('X-axis Label')
        plt.ylabel('Y-axis Label')
        
        # Add a legend to identify each plotted line.
        plt.legend()
        
        # Enable the grid. The 'fivethirtyeight' style typically features
        # prominent grid lines.
        plt.grid(True)
        
        # Adjust subplot params for a tight layout. This helps prevent labels
        # and titles from overlapping plot elements or the figure edges.
        plt.tight_layout()

    # Display the generated plot.
    plt.show()


def main() -> None:
    """
    Main function to execute the FiveThirtyEight style plot demonstration.
    """
    print("Generating plot with 'fivethirtyeight' style...")
    plot_fivethirtyeight_style()
    print("Plot generated successfully.")


if __name__ == '__main__':
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (e.g., `NDArray`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()