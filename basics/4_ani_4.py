#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-6-2025-07-24]
# pip install matplotlib numpy

import subprocess
import os
from pathlib import Path
from typing import List, Optional

import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
import numpy as np
import tempfile


def run_command(command: str) -> None:
    print(f"Running command: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error running command:\n{result.stderr}")
        raise RuntimeError(f"Command failed: {command}")


def make_views(
    ax: Axes3D,
    angles: List[float],
    elevation: Optional[float] = None,
    width: float = 4,
    height: float = 3,
    prefix: str = "tmprot_",
) -> List[Path]:
    """
    Generate images of the 3D plot from multiple azimuth angles.
    Images are saved in a temporary directory.

    Args:
        ax (Axes3D): 3D matplotlib axis.
        angles (List[float]): List of azimuth angles in degrees.
        elevation (Optional[float]): Elevation angle (degrees). If None, keeps current.
        width (float): Figure width in inches.
        height (float): Figure height in inches.
        prefix (str): Prefix for saved image filenames.

    Returns:
        List[Path]: List of paths to generated image files.
    """
    files = []
    ax.figure.set_size_inches(width, height)

    # Use a temp directory to store images
    temp_dir = Path(tempfile.mkdtemp(prefix="rotanim_"))

    for i, angle in enumerate(angles):
        ax.view_init(elev=elevation, azim=angle)
        fname = temp_dir / f"{prefix}{i:03d}.jpeg"
        ax.figure.savefig(fname)
        files.append(fname)

    return files


def make_movie(
    files: List[Path], output: Path, fps: int = 10, bitrate: int = 1800, **kwargs
) -> None:
    """
    Creates a video file (.mp4 or .ogv) from a list of image files using mencoder and ffmpeg.

    Args:
        files (List[Path]): List of image file paths.
        output (Path): Output video file path.
        fps (int): Frames per second.
        bitrate (int): Video bitrate.
    """
    output_name = output.with_suffix("").as_posix()
    output_ext = output.suffix.lower()

    files_str = ",".join(f.as_posix() for f in files)

    command_mp4 = (
        f'mencoder "mf://{files_str}" -mf fps={fps} -o {output_name}.mp4 '
        f'-ovc lavc -lavcopts vcodec=msmpeg4v2:vbitrate={bitrate}'
    )
    command_ogv = command_mp4 + f'; ffmpeg -i {output_name}.mp4 -r {fps} {output.as_posix()}'

    commands = {
        ".mp4": command_mp4,
        ".ogv": command_ogv,
    }

    command = commands.get(output_ext)
    if command is None:
        raise ValueError(f"Unsupported video format: {output_ext}")

    run_command(command)


def make_gif(files: List[Path], output: Path, delay: int = 100, repeat: bool = True, **kwargs) -> None:
    """
    Create an animated GIF from a list of images using ImageMagick's convert.

    Args:
        files (List[Path]): List of image file paths.
        output (Path): Output GIF file path.
        delay (int): Delay between frames in 1/100 seconds.
        repeat (bool): Whether GIF should loop infinitely.
    """
    loop_flag = 0 if repeat else 1  # ImageMagick uses 0 for infinite loop
    files_str = " ".join(f.as_posix() for f in files)

    command = f"convert -delay {delay} -loop {loop_flag} {files_str} {output.as_posix()}"
    run_command(command)


def make_strip(files: List[Path], output: Path, **kwargs) -> None:
    """
    Create a single image strip from a list of images using ImageMagick's montage.

    Args:
        files (List[Path]): List of image file paths.
        output (Path): Output image file path.
    """
    files_str = " ".join(f.as_posix() for f in files)
    command = f"montage -tile 1x -geometry +0+0 {files_str} {output.as_posix()}"
    run_command(command)


def rotanimate(ax: Axes3D, angles: List[float], output: Path, **kwargs) -> None:
    """
    Create an animation (video, gif, or image strip) from a 3D matplotlib axis.

    Args:
        ax (Axes3D): 3D matplotlib axis with plotted data.
        angles (List[float]): List of azimuth angles for the animation.
        output (Path): Output filename; extension determines the format (.mp4, .ogv, .gif, .jpeg, .png).
        **kwargs: Additional parameters like width, height, fps, delay, repeat, bitrate.
    """
    output_ext = output.suffix.lower()

    files = make_views(ax, angles, **kwargs)

    dispatch = {
        ".mp4": make_movie,
        ".ogv": make_movie,
        ".gif": make_gif,
        ".jpeg": make_strip,
        ".jpg": make_strip,
        ".png": make_strip,
    }

    func = dispatch.get(output_ext)
    if func is None:
        raise ValueError(f"Unsupported output format: {output_ext}")

    func(files, output, **kwargs)

    # Cleanup temp files and directory
    for f in files:
        if f.exists():
            f.unlink()
    if files:
        temp_dir = files[0].parent
        try:
            temp_dir.rmdir()
        except OSError:
            pass  # Directory not empty or other error


if __name__ == "__main__":
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    # Generate sample 3D surface data
    X = np.arange(-5, 5, 0.25)
    Y = np.arange(-5, 5, 0.25)
    X, Y = np.meshgrid(X, Y)
    R = np.sqrt(X**2 + Y**2)
    Z = np.sin(R)

    surf = ax.plot_surface(X, Y, Z, cmap=cm.jet)
    plt.axis("off")  # Remove axes for clean visuals

    angles = np.linspace(0, 360, 21)[:-1]  # 20 evenly spaced angles

    # Create a GIF animation (20ms delay between frames)
    rotanimate(ax, angles, Path("movie.gif"), delay=20)

    # Create an MP4 video with 10 fps and bitrate 2000
    rotanimate(ax, angles, Path("movie.mp4"), fps=10, bitrate=2000)

    # Create an OGV video with 10 fps
    rotanimate(ax, angles, Path("movie.ogv"), fps=10)
