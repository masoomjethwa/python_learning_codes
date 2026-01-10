#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-26072025

"""
Animated 2D image of the function f(x, y) = sin(x) + cos(y), where
x and y are dynamically shifted to simulate a moving wave effect.

Uses Matplotlib's `FuncAnimation` for efficient rendering.
"""

# pip install numpy matplotlib

# --- Standard Library Imports ---
from __future__ import annotations

# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- Configuration Constants ---
from typing import Final

INITIAL_X_RANGE_START: Final[float] = 0.0
INITIAL_X_RANGE_END: Final[float] = 2 * np.pi
X_RESOLUTION: Final[int] = 120

INITIAL_Y_RANGE_START: Final[float] = 0.0
INITIAL_Y_RANGE_END: Final[float] = 2 * np.pi
Y_RESOLUTION: Final[int] = 100

X_INCREMENT_PER_FRAME: Final[float] = np.pi / 15.0
Y_INCREMENT_PER_FRAME: Final[float] = np.pi / 20.0
ANIMATION_INTERVAL_MS: Final[int] = 50


def compute_function(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Computes sin(x) + cos(y) for 2D image plotting.

    Args:
        x: 1D array of x values.
        y: 2D column vector of y values (for broadcasting).

    Returns:
        2D array of function values.
    """
    return np.sin(x) + np.cos(y)


def update_frame(
    frame: int,
    coords: list[np.ndarray],
    image: plt.AxesImage
) -> tuple[plt.AxesImage]:
    """
    Updates the imshow image for the animation frame.

    Args:
        frame: Current animation frame index.
        coords: List containing current [x, y] coordinate arrays.
        image: The image artist to update.

    Returns:
        Tuple containing the updated image artist.
    """
    x, y = coords

    # Shift x and y in place to simulate motion
    x += X_INCREMENT_PER_FRAME
    y += Y_INCREMENT_PER_FRAME

    # Recompute and update image data
    image.set_array(compute_function(x, y))
    return (image,)


def main() -> None:
    """
    Initializes plot, computes data, and starts the animation.
    """
    # Create figure and axes
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_title("Animated sin(x) + cos(y)")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    # Initialize coordinates
    x = np.linspace(INITIAL_X_RANGE_START, INITIAL_X_RANGE_END, X_RESOLUTION)
    y = np.linspace(INITIAL_Y_RANGE_START, INITIAL_Y_RANGE_END, Y_RESOLUTION).reshape(-1, 1)

    # Initial image
    image = ax.imshow(
        compute_function(x, y),
        cmap="jet",
        origin="lower",
        extent=[
            INITIAL_X_RANGE_START, INITIAL_X_RANGE_END,
            INITIAL_Y_RANGE_START, INITIAL_Y_RANGE_END
        ]
    )
    fig.colorbar(image, ax=ax, label="sin(x) + cos(y)")

    # Create mutable coordinate list
    coords: list[np.ndarray] = [x, y]

    # Create animation
    ani = animation.FuncAnimation(
        fig,
        update_frame,
        fargs=(coords, image),
        interval=ANIMATION_INTERVAL_MS,
        blit=True
    )

    # Display animation
    plt.show()


if __name__ == "__main__":
    main()
