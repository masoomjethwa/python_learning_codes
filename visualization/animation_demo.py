#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-25072025
# pip install matplotlib numpy

from typing import NoReturn
import numpy as np
import matplotlib.pyplot as plt


def run_simple_animation(steps: int = 5, pause_seconds: float = 0.5) -> NoReturn:
    """
    Run a simple animation by updating an image plot in a loop.

    Args:
        steps (int): Number of animation steps.
        pause_seconds (float): Pause time between frames in seconds.
    """
    x = np.arange(6)
    y = np.arange(5)
    z = y[:, np.newaxis] * x  # Outer product to create initial 2D array

    fig, ax = plt.subplots()
    img = ax.imshow(z, cmap="viridis")
    fig.colorbar(img, ax=ax)
    ax.set_title("Boring Slide Show")
    img.set_clim(z.min(), z.max())

    for step in range(steps):
        if step > 0:
            z += 2
            img.set_data(z)
            img.set_clim(z.min(), z.max())

        print(f"Step {step + 1}/{steps}")
        plt.pause(pause_seconds)

    plt.close(fig)


def main() -> None:
    run_simple_animation()


if __name__ == "__main__":
    main()
