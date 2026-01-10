#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install matplotlib numpy

"""
Simple Pyplot Animation Example

Demonstrates a basic animation using plt.imshow with incremental updates.
This approach is suitable only for simple, low-performance animations.
For advanced use, consider matplotlib.animation module.
"""

import matplotlib.pyplot as plt
import numpy as np


def simple_animation() -> None:
    """Run a simple animation by updating image data in a loop."""
    x = np.arange(6)
    y = np.arange(5)
    z = x * y[:, np.newaxis]  # Initial 2D array

    plt.ion()  # Enable interactive mode for animation
    fig = plt.figure()
    p = plt.imshow(z, animated=True)
    plt.clim()  # Clamp color limits to data range
    plt.title("Boring slide show")

    for i in range(50):
        if i != 0:
            z = z + 2  # Increment data values
            p.set_data(z)

        print(f"Step {i}")
        plt.pause(0.1)

    plt.ioff()  # Disable interactive mode
    plt.show()


if __name__ == "__main__":
    simple_animation()
