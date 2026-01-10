#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

# pip install numpy matplotlib

from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections.abc import Generator
from typing import TYPE_CHECKING

# Mypy type hint for matplotlib Artist
if TYPE_CHECKING:
    from matplotlib.artist import Artist


class LivePlotAnimator:
    """
    Animates a live plot of a decaying sine wave.
    """

    def __init__(
        self,
        *,
        initial_x_lim: tuple[float, float] = (0.0, 10.0),
        y_lim: tuple[float, float] = (-1.1, 1.1),
        line_width: int = 2,
        animation_interval_ms: int = 10,
        max_data_points: int = 1000,
        time_step: float = 0.1,
        decay_rate: float = 10.0,
    ) -> None:
        """
        Initializes the LivePlotAnimator with plotting and animation parameters.

        Args:
            initial_x_lim (tuple[float, float]): Initial x-axis limits (min, max).
            y_lim (tuple[float, float]): Y-axis limits (min, max).
            line_width (int): Width of the plotted line.
            animation_interval_ms (int): Delay between frames in milliseconds.
            max_data_points (int): Maximum number of data points to generate.
            time_step (float): Increment for the time variable in data generation.
            decay_rate (float): Rate of exponential decay for the sine wave.
        """
        self.fig, self.ax = plt.subplots()
        self.line, = self.ax.plot([], [], lw=line_width)
        self.ax.grid(True)

        self.initial_x_lim = initial_x_lim
        self.y_lim = y_lim
        self.animation_interval_ms = animation_interval_ms
        self.max_data_points = max_data_points
        self.time_step = time_step
        self.decay_rate = decay_rate

        self.x_data: list[float] = []
        self.y_data: list[float] = []

    def _data_generator(self) -> Generator[tuple[float, float], None, None]:
        """
        Generates time and corresponding decaying sine wave data points.

        Yields:
            tuple[float, float]: A tuple containing the time `t` and the
                                 calculated y-value `np.sin(2*np.pi*t) * np.exp(-t/self.decay_rate)`.
        """
        current_time = 0.0
        for _ in range(self.max_data_points):
            current_time += self.time_step
            y_value = np.sin(2 * np.pi * current_time) * np.exp(
                -current_time / self.decay_rate
            )
            yield current_time, y_value

    def _init_animation(self) -> tuple[Artist, ...]:
        """
        Initializes the animation by setting axis limits and clearing data.

        Returns:
            tuple[Artist, ...]: A tuple containing the initialized line object.
        """
        self.ax.set_ylim(*self.y_lim)
        self.ax.set_xlim(*self.initial_x_lim)
        self.x_data.clear()
        self.y_data.clear()
        self.line.set_data(self.x_data, self.y_data)
        return (self.line,)

    def _update_frame(self, data: tuple[float, float]) -> tuple[Artist, ...]:
        """
        Updates the plot data for each animation frame and adjusts x-axis limits.

        Args:
            data (tuple[float, float]): A tuple containing the current time and y-value.

        Returns:
            tuple[Artist, ...]: A tuple containing the updated line object.
        """
        time, y_value = data
        self.x_data.append(time)
        self.y_data.append(y_value)

        xmin, xmax = self.ax.get_xlim()
        if time >= xmax:
            self.ax.set_xlim(xmin, 2 * xmax)
            self.fig.canvas.draw_idle()  # Redraw the canvas after x-limit change

        self.line.set_data(self.x_data, self.y_data)
        return (self.line,)

    def run_animation(self) -> None:
        """
        Runs the live plot animation and displays it.
        """
        _ = animation.FuncAnimation(
            self.fig,
            self._update_frame,
            self._data_generator,
            blit=False,
            interval=self.animation_interval_ms,
            repeat=False,
            init_func=self._init_animation,
        )
        plt.show()


if __name__ == '__main__':
    animator = LivePlotAnimator()
    animator.run_animation()
