#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

"""
Histogram Demo with Probability Density and Styling Options
===========================================================

Demonstrates matplotlib's hist function with:
- Custom bin count
- Probability density normalization
- Custom bar color and transparency
- Overlay of a normal distribution fit line
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm  # Using scipy.stats.norm for PDF

def plot_histogram() -> None:
    """Generate and display a histogram with normal distribution overlay."""
    mu = 100       # Mean of distribution
    sigma = 15     # Standard deviation
    sample_size = 10000
    num_bins = 50

    # Generate normal distributed data
    data = np.random.normal(mu, sigma, sample_size)

    # Plot histogram normalized to form a probability density
    counts, bins, patches = plt.hist(
        data,
        bins=num_bins,
        density=True,           # Modern replacement for normed (deprecated)
        facecolor='green',
        alpha=0.5,
        edgecolor='black'
    )

    # Plot the PDF of the normal distribution
    pdf = norm.pdf(bins, mu, sigma)
    plt.plot(bins, pdf, 'r--', linewidth=2)

    plt.xlabel("Smarts")
    plt.ylabel("Probability Density")
    plt.title(r"Histogram of IQ: $\mu=100$, $\sigma=15$")
    plt.grid(True)
    plt.subplots_adjust(left=0.15)

    plt.show()

    # Save figures with placeholder paths
    output_dir = Path("path-to-save")
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_dir / "foo.png")
    plt.savefig(output_dir / "foo.pdf")

if __name__ == "__main__":
    from pathlib import Path
    plot_histogram()
