#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install moviepy matplotlib numpy

"""
Analyze bacterial growth from microscope footage.

Steps:
1. Load a short microscope video clip.
2. Threshold brightness to identify bacteria.
3. Track bacterial population area over time.
4. Fit an exponential growth curve to the data.
5. Create a side-by-side video showing original footage,
   thresholded bacteria, and growth plot animation.
"""

from pathlib import Path
from typing import Callable, Tuple

import numpy as np
import matplotlib.pyplot as plt
from moviepy.editor import VideoClip, VideoFileClip, clips_array
from moviepy.video.io.bindings import mplfig_to_npimage


# Constants
VIDEO_PATH: Path = Path("path-to-file")  # Generalized video input path placeholder
OUTPUT_VIDEO: Path = Path("path-to-file")  # Generalized output video path placeholder
SUBCLIP_DURATION: Tuple[int, int] = (0, 7)  # Seconds to extract from video
FPS: int = 15
THRESHOLD_RATIO: float = 0.8  # Threshold to isolate bacteria in green channel


def load_video(path: Path) -> VideoFileClip:
    """
    Load video from specified path and extract a subclip.

    Args:
        path: Path to the video file.

    Returns:
        A 7-second VideoFileClip without audio.
    """
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. Please provide the video manually "
            "or download using: youtube-dl gEwzDydciWc -o growth.mp4"
        )
    return VideoFileClip(str(path), audio=False).subclip(*SUBCLIP_DURATION)


def threshold_frame(frame: np.ndarray) -> np.ndarray:
    """
    Apply brightness threshold to isolate bacteria regions.

    Uses average brightness of top-left 50x50 pixel region for normalization.

    Args:
        frame: A video frame as a numpy array (H, W, 3).

    Returns:
        Boolean mask indicating bacteria presence.
    """
    ambient_brightness = np.mean(frame[:50, :50])
    green_channel = frame[:, :, 1]
    return (green_channel / ambient_brightness) < THRESHOLD_RATIO


def compute_population_area(
    clip: VideoFileClip,
) -> Tuple[list[Tuple[float, float]], VideoFileClip]:
    """
    Process video to compute bacterial pixel area per frame.

    Args:
        clip: VideoFileClip object.

    Returns:
        Tuple of:
            - List of (time, area) tuples.
            - Thresholded video clip converted to RGB for display.
    """
    # Apply threshold to each frame
    thresholded = clip.fl_image(threshold_frame)
    thresholded_mask = thresholded.set_ismask(True).to_RGB()

    # Compute sum of bacteria pixels per frame with timestamp
    areas = [(t, frame.sum()) for t, frame in thresholded.iter_frames(with_times=True)]

    return areas, thresholded_mask


def fit_growth_curve(
    areas: list[Tuple[float, float]],
) -> Tuple[np.ndarray, np.ndarray, float, float]:
    """
    Fit an exponential growth curve A * exp(r * t) to area data.

    Args:
        areas: List of (time, area) data points.

    Returns:
        times: Array of time values.
        surface_areas: Array of area values.
        r: Growth rate.
        log_a: Logarithm of initial area A.
    """
    times, surface_areas = zip(*areas)
    times_arr = np.array(times)
    areas_arr = np.array(surface_areas)
    r, log_a = np.polyfit(times_arr, np.log(areas_arr), 1)
    return times_arr, areas_arr, r, log_a


def make_growth_plot(
    times: np.ndarray, areas: np.ndarray, r: float, log_a: float
) -> Tuple[plt.Figure, Callable[[float], np.ndarray]]:
    """
    Create an animated Matplotlib plot of bacterial growth.

    Args:
        times: Array of time points.
        areas: Array of surface areas.
        r: Growth rate.
        log_a: Logarithm of initial area.

    Returns:
        Tuple of:
            - Matplotlib figure object.
            - Update function producing frames for animation.
    """
    fig, ax = plt.subplots(figsize=(3, 2.5), facecolor="white")
    ax.plot(
        times,
        np.exp(log_a + r * times),
        linestyle="--",
        color="black",
        linewidth=2,
        label=r"$Ae^{rt}$",
    )
    line, = ax.plot([], [], color="red", linewidth=3)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Population surface (pixels)")
    ax.legend(loc="upper left")
    fig.tight_layout()

    def update_frame(t: float) -> np.ndarray:
        mask = times <= t
        line.set_data(times[mask], areas[mask])
        return mplfig_to_npimage(fig)

    return fig, update_frame


def main() -> None:
    """Main pipeline: load video, analyze growth, and generate output video."""
    # Load and clip video
    video = load_video(VIDEO_PATH)

    # Threshold video frames and compute bacterial areas
    areas_data, thresholded_clip = compute_population_area(video)

    # Fit exponential growth curve to area data
    times_arr, areas_arr, growth_rate, log_initial_area = fit_growth_curve(areas_data)

    # Generate animated growth plot video clip
    _, plot_update = make_growth_plot(times_arr, areas_arr, growth_rate, log_initial_area)
    plot_clip = VideoClip(plot_update, duration=video.duration)

    # Compose final side-by-side video: original, thresholded, plot
    clips_row = [
        video.resize(0.6).margin(2, color=(255, 255, 255)),
        thresholded_clip.resize(0.6).margin(2, color=(255, 255, 255)),
        plot_clip.margin(2, color=(255, 255, 255)),
    ]
    final_video = clips_array([clips_row], bg_color=(255, 255, 255))

    # Export final video file
    final_video.write_videofile(str(OUTPUT_VIDEO), fps=FPS)

    print(f"\nExported growth analysis video to: {OUTPUT_VIDEO}")


if __name__ == "__main__":
    main()
