#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from typing import Tuple, List


def moving_wavepacket(
    params: Tuple[np.ndarray, float, float],
    coords: List[np.ndarray],
    time: float,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute the magnitude of a moving wavepacket at given coordinates and time.

    Args:
        params (Tuple[np.ndarray, float, float]): Tuple containing wave vector k_0 (2D),
            spatial scale dx, and speed c.
        coords (List[np.ndarray]): List of 1D arrays [x, y] defining coordinate grids.
        time (float): Time variable.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray]: Meshgrids (X, Y) and absolute value of wavepacket Z.
    """
    k_0, dx, c = params
    x, y = coords

    # Create meshgrid for spatial coordinates (using 'ij' indexing for matrix indexing convention)
    X, Y = np.meshgrid(x, y, indexing="ij")

    # Calculate phase term: k0·r - c*t
    phase = k_0[0] * X + k_0[1] * Y - c * time

    # Radial distance from origin for Gaussian envelope
    R = np.sqrt(X**2 + Y**2)

    # Gaussian envelope centered at c * t
    envelope = np.exp(-((R - c * time) / (2 * dx)) ** 2)

    # Complex wavepacket function
    wavepacket = np.exp(1j * phase) * envelope * (2 / (np.pi * dx**2)) ** 0.25

    # Return meshgrids and magnitude (absolute value) of wavepacket
    Z = np.abs(wavepacket)
    return X, Y, Z


def main() -> None:
    """
    Main routine to animate the moving wavepacket.
    """
    # Spatial resolution and animation parameters
    n_points = 500
    n_frames = 20

    # Define spatial grids
    x = np.linspace(-10, 10, n_points)
    y = np.linspace(-10, 10, n_points)

    # Time values for animation frames
    t_values = np.linspace(0, 30, n_frames)

    # Wavepacket parameters: wavevector k_0, spatial scale dx, and speed c
    k_0 = np.array([1.0, 1.0])
    dx = 1.0
    c = 1.0
    params = (k_0, dx, c)

    # Initialize plot
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_title("Moving Wavepacket")
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    # Initial wavepacket frame
    X, Y, Z = moving_wavepacket(params, [x, y], t_values[0])
    img = ax.imshow(
        Z,
        extent=(x[0], x[-1], y[0], y[-1]),
        origin="lower",
        cmap="viridis",
        animated=True,
    )

    def update(frame: int) -> list[plt.Image]:
        """
        Update the image data for animation frame.

        Args:
            frame (int): Frame index.

        Returns:
            list[plt.Image]: List of artists to redraw.
        """
        _, _, Z = moving_wavepacket(params, [x, y], t_values[frame])
        img.set_array(Z)
        return [img]

    # Create animation
    ani = animation.FuncAnimation(
        fig,
        update,
        frames=n_frames,
        interval=100,
        blit=True,
        repeat_delay=1000,
    )

    plt.show()


if __name__ == "__main__":
    main()
