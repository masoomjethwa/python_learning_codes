#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-26

"""
Animated histogram using matplotlib.animation with efficient bar updates using PathPatch.
"""

# --- Standard Library ---
from typing import Final

# --- Third-Party Libraries ---
# pip install numpy matplotlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.path as mpath
import matplotlib.animation as animation


# --- Configuration ---
NUM_DATA_POINTS: Final[int] = 1000
NUM_HIST_BINS: Final[int] = 100
NUM_ANIMATION_FRAMES: Final[int] = 100


def create_histogram_data() -> tuple[np.ndarray, np.ndarray]:
    """Generates normally distributed data and computes histogram bins."""
    data = np.random.randn(NUM_DATA_POINTS)
    return np.histogram(data, NUM_HIST_BINS)


def construct_path_patch(
    counts: np.ndarray, bins: np.ndarray
) -> tuple[patches.PathPatch, np.ndarray, np.ndarray, np.ndarray]:
    """
    Builds the PathPatch object representing histogram bars.

    Returns:
        - The histogram PathPatch
        - Vertices array for future updates
        - Left edges of bars
        - Bottom y-values of bars
    """
    left = bins[:-1]
    right = bins[1:]
    bottom = np.zeros_like(left)
    top = bottom + counts
    nrects = len(left)
    nverts = nrects * 5

    verts = np.zeros((nverts, 2))
    codes = np.full(nverts, mpath.Path.LINETO)
    codes[0::5] = mpath.Path.MOVETO
    codes[4::5] = mpath.Path.CLOSEPOLY

    # Assign bar vertices
    verts[0::5, 0], verts[0::5, 1] = left, bottom       # MOVETO
    verts[1::5, 0], verts[1::5, 1] = left, top          # LINETO
    verts[2::5, 0], verts[2::5, 1] = right, top         # LINETO
    verts[3::5, 0], verts[3::5, 1] = right, bottom      # LINETO

    bar_path = mpath.Path(verts, codes)
    patch = patches.PathPatch(bar_path, facecolor="green", edgecolor="yellow", alpha=0.7)
    return patch, verts, left, bottom


def animate(
    frame: int,
    verts: np.ndarray,
    ax: plt.Axes,
    patch: patches.PathPatch,
    bottom: np.ndarray
) -> tuple[patches.PathPatch]:
    """
    Animation update function for each frame.

    Args:
        frame: Frame index.
        verts: Vertex array to update.
        ax: Axis object.
        patch: PathPatch to redraw.
        bottom: Baseline for histogram bars.

    Returns:
        Tuple containing the updated patch.
    """
    new_data = np.random.randn(NUM_DATA_POINTS)
    new_counts, _ = np.histogram(new_data, NUM_HIST_BINS)

    verts[1::5, 1] = bottom + new_counts  # top-left y
    verts[2::5, 1] = bottom + new_counts  # top-right y

    # Adjust y-axis if needed
    max_count = new_counts.max()
    if max_count * 1.1 > ax.get_ylim()[1]:
        ax.set_ylim(0, max_count * 1.1)

    return (patch,)


def setup_plot(ax: plt.Axes, left: np.ndarray, right: np.ndarray, top: np.ndarray) -> None:
    """
    Configures the initial appearance of the plot.
    """
    ax.set_xlim(left[0], right[-1])
    ax.set_ylim(0, top.max() * 1.1)
    ax.set_title("Animated Histogram (Normal Distribution)")
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.grid(True, linestyle=":", alpha=0.6)


def main() -> None:
    """
    Entry point of the script that initializes and runs the animation.
    """
    print("--- Starting Animated Histogram Generation ---")

    # Placeholder for generalization (not used directly)
    path_to_file = "path-to-file"
    match path_to_file:
        case str() if path_to_file.endswith(".csv"):
            print(f"Loading data from: {path_to_file}")
        case _:
            print("Generating synthetic normal-distributed data.")

    fig, ax = plt.subplots(figsize=(10, 6))
    counts, bins = create_histogram_data()
    patch, verts, left, bottom = construct_path_patch(counts, bins)
    ax.add_patch(patch)
    setup_plot(ax, left, bins[1:], counts)

    print(f"Generating {NUM_ANIMATION_FRAMES} animation frames...")

    ani = animation.FuncAnimation(
        fig,
        animate,
        fargs=(verts, ax, patch, bottom),
        frames=NUM_ANIMATION_FRAMES,
        interval=50,
        blit=True,
        repeat=False,
    )

    print("Displaying animation window...")
    plt.show()
    print("Animation display closed. Script finished.")


if __name__ == "__main__":
    main()
