#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

# pip install numpy matplotlib scipy

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as ss
import matplotlib.animation as animation
from typing import TYPE_CHECKING

# Mypy for matplotlib
if TYPE_CHECKING:
    from matplotlib.artist import Artist


class BayesianBetaUpdater:
    """
    Animates the update of a Beta distribution based on a series of Bernoulli trials.

    The Beta distribution is used here as a conjugate prior for the Bernoulli
    distribution's probability parameter, allowing for a straightforward Bayesian update.
    """

    def __init__(
        self,
        ax: plt.Axes,
        true_probability: float = 0.5,
        x_range_min: float = 0.0,
        x_range_max: float = 1.0,
        y_range_min: float = 0.0,
        y_range_max: float = 15.0,
        num_x_points: int = 200,
        line_color: str = 'k-',
        vertical_line_style: str = '--',
        vertical_line_color: str = 'black',
    ) -> None:
        """
        Initializes the BayesianBetaUpdater with plotting parameters and true probability.

        Args:
            ax (plt.Axes): The matplotlib axes object to plot on.
            true_probability (float): The true probability of success for the Bernoulli trials.
                                      This is represented by a vertical line on the plot.
            x_range_min (float): Minimum value for the x-axis range of the Beta distribution.
            x_range_max (float): Maximum value for the x-axis range of the Beta distribution.
            y_range_min (float): Minimum value for the y-axis (PDF value) range.
            y_range_max (float): Maximum value for the y-axis (PDF value) range.
            num_x_points (int): Number of points to use for plotting the Beta distribution.
            line_color (str): Matplotlib line style and color for the Beta distribution.
            vertical_line_style (str): Matplotlib line style for the vertical true probability line.
            vertical_line_color (str): Matplotlib line color for the vertical true probability line.
        """
        self.successes: int = 0
        self.true_probability: float = true_probability
        self.ax: plt.Axes = ax

        # Initialize the plot line for the Beta distribution
        (self.distribution_line,) = self.ax.plot([], [], line_color)
        self.x_values: np.ndarray = np.linspace(x_range_min, x_range_max, num_x_points)

        # Set up plot parameters
        self.ax.set_xlim(x_range_min, x_range_max)
        self.ax.set_ylim(y_range_min, y_range_max)
        self.ax.grid(True)

        # This vertical line represents the theoretical value, to
        # which the plotted distribution should converge.
        self.ax.axvline(
            true_probability, linestyle=vertical_line_style, color=vertical_line_color
        )

    def init_animation(self) -> tuple['Artist', ...]:
        """
        Initializes the animation by resetting the success count and clearing the plot line.

        Returns:
            tuple[Artist, ...]: A tuple containing the initialized plot line.
        """
        self.successes = 0
        self.distribution_line.set_data([], [])
        return (self.distribution_line,)

    def __call__(self, frame_number: int) -> tuple['Artist', ...]:
        """
        Updates the Beta distribution based on a new simulated Bernoulli trial.

        This method is called by FuncAnimation for each frame.

        Args:
            frame_number (int): The current frame number (equivalent to the total number of trials).

        Returns:
            tuple[Artist, ...]: A tuple containing the updated plot line.
        """
        if frame_number == 0:
            return self.init_animation()

        # Simulate a Bernoulli trial: Choose success based on a random uniform pick
        if np.random.rand() < self.true_probability:
            self.successes += 1

        # Calculate the parameters for the Beta distribution: alpha = successes + 1, beta = failures + 1
        failures = frame_number - self.successes
        y_values = ss.beta.pdf(
            self.x_values, self.successes + 1, failures + 1
        )
        self.distribution_line.set_data(self.x_values, y_values)
        return (self.distribution_line,)


if __name__ == '__main__':
    # Set up the figure and axes for the plot
    fig, ax = plt.subplots()

    # Create an instance of the BayesianBetaUpdater
    # You can change the true_probability here to observe convergence to different values
    updater = BayesianBetaUpdater(ax, true_probability=0.7)

    # Create the animation
    # frames: np.arange(1, 101) means it will run for 100 frames (trials), starting from 1
    # interval: Delay between frames in milliseconds
    # blit: Whether to use blitting for optimized drawing
    animation_instance = animation.FuncAnimation(
        fig,
        updater,
        frames=np.arange(100),
        init_func=updater.init_animation,
        interval=100,
        blit=True,
    )

    # Display the animation
    plt.show()
