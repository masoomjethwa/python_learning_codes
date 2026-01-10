#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

"""
This script creates an interactive and animated bar plot using Matplotlib.
It initializes a set of bars and then, for a fixed number of frames,
it shuffles the height of the bars, redraws the plot, and pauses,
creating a dynamic visualization.
"""

import matplotlib.pyplot as plt
from time import sleep
from random import shuffle
from typing import List, Final


# --- Configuration Constants ---
NUM_BARS: Final[int] = 100         # Number of bars in the plot
NUM_ANIMATION_FRAMES: Final[int] = 50 # Total number of frames for the animation
FRAME_DELAY_SECONDS: Final[float] = 0.1 # Delay between frames in seconds (e.g., 0.1 for 10 FPS)


def animate_shuffled_bars() -> None:
    """
    Creates an animated bar plot where the heights of the bars are
    randomly shuffled in each frame. The animation runs for a predefined
    number of frames.
    """
    print("\n--- Starting Interactive Bar Plot Animation ---")
    print(f"Number of bars: {NUM_BARS}")
    print(f"Number of frames: {NUM_ANIMATION_FRAMES}")
    print(f"Frame delay: {FRAME_DELAY_SECONDS} seconds")

    # Turn on interactive mode for Matplotlib.
    # This allows plots to be updated and displayed without blocking the script.
    plt.ion()

    # Create the figure and a single axes object
    fig, ax = plt.subplots(figsize=(10, 6))

    # Initialize x (bar positions) and y (bar heights) values
    x_values: List[int] = list(range(NUM_BARS))
    y_values: List[int] = list(range(NUM_BARS))

    # Set initial fixed limits for consistent viewing, providing some padding
    initial_y_min: int = min(y_values)
    initial_y_max: int = max(y_values)
    ax.set_ylim(initial_y_min - (initial_y_max - initial_y_min) * 0.1,
                initial_y_max + (initial_y_max - initial_y_min) * 0.1)
    ax.set_xlim(-1, NUM_BARS) # Give a small margin on x-axis

    # Set fixed labels and title for the plot
    ax.set_xlabel("Bar Index")
    ax.set_ylabel("Value")
    ax.set_title("Animated Bar Plot (Shuffling Values)")

    for frame_num in range(NUM_ANIMATION_FRAMES):
        # Clear the current content of the axes to redraw
        ax.clear()

        # Draw the bars with the current y_values
        ax.bar(x_values, y_values, color='skyblue', edgecolor='black')

        # Re-apply static settings after clearing the axes
        ax.set_ylim(initial_y_min - (initial_y_max - initial_y_min) * 0.1,
                    initial_y_max + (initial_y_max - initial_y_min) * 0.1)
        ax.set_xlim(-1, NUM_BARS)
        ax.set_xlabel("Bar Index")
        ax.set_ylabel("Value")
        ax.set_title(f"Animated Bar Plot (Frame {frame_num + 1}/{NUM_ANIMATION_FRAMES})")

        # Redraw the canvas and flush events to update the display immediately
        fig.canvas.draw()
        fig.canvas.flush_events()

        # Pause for the specified delay
        sleep(FRAME_DELAY_SECONDS)

        # Shuffle the y values for the next frame
        shuffle(y_values)

    # After the loop finishes, turn off interactive mode
    plt.ioff()
    # Close the figure window
    plt.close(fig)
    print("--- Bar plot animation finished. ---")


def main() -> None:
    """
    Main function to execute the bar plot animation demonstration.
    """
    animate_shuffled_bars()


if __name__ == '__main__':
    main()
