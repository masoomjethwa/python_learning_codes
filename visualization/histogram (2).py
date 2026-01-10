#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-26072025

"""
Animated histogram using matplotlib.animation and PathPatch for fast bar updates.

This script simulates dynamic histogram changes over time, representing streaming data.
"""

# --- Standard Library Imports ---
from typing import Final

# --- Third-Party Imports ---
# pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.path as mpath
import matplotlib.animation as animation


# --- Configuration Constants ---
NUM_DATA_POINTS: Final[int] = 1000
NUM_HIST_BINS: Final[int] = 100
NUM_ANIMATION_FRAMES: Final[int] = 100


def generate_histogram_data() -> tuple[np.ndarray, np.ndarray]:
    """
    Generate a random normal distribution and compute its histogram.

    Returns:
        Tuple of histogram counts and bin edges.
    """
    data = np.random.randn(NUM_DATA_POINTS)
    return np.histogram(data, NUM_HIST_BINS)


def build_histogram_path(
    counts: np.ndarray, bins: np.ndarray
) -> tuple[mpath.Path, np.ndarray, np.ndarray]:
    """
    Build a matplotlib Path for efficient histogram rendering.

    Args:
        counts: Histogram counts.
        bins: Histogram bin edges.

    Returns:
        A tuple containing:
            - Path object representing all histogram bars.
            - The vertex array for later update.
            - The base of histogram bars (zeros).
    """
    left = bins[:-1]
    right = bins[1:]
    bottom = np.zeros_like(left)
    top = bottom + counts
    nrects = len(left)
    nverts = nrects * 5

    verts = np.zeros((nverts, 2), dtype=float)
    codes = np.full(nverts, mpath.Path.LINETO, dtype=int)
    codes[0::5] = mpath.Path.MOVETO
    codes[4::5] = mpath.Path.CLOSEPOLY

    # Assigning vertices for all rectangles
    verts[0::5, 0] = left
    verts[0::5, 1] = bottom
    verts[1::5, 0] = left
    verts[1::5, 1] = top
    verts[2::5, 0] = right
    verts[2::5, 1] = top
    verts[3::5, 0] = right
    verts[3::5, 1] = bottom

    return mpath.Path(verts, codes), verts, bottom


def update_frame(
    frame: int,
    verts: np.ndarray,
    ax: plt.Axes,
    patch: patches.PathPatch,
    bottom: np.ndarray
) -> tuple[patches.PathPatch]:
    """
    Update histogram bars dynamically for each animation frame.

    Args:
        frame: Current frame index.
        verts: Vertices array representing histogram bars.
        ax: The plot axes.
        patch: The PathPatch to be updated.
        bottom: The base level of bars (typically zero).

    Returns:
        Tuple with the updated patch for blitting.
    """
    new_data = np.random.randn(NUM_DATA_POINTS)
    new_counts, _ = np.histogram(new_data, NUM_HIST_BINS)

    verts[1::5, 1] = bottom + new_counts  # top-left corner
    verts[2::5, 1] = bottom + new_counts  # top-right corner

    max_new = new_counts.max()
    current_ylim = ax.get_ylim()[1]
    if max_new * 1.1 > current_ylim:
        ax.set_ylim(bottom.min(), max_new * 1.1)

    return (patch,)


def setup_animation() -> None:
    """
    Setup and run the animated histogram.
    """
    print("--- Starting Animated Histogram Generation ---")

    fig, ax = plt.subplots(figsize=(10, 6))
    counts, bins = generate_histogram_data()

    path_obj, verts, bottom = build_histogram_path(counts, bins)
    patch = patches.PathPatch(path_obj, facecolor="green", edgecolor="yellow", alpha=0.7)
    ax.add_patch(patch)

    # Set plot limits
    ax.set_xlim(bins[0], bins[-1])
    ax.set_ylim(0, counts.max() * 1.1)

    ax.set_title("Animated Histogram (Normal Distribution)")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.grid(True, linestyle=":", alpha=0.6)

    print(f"Generating {NUM_ANIMATION_FRAMES} animation frames...")

    ani = animation.FuncAnimation(
        fig=fig,
        func=update_frame,
        fargs=(verts, ax, patch, bottom),
        frames=NUM_ANIMATION_FRAMES,
        interval=50,
        blit=True,
        repeat=False,
    )

    print("Displaying animation. Close the window to continue.")
    plt.show()
    print("Animation display closed. Script finished.")


def main() -> None:
    """
    Entry point of the script.
    """
    path_to_data = "path-to-file"  # Placeholder for real data sources

    match path_to_data:
        case str() if path_to_data.endswith(".csv"):
            print(f"Would load CSV from: {path_to_data}")
        case _:
            print("Using randomly generated data.")

    setup_animation()


if __name__ == "__main__":
    main()
