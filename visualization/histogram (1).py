#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-26072025

"""
Animated histogram visualization using matplotlib.animation.

This script uses matplotlib's Path and PathPatch for efficient bar updates,
creating a dynamic histogram animation that mimics incoming streaming data.
"""

# --- Standard Library Imports ---
from typing import Final, Tuple

# --- Third-Party Imports ---
# pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.path as mpath
import matplotlib.animation as animation

# --- Constants ---
NUM_DATA_POINTS: Final[int] = 1000
NUM_HIST_BINS: Final[int] = 100
NUM_ANIMATION_FRAMES: Final[int] = 100


def generate_initial_histogram_data() -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate the initial histogram data.

    Returns:
        A tuple containing the histogram counts and bin edges.
    """
    data = np.random.randn(NUM_DATA_POINTS)
    return np.histogram(data, NUM_HIST_BINS)


def construct_histogram_path(
    bin_counts: np.ndarray,
    bin_edges: np.ndarray,
) -> Tuple[mpath.Path, np.ndarray]:
    """
    Construct a Path object representing the histogram bars.

    Args:
        bin_counts: The frequency counts per bin.
        bin_edges: The bin edges from the histogram.

    Returns:
        A Path object representing all histogram bars and
        the associated vertices array for dynamic updates.
    """
    left = bin_edges[:-1]
    right = bin_edges[1:]
    bottom = np.zeros_like(left)
    top = bottom + bin_counts

    nrects = len(left)
    nverts = nrects * 5  # 5 vertices per rectangle
    verts = np.zeros((nverts, 2), dtype=float)
    codes = np.full(nverts, mpath.Path.LINETO, dtype=int)
    codes[0::5] = mpath.Path.MOVETO
    codes[4::5] = mpath.Path.CLOSEPOLY

    verts[0::5, 0] = left
    verts[0::5, 1] = bottom
    verts[1::5, 0] = left
    verts[1::5, 1] = top
    verts[2::5, 0] = right
    verts[2::5, 1] = top
    verts[3::5, 0] = right
    verts[3::5, 1] = bottom

    return mpath.Path(verts, codes), verts


def update_histogram_frame(
    frame_idx: int,
    verts: np.ndarray,
    ax: plt.Axes,
    patch: patches.PathPatch,
) -> Tuple[patches.PathPatch]:
    """
    Animation update function called each frame.

    Args:
        frame_idx: The current frame number.
        verts: The shared vertices array to update.
        ax: The Matplotlib Axes object.
        patch: The PathPatch object for the histogram.

    Returns:
        A tuple containing the updated patch for blitting.
    """
    new_data = np.random.randn(NUM_DATA_POINTS)
    new_counts, _ = np.histogram(new_data, NUM_HIST_BINS)
    bottom = np.zeros_like(new_counts)

    # Update y-values of histogram tops
    verts[1::5, 1] = bottom + new_counts
    verts[2::5, 1] = bottom + new_counts

    max_count = new_counts.max()
    current_ylim = ax.get_ylim()[1]
    if max_count * 1.1 > current_ylim:
        ax.set_ylim(bottom.min(), max_count * 1.1)

    return (patch,)


def setup_animation() -> None:
    """
    Set up the animated histogram and start the animation loop.
    """
    print("--- Starting Animated Histogram Generation ---")

    fig, ax = plt.subplots(figsize=(10, 6))
    counts, bins = generate_initial_histogram_data()

    bar_path, verts = construct_histogram_path(counts, bins)
    patch = patches.PathPatch(
        bar_path,
        facecolor='green',
        edgecolor='yellow',
        alpha=0.7,
    )
    ax.add_patch(patch)

    # Configure axis limits and labels
    ax.set_xlim(bins[0], bins[-1])
    ax.set_ylim(0, counts.max() * 1.1)
    ax.set_title("Animated Histogram (Normal Distribution)")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.grid(True, linestyle=':', alpha=0.6)

    print(f"Generating {NUM_ANIMATION_FRAMES} animation frames.")

    ani = animation.FuncAnimation(
        fig,
        func=update_histogram_frame,
        frames=NUM_ANIMATION_FRAMES,
        fargs=(verts, ax, patch),
        interval=50,
        blit=True,
        repeat=False,
    )

    print("Displaying animation. Close the window to continue.")
    plt.show()
    print("Animation display closed. Script finished.")


def main() -> None:
    """
    Main entry point for the script.
    """
    # Placeholder path for generalization
    data_path = "path-to-file"

    # Could be used to load/save data in production
    match data_path:
        case str() if data_path.endswith(".csv"):
            print(f"Would load data from: {data_path}")
        case _:
            print("No external data file loaded. Using random data.")

    setup_animation()


if __name__ == "__main__":
    main()
