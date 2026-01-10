#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-25072025
# pip install matplotlib numpy

from typing import NoReturn

import matplotlib.pyplot as plt
import numpy as np


def create_simple_animation() -> NoReturn:
    """
    Generate a simple "slide show" animation by updating a 2D NumPy array
    and visualizing it with matplotlib.pyplot.imshow and plt.pause.
    Suitable for basic, low-performance visualizations and demonstrations.
    """
    x_dim, y_dim = 6, 5

    # Create initial 2D data array using outer product of x and y coordinates
    x_coords = np.arange(x_dim)
    y_coords = np.arange(y_dim)
    current_data = y_coords[:, np.newaxis] * x_coords

    fig, ax = plt.subplots()
    ax.set_title("Boring Slide Show")

    image_plot = None
    num_steps = 5

    for step in range(num_steps):
        if step == 0:
            # Initial plot with colorbar
            image_plot = ax.imshow(current_data, cmap="viridis")
            fig.colorbar(image_plot, ax=ax)
            image_plot.set_clim(current_data.min(), current_data.max())
        else:
            # Update data by incrementing all values by 2
            current_data += 2
            image_plot.set_data(current_data)
            image_plot.set_clim(current_data.min(), current_data.max())

        fig.canvas.draw_idle()
        fig.canvas.flush_events()

        print(f"Step {step + 1}/{num_steps}")
        plt.pause(0.5)

    print("Animation finished.")
    plt.close(fig)


def main() -> NoReturn:
    """Run the simple animation example."""
    create_simple_animation()


if __name__ == "__main__":
    main()
