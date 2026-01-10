#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install matplotlib numpy

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from numpy.typing import NDArray

# Constants
NUM_LINES = 64
NUM_POINTS = 75
X_RANGE = (-1.0, 1.0)
FIGURE_SIZE = (8, 8)
BACKGROUND_COLOR = "black"
LINE_COLOR = "white"
UPDATE_INTERVAL_MS = 10


def generate_pulse(x: NDArray[np.float64]) -> NDArray[np.float64]:
    """Generate a Gaussian pulse over the given x-axis."""
    return 1.5 * np.exp(-4 * x**2)


def create_initial_plot(
    data: NDArray[np.float64], x: NDArray[np.float64]
) -> tuple[plt.Figure, list[plt.Line2D]]:
    """
    Create the initial figure and animated line plot.

    Args:
        data: 2D array of shape (NUM_LINES, NUM_POINTS)
        x: 1D array of x values

    Returns:
        Tuple containing the figure and list of line artists.
    """
    fig = plt.figure(figsize=FIGURE_SIZE, facecolor=BACKGROUND_COLOR)
    ax = plt.subplot(111, frameon=False)
    ax.set_ylim(-1, NUM_LINES + 5)
    ax.set_xticks([])
    ax.set_yticks([])

    pulse = generate_pulse(x)
    lines: list[plt.Line2D] = []

    for i in range(NUM_LINES):
        xscale = 1 - i / 200.0
        linewidth = 1.5 - i / 100.0
        line, = ax.plot(
            xscale * x,
            i + pulse * data[i],
            color=LINE_COLOR,
            lw=linewidth,
        )
        lines.append(line)

    ax.text(
        0.5,
        1.0,
        "MATPLOTLIB ",
        transform=ax.transAxes,
        ha="right",
        va="bottom",
        color="w",
        family="sans-serif",
        fontweight="light",
        fontsize=16,
    )
    ax.text(
        0.5,
        1.0,
        "UNCHAINED",
        transform=ax.transAxes,
        ha="left",
        va="bottom",
        color="w",
        family="sans-serif",
        fontweight="bold",
        fontsize=16,
    )

    return fig, lines


def animate_lines(
    data: NDArray[np.float64], lines: list[plt.Line2D], x: NDArray[np.float64]
) -> animation.FuncAnimation.__call__:
    """
    Create a frame update function for FuncAnimation.

    Args:
        data: The animation data buffer (2D array).
        lines: List of Line2D artists to update.
        x: 1D array of x-values used to compute y-values.

    Returns:
        Callable function to update each animation frame.
    """
    pulse = generate_pulse(x)

    def update(_: int) -> list[plt.Line2D]:
        # Shift data to the right by one point
        data[:, 1:] = data[:, :-1]
        # Insert new random data on the left
        data[:, 0] = np.random.uniform(0, 1, len(data))
        # Update each line's y-data based on shifted data
        for i, line in enumerate(lines):
            line.set_ydata(i + pulse * data[i])
        return lines

    return update


def main() -> None:
    """Main function to set up data, create plot and run animation."""
    data = np.random.uniform(0, 1, (NUM_LINES, NUM_POINTS))
    x = np.linspace(*X_RANGE, NUM_POINTS)
    fig, lines = create_initial_plot(data, x)

    updater = animate_lines(data, lines, x)
    animation.FuncAnimation(fig, updater, interval=UPDATE_INTERVAL_MS)
    plt.show()


if __name__ == "__main__":
    main()
