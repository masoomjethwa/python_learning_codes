#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

"""
Animates a circle moving along a circular path using matplotlib.

Features:
- Configurable figure size, DPI, and axis limits.
- Adjustable circle radius, color, and path parameters.
- Smooth animation with specified frame count and interval.
"""

from typing import TYPE_CHECKING
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

if TYPE_CHECKING:
    from matplotlib.artist import Artist


class CircleAnimator:
    """
    Animates a circle moving in a circular path.
    """

    def __init__(
        self,
        *,
        figure_dpi: int = 100,
        figure_size_inches: tuple[float, float] = (7.0, 6.5),
        x_lim: tuple[float, float] = (0.0, 10.0),
        y_lim: tuple[float, float] = (0.0, 10.0),
        circle_radius: float = 0.75,
        circle_color: str = 'y',
        animation_frames: int = 360,
        animation_interval_ms: int = 20,
        circle_path_radius: float = 3.0,
        circle_path_center_x: float = 5.0,
        circle_path_center_y: float = 5.0,
    ) -> None:
        """
        Initialize the CircleAnimator with figure and animation parameters.

        Args:
            figure_dpi: Dots per inch for the figure.
            figure_size_inches: Size of the figure in inches (width, height).
            x_lim: X-axis limits as (min, max).
            y_lim: Y-axis limits as (min, max).
            circle_radius: Radius of the animated circle.
            circle_color: Color of the animated circle.
            animation_frames: Total number of frames in the animation.
            animation_interval_ms: Delay between frames in milliseconds.
            circle_path_radius: Radius of the circular path the circle follows.
            circle_path_center_x: X-coordinate of the circular path center.
            circle_path_center_y: Y-coordinate of the circular path center.
        """
        self.fig: plt.Figure = plt.figure(dpi=figure_dpi, figsize=figure_size_inches)
        self.ax: plt.Axes = plt.axes(xlim=x_lim, ylim=y_lim)

        self.patch: plt.Circle = plt.Circle(
            (circle_path_center_x + circle_path_radius, circle_path_center_y),
            circle_radius,
            fc=circle_color,
            ec='black',
            lw=1.5,
        )

        self.animation_frames: int = animation_frames
        self.animation_interval_ms: int = animation_interval_ms
        self.circle_path_radius: float = circle_path_radius
        self.circle_path_center_x: float = circle_path_center_x
        self.circle_path_center_y: float = circle_path_center_y

    def _init_animation(self) -> tuple['Artist', ...]:
        """
        Initialize animation by adding the circle patch to the axes.

        Returns:
            Tuple containing the initialized patch.
        """
        self.ax.add_patch(self.patch)
        return (self.patch,)

    def _animate_frame(self, frame_number: int) -> tuple['Artist', ...]:
        """
        Update circle position for the current frame.

        Args:
            frame_number: Current frame number (0 to animation_frames-1).

        Returns:
            Tuple containing the updated patch.
        """
        angle_rad = np.radians(frame_number)
        x_position = self.circle_path_center_x + self.circle_path_radius * np.sin(angle_rad)
        y_position = self.circle_path_center_y + self.circle_path_radius * np.cos(angle_rad)

        self.patch.center = (x_position, y_position)
        return (self.patch,)

    def run_animation(self) -> None:
        """
        Run and display the animation.
        """
        animation.FuncAnimation(
            self.fig,
            self._animate_frame,
            init_func=self._init_animation,
            frames=self.animation_frames,
            interval=self.animation_interval_ms,
            blit=True,
        )
        plt.show()


if __name__ == "__main__":
    animator = CircleAnimator()
    animator.run_animation()
