#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-26072025

"""
An animated image plot demonstrating dynamic data visualization
using Matplotlib's `FuncAnimation`.

This script displays a continuously updated 2D function `f(x, y) = sin(x) + cos(y)`
as an animated image. The coordinates `x` and `y` are incrementally shifted
in each frame, creating a moving wave pattern.
"""

# pip install numpy matplotlib

# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# --- Constants ---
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


def compute_wave(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Compute f(x, y) = sin(x) + cos(y) across a mesh grid.

    Args:
        x: 1D array of x-coordinates.
        y: 2D column vector of y-coordinates.

    Returns:
        A 2D array of computed values.
    """
    return np.sin(x) + np.cos(y)


def update_frame(
    frame: int,
    coords: list[np.ndarray],
    image: plt.AxesImage
) -> tuple[plt.AxesImage]:
    """
    Update the imshow image with shifted x and y values.

    Args:
        frame: The current animation frame number.
        coords: A mutable list containing x and y coordinate arrays.
        image: The Matplotlib image object to update.

    Returns:
        A tuple containing the updated image artist.
    """
    x, y = coords
    x += X_INCREMENT_PER_FRAME
    y += Y_INCREMENT_PER_FRAME

    image.set_array(compute_wave(x, y))
    return (image,)


def main() -> None:
    """
    Main function to set up the figure and start the animation.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_title("Animated sin(x) + cos(y)")
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")

    x = np.linspace(INITIAL_X_RANGE_START, INITIAL_X_RANGE_END, X_RESOLUTION)
    y = np.linspace(INITIAL_Y_RANGE_START, INITIAL_Y_RANGE_END, Y_RESOLUTION).reshape(-1, 1)

    image = ax.imshow(
        compute_wave(x, y),
        cmap='jet',
        origin='lower',
        extent=[
            INITIAL_X_RANGE_START, INITIAL_X_RANGE_END,
            INITIAL_Y_RANGE_START, INITIAL_Y_RANGE_END
        ]
    )

    fig.colorbar(image, ax=ax, label="f(x, y) = sin(x) + cos(y)")

    coords: list[np.ndarray] = [x, y]

    ani = animation.FuncAnimation(
        fig,
        update_frame,
        fargs=(coords, image),
        interval=ANIMATION_INTERVAL_MS,
        blit=True
    )

    plt.show()


if __name__ == "__main__":
    main()
