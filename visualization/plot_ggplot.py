#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Matplotlib 'ggplot' Style Demonstration
========================================

This script showcases various plot types rendered with Matplotlib's 'ggplot' style.
Inspired by the popular R package `ggplot2`, this style provides a distinctive
aesthetic, characterized by a grey background, white grid lines, and a specific
color palette, making plots visually appealing and consistent with data visualization
best practices often seen in statistical graphics.

The demonstration includes:
1. A scatter plot to show individual data points.
2. Sine wave line plots to illustrate continuous data trends.
3. A bar chart for categorical comparisons.
4. A set of colorful circles, demonstrating custom graphical elements.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from numpy.typing import NDArray


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
STYLE_NAME: str = "ggplot"
FIG_SIZE: tuple[float, float] = (10, 8)  # Figure size (width, height) in inches
SINE_WAVE_PERIOD: float = 2 * np.pi  # Period for sine waves
SINE_WAVE_POINTS: int = 100         # Number of points for sine wave smoothness
NUM_BAR_GROUPS: int = 5             # Number of groups in the bar chart
BAR_WIDTH: float = 0.25             # Width of individual bars
CIRCLE_RADIUS: float = 0.3          # Radius of the circles in the patch plot


def _plot_scatter(ax: Axes) -> None:
    """
    Creates a scatter plot on the given Axes object using random normal data.
    """
    x: NDArray[np.float64] = np.random.normal(size=200)
    y: NDArray[np.float64] = np.random.normal(size=200)
    ax.plot(x, y, "o")  # 'o' specifies circular markers
    ax.set_title("Scatter Plot")


def _plot_sine_waves(ax: Axes, color_cycle: list[str]) -> None:
    """
    Creates a series of sine wave plots with different phase shifts,
    using colors from the provided color cycle.
    """
    x_vals: NDArray[np.float64] = np.linspace(0, SINE_WAVE_PERIOD, SINE_WAVE_POINTS)
    # Generate phase shifts based on the number of colors available
    shifts: NDArray[np.float64] = np.linspace(0, SINE_WAVE_PERIOD, len(color_cycle), endpoint=False)
    
    for shift, color in zip(shifts, color_cycle):
        ax.plot(x_vals, np.sin(x_vals + shift), color=color)
        
    ax.set_title("Sine Waves")
    ax.margins(0)  # Remove extra space around the plot


def _plot_bar_chart(ax: Axes, color_cycle: list[str]) -> None:
    """
    Creates a grouped bar chart on the given Axes object with random data.
    """
    x_indices: NDArray[np.int_] = np.arange(NUM_BAR_GROUPS)
    y1: NDArray[np.int_] = np.random.randint(1, 25, size=NUM_BAR_GROUPS)
    y2: NDArray[np.int_] = np.random.randint(1, 25, size=NUM_BAR_GROUPS)
    
    # Plot first group of bars
    ax.bar(x_indices, y1, BAR_WIDTH, label="Group 1", color=color_cycle[0])
    # Plot second group of bars, offset by `BAR_WIDTH`
    ax.bar(x_indices + BAR_WIDTH, y2, BAR_WIDTH, label="Group 2", color=color_cycle[2])
    
    # Set x-tick positions to be between the grouped bars
    ax.set_xticks(x_indices + BAR_WIDTH / 2)
    ax.set_xticklabels(["A", "B", "C", "D", "E"]) # Label categorical groups
    
    ax.set_title("Bar Chart")
    ax.legend()


def _plot_colorful_circles(ax: Axes, color_cycle: list[str]) -> None:
    """
    Adds randomly positioned circles with colors from the color cycle to the Axes.
    """
    for color in color_cycle:
        center: NDArray[np.float64] = np.random.normal(size=2) # Random center (x, y)
        # Add a circular patch to the axes
        ax.add_patch(plt.Circle(center, radius=CIRCLE_RADIUS, color=color))
        
    ax.set_title("Colorful Circles")
    # Ensure circles appear as circles regardless of axis scaling
    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off") # Turn off axes for this decorative plot


def plot_ggplot_style_demo() -> None:
    """
    Demonstrates Matplotlib's 'ggplot' style by plotting four different
    types of subplots within a single figure.

    The subplots include a scatter plot, sine wave line plots, a bar chart,
    and a collection of colorful circles, all styled consistently with 'ggplot'.
    """
    print(f"Applying Matplotlib style: '{STYLE_NAME}'")
    plt.style.use(STYLE_NAME)

    # Create a figure and a 2x2 grid of subplots.
    # `figsize` sets the overall dimensions of the figure.
    fig: Figure
    axes: NDArray[Axes] # `axes` will be a 2D NumPy array of Axes objects
    fig, axes = plt.subplots(ncols=2, nrows=2, figsize=FIG_SIZE)
    
    # Flatten the 2D axes array for easier unpacking and access.
    ax1, ax2, ax3, ax4 = axes.ravel()
    
    # Get the color cycle from the current style's properties.
    # This ensures consistency with the 'ggplot' palette.
    color_cycle: list[str] = plt.rcParams["axes.prop_cycle"].by_key()["color"]

    # --- Plotting each subplot type ---
    _plot_scatter(ax1)
    _plot_sine_waves(ax2, color_cycle)
    _plot_bar_chart(ax3, color_cycle)
    _plot_colorful_circles(ax4, color_cycle)

    # Set the overall title for the figure.
    fig.suptitle("Matplotlib 'ggplot' Style Demo", fontsize=16)
    
    # Adjust the layout of the figure to prevent titles/labels from overlapping.
    # `rect` defines the bounding box for the tight layout [left, bottom, right, top],
    # leaving space for the suptitle.
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Display the plot.
    plt.show()
    print("Plot generated successfully with 'ggplot' style.")


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (`list[str]`, `NDArray`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    plot_ggplot_style_demo()