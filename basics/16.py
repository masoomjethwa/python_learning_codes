#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install matplotlib numpy

from __future__ import annotations
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def create_line_animation() -> animation.FuncAnimation:
    """
    Generate a simple line animation using random data.

    Returns:
        animation.FuncAnimation: Animation object for the line plot.
    """
    fig, ax = plt.subplots()
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xlabel("x")
    ax.set_title("Line Animation")

    data = np.random.rand(2, 25)
    line, = ax.plot([], [], "r-", lw=2)

    def update_frame(frame_idx: int, data: np.ndarray, line: plt.Line2D) -> tuple[plt.Line2D]:
        """
        Update function for each animation frame.

        Args:
            frame_idx (int): Current frame index.
            data (np.ndarray): Data array of shape (2, N).
            line (plt.Line2D): Line object to update.

        Returns:
            tuple[plt.Line2D]: Tuple containing the updated line.
        """
        line.set_data(data[:, :frame_idx])
        return (line,)

    return animation.FuncAnimation(
        fig,
        update_frame,
        frames=data.shape[1],
        fargs=(data, line),
        interval=50,
        blit=True,
    )


def create_colormap_animation() -> animation.ArtistAnimation:
    """
    Generate a 2D heatmap animation using pcolor.

    Returns:
        animation.ArtistAnimation: Animation object for the heatmap.
    """
    fig, ax = plt.subplots()

    x = np.arange(-9, 10)
    y = np.arange(-9, 10).reshape(-1, 1)
    base = np.hypot(x, y)
    ims: list[tuple[plt.collections.QuadMesh]] = []

    for shift in range(15):
        mesh = ax.pcolor(
            x,
            x,
            base + shift,
            shading="auto",
            norm=plt.Normalize(0, 30),
        )
        ims.append((mesh,))

    return animation.ArtistAnimation(
        fig,
        ims,
        interval=50,
        repeat_delay=3000,
        blit=True,
    )


def main() -> None:
    """
    Create and display line and heatmap animations.
    """
    output_dir = Path("path-to-file")  # Placeholder directory for saving animations
    output_dir.mkdir(exist_ok=True)

    # Create line animation
    line_anim = create_line_animation()
    # To save the line animation, uncomment below:
    # line_anim.save(output_dir / "line_animation.mp4", fps=20)

    # Create heatmap animation
    heatmap_anim = create_colormap_animation()
    # To save the heatmap animation, uncomment below:
    # heatmap_anim.save(output_dir / "colormap_animation.mp4", fps=20)

    # Display animations
    plt.show()


if __name__ == "__main__":
    main()
