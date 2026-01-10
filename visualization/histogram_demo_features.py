#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-26

"""
Creates a histogram of IQ scores with optional features:
- Normalized bin heights as a probability density function (PDF)
- Overlay of the best-fit normal distribution curve
- Customizable color and transparency

This version uses:
- Modern type hints and PEP 695 conventions
- Explicit third-party imports
- `density=True` instead of deprecated `normed`
"""

# --- Standard Library ---
from typing import Final

# --- Third-Party Libraries ---
# pip install numpy matplotlib scipy
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm


# --- Configuration Constants ---
MEAN: Final[float] = 100.0             # Mean IQ
STD_DEV: Final[float] = 15.0           # Standard deviation
NUM_SAMPLES: Final[int] = 10_000       # Number of data points
NUM_BINS: Final[int] = 50              # Number of histogram bins
FACE_COLOR: Final[str] = "green"       # Histogram bar color
ALPHA: Final[float] = 0.5              # Transparency of bars
PDF_LINE_STYLE: Final[str] = "r--"     # Style for overlay line
SUBPLOT_LEFT_ADJUST: Final[float] = 0.15


def generate_iq_data() -> np.ndarray:
    """Generates synthetic IQ scores following a normal distribution."""
    return MEAN + STD_DEV * np.random.randn(NUM_SAMPLES)


def plot_histogram(data: np.ndarray) -> None:
    """
    Plots a histogram with a best-fit normal PDF overlay.

    Args:
        data: 1D array of normally distributed values
    """
    # Plot histogram with density normalization
    counts, bin_edges, _ = plt.hist(
        data,
        bins=NUM_BINS,
        density=True,
        facecolor=FACE_COLOR,
        alpha=ALPHA
    )

    # Compute PDF using bin edges for alignment
    y_pdf = norm.pdf(bin_edges, loc=MEAN, scale=STD_DEV)
    plt.plot(bin_edges, y_pdf, PDF_LINE_STYLE, linewidth=2)

    # Plot styling
    plt.xlabel("Smarts")
    plt.ylabel("Probability Density")
    plt.title(rf"Histogram of IQ: $\mu={MEAN}$, $\sigma={STD_DEV}$")
    plt.subplots_adjust(left=SUBPLOT_LEFT_ADJUST)


def main() -> None:
    """Main execution: data generation, plotting, and display."""
    print("--- Generating Histogram of IQ Data ---")

    iq_scores = generate_iq_data()
    print(f"Generated {NUM_SAMPLES} IQ scores (mean={MEAN}, std_dev={STD_DEV})")

    plot_histogram(iq_scores)

    print("Displaying plot. Close the window to finish.")
    plt.show()
    print("Plot display closed. Script finished.")


if __name__ == "__main__":
    main()
