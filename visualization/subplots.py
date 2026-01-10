#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
================================================
Matplotlib Multi-Subplot Parametric Animation
================================================

This script demonstrates a synchronized animation across multiple subplots
using `matplotlib.animation.TimedAnimation`. It visualizes different
2D projections of a 3D parametric curve (a helix in x-y-z space).

The animation shows:
1.  The full trace of the curve plotted over time.
2.  A highlighted segment of the curve representing a recent time window.
3.  A marker indicating the current "head" (latest point) of the animation.

This example is useful for visualizing dynamic systems, parametric curves,
or any data where synchronized multi-view rendering is beneficial.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from typing import Iterator, Tuple, List, Final


# --- Third-Party Imports ---
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.lines import Line2D
from matplotlib.axes import Axes
from matplotlib.figure import Figure


# --- Metadata ---
# @author: mp10
# @coding assistant: TGC-2025-07-26


# --- Configuration Constants ---
# Figure and animation properties
FIGURE_SIZE: Final[Tuple[float, float]] = (10, 6)
ANIMATION_INTERVAL_MS: Final[int] = 50  # Delay between frames in milliseconds
HEAD_SLICE_DURATION_SECONDS: Final[float] = 1.0  # Duration of the highlighted segment

# Parametric data generation parameters
TIME_START_PARAM: Final[float] = 0.0
TIME_END_PARAM: Final[float] = 80.0
TIME_POINTS_PARAM: Final[int] = 400

# Plotting limits for each projection
X_LIM: Final[Tuple[float, float]] = (-1.1, 1.1)  # Slightly more than -1 to 1 for padding
Y_LIM: Final[Tuple[float, float]] = (-1.1, 1.1)  # Slightly more than -1 to 1 for padding
Z_LIM: Final[Tuple[float, float]] = (0.0, 800.0) # From 0 to 10 * TIME_END_PARAM

# Line aesthetics
FULL_TRACE_COLOR: Final[str] = "black"
HIGHLIGHT_COLOR: Final[str] = "red"
HIGHLIGHT_LINEWIDTH: Final[float] = 2.0
HEAD_MARKER: Final[str] = "o"
HEAD_MARKER_COLOR: Final[str] = "red"
HEAD_MARKER_EDGECOLOR: Final[str] = "red" # Typically same as marker color for solid dot
HEAD_MARKER_SIZE: Final[float] = 5.0 # Size of the head marker


