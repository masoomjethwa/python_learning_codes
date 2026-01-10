#!/usr/bin/env python3
# @author: masoom
# @coding assistant: [TGC-25072025]

"""
Simple Sine Wave Plot Using NumPy and Matplotlib
"""

import numpy as np
import matplotlib.pyplot as plt

def plot_sine_wave() -> None:
    """Generate and plot a sine wave from 0 to 5 with step 0.1."""
    x = np.arange(0, 5, 0.1)
    y = np.sin(x)
    plt.plot(x, y)
    plt.title("Sine Wave")
    plt.xlabel("x")
    plt.ylabel("sin(x)")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    plot_sine_wave()
