#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

"""
3D Cone Rotation Visualization using Euler Angles.

This script builds a 3D cone and applies rotation using specified
Euler angles (phi, theta, psi). The cone and its rotated axis
are visualized using Matplotlib.
"""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # Required for 3D plotting (even if unused directly)


def euler_rot(XYZ: np.ndarray, phi: float, theta: float, psi: float) -> np.ndarray:
    """
    Apply Euler rotation to 3D points using Tait-Bryan angles.

    Args:
        XYZ (np.ndarray): Array of shape (3, N) containing points to rotate.
        phi (float): Rotation about the X-axis (roll).
        theta (float): Rotation about the Y-axis (pitch).
        psi (float): Rotation about the Z-axis (yaw).

    Returns:
        np.ndarray: Rotated array of shape (3, N).
    """
    ERot = np.array([
        [
            np.cos(theta) * np.cos(psi),
            -np.cos(phi) * np.sin(psi) + np.sin(phi) * np.sin(theta) * np.cos(psi),
            np.sin(phi) * np.sin(psi) + np.cos(phi) * np.sin(theta) * np.cos(psi),
        ],
        [
            np.cos(theta) * np.sin(psi),
            np.cos(phi) * np.cos(psi) + np.sin(phi) * np.sin(theta) * np.sin(psi),
            -np.sin(phi) * np.cos(psi) + np.cos(phi) * np.sin(theta) * np.sin(psi),
        ],
        [
            -np.sin(theta),
            np.sin(phi) * np.cos(theta),
            np.cos(phi) * np.cos(theta),
        ],
    ])

    return ERot @ XYZ


def create_cone(
    radius: float,
    height: float,
    levels: int,
    points_per_circle: int
) -> np.ndarray:
    """
    Generate mesh points for a cone oriented along the z-axis.

    Args:
        radius (float): Base radius of the cone.
        height (float): Height of the cone.
        levels (int): Number of vertical layers.
        points_per_circle (int): Number of points in each circular layer.

    Returns:
        np.ndarray: Array of shape (3, levels * points_per_circle) containing points.
    """
    angles = np.linspace(0, 2 * np.pi, points_per_circle, endpoint=False)
    heights = np.linspace(0, 1, levels)

    x = np.hstack([radius * (1 - h) * np.cos(angles) for h in heights])
    y = np.hstack([radius * (1 - h) * np.sin(angles) for h in heights])
    z = np.hstack([np.full(points_per_circle, h * height) for h in heights])

    return np.vstack((x, y, z))


def plot_cone_with_rotation() -> None:
    """Create and display a rotated cone using Euler angles."""
    # Parameters
    radius = 1.0
    height = 5.0
    phi = 0.5    # Roll
    theta = 0.25 # Pitch
    psi = 0.0    # Yaw

    levels = 10
    points_per_circle = 50

    # Define cone axis vector before rotation
    axis = np.array([[0.0], [0.0], [height]])
    rotated_axis = euler_rot(axis, phi, theta, psi)

    # Generate cone mesh and apply rotation
    cone_points = create_cone(radius, height, levels, points_per_circle)
    rotated_points = euler_rot(cone_points, phi, theta, psi)

    # Plot setup
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D Cone with Euler Rotation", fontsize=14)

    # Plot rotated cone axis
    ax.plot(
        [0, rotated_axis[0, 0]],
        [0, rotated_axis[1, 0]],
        [0, rotated_axis[2, 0]],
        color="red",
        linewidth=2,
        label="Rotated Cone Axis"
    )

    # Reshape points for wireframe plotting
    X = rotated_points[0].reshape(levels, points_per_circle)
    Y = rotated_points[1].reshape(levels, points_per_circle)
    Z = rotated_points[2].reshape(levels, points_per_circle)

    # Plot cone wireframe
    ax.plot_wireframe(X, Y, Z, color="blue", alpha=0.7, linewidth=0.5)

    # Labels and legend
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    plot_cone_with_rotation()
