#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install matplotlib

import random
from pathlib import Path

import matplotlib.pyplot as plt

FONT_SIZES: list[int] = [12, 12]  # Possible font sizes for labels and titles


def example_plot(ax: plt.Axes) -> None:
    """
    Plot example data on the given axis with randomized font sizes.

    Args:
        ax (plt.Axes): Matplotlib axis to plot on.
    """
    ax.plot([1, 2])
    ax.set_xlabel("x-label", fontsize=random.choice(FONT_SIZES))
    ax.set_ylabel("y-label", fontsize=random.choice(FONT_SIZES))
    ax.set_title("Title", fontsize=random.choice(FONT_SIZES))


def main() -> None:
    """
    Create a 2x2 grid of subplots, plot example data,
    and save the figure to PNG and PDF files.
    """
    fig, axes = plt.subplots(nrows=2, ncols=2)
    for ax in axes.flatten():
        example_plot(ax)

    plt.tight_layout()

    # Display the figure interactively
    plt.show()

    # Save plots to the user-specified directory (replace "path-to-save" accordingly)
    output_dir = Path("path-to-save")
    output_dir.mkdir(parents=True, exist_ok=True)

    png_path = output_dir / "foo1.png"
    pdf_path = output_dir / "foo1.pdf"

    fig.savefig(png_path)
    fig.savefig(pdf_path)

    print(f"Plots saved to:\n- {png_path}\n- {pdf_path}")


if __name__ == "__main__":
    main()
