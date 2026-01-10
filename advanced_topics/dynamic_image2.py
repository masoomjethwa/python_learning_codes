#!/usr/bin/env python3
"""
An animated image that shows a sine-cosine wave interaction, where
the wave pattern moves over time.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from typing import List

# --- Constants ---
X_INCREMENT: float = np.pi / 15.0
Y_INCREMENT: float = np.pi / 20.0
ANIMATION_FRAMES: int = 60
ANIMATION_INTERVAL_MS: int = 50
REPEAT_DELAY_MS: int = 1000


def f(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """
    Generate a sine-cosine wave pattern.

    Args:
        x (np.ndarray): Array of x values.
        y (np.ndarray): Array of y values.

    Returns:
        np.ndarray: A 2D array representing the sine-cosine wave at each (x, y).
    """
    return np.sin(x) + np.cos(y)


def create_animation() -> animation.ArtistAnimation:
    """
    Create and return the animated image.

    Returns:
        animation.ArtistAnimation: The animated object.
    """
    fig = plt.figure()

    # Generate the initial x and y values
    x = np.linspace(0, 2 * np.pi, 120)
    y = np.linspace(0, 2 * np.pi, 100).reshape(-1, 1)

    ims: List[List[plt.Artist]] = []
    for i in range(ANIMATION_FRAMES):
        # Update x and y for the next frame
        x += X_INCREMENT
        y += Y_INCREMENT

        # Create the imshow object for the current frame
        im = plt.imshow(f(x, y), animated=True)
        ims.append([im])

    # Create the animation object
    ani = animation.ArtistAnimation(
        fig,
        ims,
        interval=ANIMATION_INTERVAL_MS,
        blit=True,
        repeat_delay=REPEAT_DELAY_MS
    )

    return ani


if __name__ == "__main__":
    # Generate the animation
    ani = create_animation()

    # Display the animation
    plt.show()
