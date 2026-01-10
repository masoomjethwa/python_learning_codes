#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Beta Distribution Histograms (BMH Style)
========================================

This script generates and visualizes histograms for various Beta distributions
using Matplotlib's 'bmh' (Bayesian Methods for Hackers) plot style.
It demonstrates how different shape parameters (alpha and beta) influence
the distribution's shape on the interval [0, 1].

The 'bmh' style provides a distinct aesthetic, typically characterized by
a darker background, grid lines, and specific color cycles, suitable for
technical and scientific visualizations.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from collections.abc import Sequence # Use collections.abc.Sequence for a more general type hint

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from numpy.typing import NDArray # Specific type hint for NumPy arrays


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
STYLE: str = 'bmh'  # Matplotlib style to apply (e.g., 'default', 'ggplot', 'seaborn', 'bmh')
SAMPLE_SIZE: int = 10_000  # Number of random samples to draw from each Beta distribution
BINS: int = 25       # Number of bins for the histogram
ALPHA: float = 0.8   # Transparency level for histogram bars (0.0 = fully transparent, 1.0 = fully opaque)
FIG_SIZE: tuple[float, float] = (10, 6) # Figure size in inches (width, height)

# Shape parameters (alpha, beta) for the Beta distributions to plot.
# Each tuple (a, b) defines a distinct Beta distribution.
BETA_PARAMS: list[tuple[int, int]] = [
    (10, 10),  # Symmetric, peaked around 0.5
    (4, 12),   # Skewed right, peaked towards 0
    (50, 12),  # Skewed left, peaked towards 1
    (6, 55),   # Heavily skewed right, very peaked near 0
]


def plot_beta_distribution(ax: Axes, a: float, b: float) -> None:
    """
    Generates random samples from a Beta distribution and plots its histogram
    on the provided Matplotlib Axes object.

    The histogram is normalized to represent probability density.

    Parameters:
        ax (Axes): The Matplotlib Axes object where the histogram will be drawn.
        a (float): The 'alpha' shape parameter of the Beta distribution.
        b (float): The 'beta' shape parameter of the Beta distribution.
    """
    # Generate `SAMPLE_SIZE` random variates from the specified Beta distribution.
    # The Beta distribution is defined on the interval [0, 1].
    samples: NDArray[np.float64] = np.random.beta(a, b, size=SAMPLE_SIZE)

    # Plot the histogram.
    # `density=True` ensures the histogram is normalized to form a probability density.
    # `histtype="stepfilled"` creates filled steps for the histogram bars.
    # `alpha` controls the transparency, allowing multiple histograms to be visible.
    # `label` is used for the legend.
    ax.hist(
        samples,
        bins=BINS,
        density=True,
        histtype="stepfilled",
        alpha=ALPHA,
        label=f'α={a}, β={b}', # Using Greek letters for alpha and beta in label
    )


def main() -> None:
    """
    Sets up the Matplotlib plot, generates histograms for predefined Beta
    distributions, and displays the resulting figure.
    """
    print("Generating Beta distribution histograms...")

    # Apply the specified Matplotlib style. This affects all subsequent plots.
    plt.style.use(STYLE)

    # Create a figure and a single Axes object.
    # `figsize` sets the dimensions of the figure in inches.
    fig, ax = plt.subplots(figsize=FIG_SIZE)

    # Iterate through the predefined Beta parameters and plot a histogram for each.
    for a_param, b_param in BETA_PARAMS:
        plot_beta_distribution(ax, a=float(a_param), b=float(b_param)) # Cast to float for clarity

    # Set plot title and axis labels for better readability.
    ax.set_title('Histograms of Various Beta Distributions')
    ax.set_xlabel('Value')
    ax.set_ylabel('Probability Density')
    
    # Add a legend to identify each distribution based on its parameters.
    ax.legend(title='Parameters (α, β)')

    # Adjust plot parameters for a tight layout, preventing labels from overlapping.
    plt.tight_layout()
    
    # Display the plot.
    plt.show()

    print("Histograms generated and displayed successfully.")


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for built-in generic types (`list[tuple[int, int]]`)
    # and adherence to modern Python syntax.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    
    main()