class MultiSubplotAnimation(animation.TimedAnimation):
    """
    A Matplotlib animation class to display synchronized parametric data
    across multiple subplots.

    This class inherits from `matplotlib.animation.TimedAnimation`, which provides
    a framework for animations where frames are drawn at regular time intervals.

    Attributes:
        t (np.ndarray): The 1D NumPy array representing the time parameter.
        x (np.ndarray): The 1D NumPy array for the X-component of the parametric data.
        y (np.ndarray): The 1D NumPy array for the Y-component of the parametric data.
        z (np.ndarray): The 1D NumPy array for the Z-component of the parametric data.

        _drawn_artists (List[Line2D]): A list of all `Line2D` objects that need to
                                       be updated per frame for blitting.

        # Line2D objects for Subplot 1 (X vs Y):
        line1 (Line2D): Shows the full trace of (x, y) up to the current frame.
        line1a (Line2D): Shows the highlighted recent segment of (x, y).
        line1e (Line2D): Shows the "head" marker (current point) for (x, y).

        # Line2D objects for Subplot 2 (Y vs Z):
        line2 (Line2D): Shows the full trace of (y, z) up to the current frame.
        line2a (Line2D): Shows the highlighted recent segment of (y, z).
        line2e (Line2D): Shows the "head" marker (current point) for (y, z).

        # Line2D objects for Subplot 3 (X vs Z):
        line3 (Line2D): Shows the full trace of (x, z) up to the current frame.
        line3a (Line2D): Shows the highlighted recent segment of (x, z).
        line3e (Line2D): Shows the "head" marker (current point) for (x, z).
    """

    def __init__(self) -> None:
        """
        Initializes the animation figure, subplots, and data lines.
        """
        fig: Figure = plt.figure(figsize=FIGURE_SIZE)
        fig.suptitle("Parametric Curve Projections Animation") # Overall title for the figure

        # Create subplots using GridSpec for a specific layout:
        # One large subplot on the left, two smaller ones stacked on the right.
        gs = fig.add_gridspec(2, 2)
        ax1: Axes = fig.add_subplot(gs[:, 0]) # Spans all rows in the first column
        ax2: Axes = fig.add_subplot(gs[0, 1]) # Top right
        ax3: Axes = fig.add_subplot(gs[1, 1]) # Bottom right

        # Define parameter 't' and compute parametric data (x, y, z)
        self.t: np.ndarray = np.linspace(TIME_START_PARAM, TIME_END_PARAM, TIME_POINTS_PARAM)
        self.x: np.ndarray = np.cos(2 * np.pi * self.t / 10)
        self.y: np.ndarray = np.sin(2 * np.pi * self.t / 10)
        self.z: np.ndarray = 10 * self.t # Linear ramp for z

        # --- Setup ax1: x vs y projection ---
        ax1.set_xlabel("X-coordinate")
        ax1.set_ylabel("Y-coordinate")
        ax1.set_xlim(X_LIM)
        ax1.set_ylim(Y_LIM)
        ax1.set_title("X-Y Projection")
        ax1.set_aspect('equal', adjustable='box') # Maintain aspect ratio for circular motion
        ax1.grid(True, linestyle=':', alpha=0.6)
        
        self.line1 = Line2D([], [], color=FULL_TRACE_COLOR)
        self.line1a = Line2D([], [], color=HIGHLIGHT_COLOR, linewidth=HIGHLIGHT_LINEWIDTH)
        self.line1e = Line2D([], [], color=HEAD_MARKER_COLOR, marker=HEAD_MARKER,
                             markeredgecolor=HEAD_MARKER_EDGECOLOR, markersize=HEAD_MARKER_SIZE)
        for line in (self.line1, self.line1a, self.line1e):
            ax1.add_line(line)

        # --- Setup ax2: y vs z projection ---
        ax2.set_xlabel("Y-coordinate")
        ax2.set_ylabel("Z-coordinate")
        ax2.set_xlim(Y_LIM)
        ax2.set_ylim(Z_LIM)
        ax2.set_title("Y-Z Projection")
        ax2.grid(True, linestyle=':', alpha=0.6)
        
        self.line2 = Line2D([], [], color=FULL_TRACE_COLOR)
        self.line2a = Line2D([], [], color=HIGHLIGHT_COLOR, linewidth=HIGHLIGHT_LINEWIDTH)
        self.line2e = Line2D([], [], color=HEAD_MARKER_COLOR, marker=HEAD_MARKER,
                             markeredgecolor=HEAD_MARKER_EDGECOLOR, markersize=HEAD_MARKER_SIZE)
        for line in (self.line2, self.line2a, self.line2e):
            ax2.add_line(line)

        # --- Setup ax3: x vs z projection ---
        ax3.set_xlabel("X-coordinate")
        ax3.set_ylabel("Z-coordinate")
        ax3.set_xlim(X_LIM)
        ax3.set_ylim(Z_LIM)
        ax3.set_title("X-Z Projection")
        ax3.grid(True, linestyle=':', alpha=0.6)

        self.line3 = Line2D([], [], color=FULL_TRACE_COLOR)
        self.line3a = Line2D([], [], color=HIGHLIGHT_COLOR, linewidth=HIGHLIGHT_LINEWIDTH)
        self.line3e = Line2D([], [], color=HEAD_MARKER_COLOR, marker=HEAD_MARKER,
                             markeredgecolor=HEAD_MARKER_EDGECOLOR, markersize=HEAD_MARKER_SIZE)
        for line in (self.line3, self.line3a, self.line3e):
            ax3.add_line(line)
        
        # Adjust layout to prevent subplots from overlapping
        fig.tight_layout(rect=[0, 0.03, 1, 0.95]) # Adjust rect to make space for suptitle

        # Initialize the TimedAnimation.
        # `blit=True` means only the artists in `_drawn_artists` are redrawn, optimizing performance.
        super().__init__(fig, interval=ANIMATION_INTERVAL_MS, blit=True)

    def _draw_frame(self, framedata: int) -> None:
        """
        Draws a single frame of the animation.

        This method updates the data for all lines and markers in all subplots
        based on the current `framedata` (frame index).

        Parameters:
            framedata (int): The current frame index provided by `FuncAnimation`.
                             This corresponds to an index in `self.t`, `self.x`, etc.
        """
        i: int = framedata
        
        # Handle the head index to avoid negative indexing for `self.t[head]`
        head: int = i - 1
        if head < 0:
            head = 0 # Ensure head is not negative for accessing data points

        # Calculate the slice for the highlighted segment.
        # It includes points where time `t` is within the last `HEAD_SLICE_DURATION_SECONDS`
        # relative to the current time `self.t[i]`, and `t` is less than `self.t[i]`.
        # This creates a "tail" effect.
        head_slice: np.ndarray = (self.t > self.t[i] - HEAD_SLICE_DURATION_SECONDS) & (self.t < self.t[i])

        # --- Update data for ax1 (x vs y) ---
        self.line1.set_data(self.x[:i], self.y[:i])  # Full trace up to current point
        self.line1a.set_data(self.x[head_slice], self.y[head_slice]) # Highlighted segment
        self.line1e.set_data(self.x[head], self.y[head]) # Head marker

        # --- Update data for ax2 (y vs z) ---
        self.line2.set_data(self.y[:i], self.z[:i])
        self.line2a.set_data(self.y[head_slice], self.z[head_slice])
        self.line2e.set_data(self.y[head], self.z[head])

        # --- Update data for ax3 (x vs z) ---
        self.line3.set_data(self.x[:i], self.z[:i])
        self.line3a.set_data(self.x[head_slice], self.z[head_slice])
        self.line3e.set_data(self.x[head], self.z[head])

        # Store all artists that are explicitly drawn for blitting optimization.
        # These are the only elements that `FuncAnimation` will re-render each frame.
        self._drawn_artists = [
            self.line1, self.line1a, self.line1e,
            self.line2, self.line2a, self.line2e,
            self.line3, self.line3a, self.line3e,
        ]

    def new_frame_seq(self) -> Iterator[int]:
        """
        Returns an iterator that yields the sequence of frame indices for the animation.

        Overrides the base class method to define the total number of frames.

        Returns:
            Iterator[int]: An iterator over integers from 0 to `self.t.size - 1`.
        """
        # The number of frames is equal to the number of data points.
        # `self.t.size` gives the total number of points.
        return iter(range(self.t.size))

    def _init_draw(self) -> None:
        """
        Initializes the drawing for the animation.

        This method is called once at the very beginning of the animation
        to set the initial state of all artists to be animated (usually,
        clearing their data).
        """
        # List all Line2D objects managed by this animation.
        lines_to_initialize: List[Line2D] = [
            self.line1, self.line1a, self.line1e,
            self.line2, self.line2a, self.line2e,
            self.line3, self.line3a, self.line3e,
        ]
        # Set all line data to empty arrays, effectively clearing them.
        for line in lines_to_initialize:
            line.set_data([], [])


def main() -> None:
    """
    Main function to run the multi-subplot animation demo.
    It creates an instance of `MultiSubplotAnimation` and displays it.
    """
    print("Starting multi-subplot animation demo...")
    try:
        ani = MultiSubplotAnimation()
        
        # Uncomment the following line to save the animation to a file:
        # Requires 'ffmpeg' to be installed and accessible in PATH.
        # Example: ani.save('parametric_helix_animation.mp4', writer='ffmpeg', dpi=200)
        # For GIF: ani.save('parametric_helix_animation.gif', writer='imagemagick', dpi=100)
        # print("Saving animation... This might take a while.")
        # ani.save('parametric_helix_animation.mp4', writer='ffmpeg', dpi=150)
        # print("Animation saved.")

        plt.show() # Displays the animation window and blocks until closed
        print("Animation window closed. Exiting.")

    except Exception as e:
        print(f"An error occurred during animation: {e}", file=sys.stderr)
        sys.exit(1) # Exit with an error code


if __name__ == "__main__":
    # Recommended check for Python version for modern type hinting features.
    if sys.version_info < (3, 9):
        print("Warning: This script uses type hints (e.g., list[float]) that are "
              "fully supported in Python 3.9+. Running on older versions might "
              "cause syntax warnings or errors. Please consider upgrading.", file=sys.stderr)
    
    main()