#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

"""
3D Cone with Euler Rotation.

Visualizes a wireframe cone in 3D space, rotated using Euler angles.
"""

# Standard library imports
from __future__ import annotations

# Third-party imports
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (needed for 3D plotting)

# No local imports


def euler_rotate(XYZ: np.ndarray, phi: float, theta: float, psi: float) -> np.ndarray:
    """
    Rotate a set of 3D points using Euler angles (Tait-Bryan convention).

    Args:
        XYZ (np.ndarray): Array of shape (3, N) with 3D points.
        phi (float): Rotation angle around X-axis (roll).
        theta (float): Rotation angle around Y-axis (pitch).
        psi (float): Rotation angle around Z-axis (yaw).

    Returns:
        np.ndarray: Rotated 3D points of shape (3, N).
    """
    # Rotation matrix constructed from Euler angles
    rotation_matrix = np.array([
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
    return rotation_matrix @ XYZ


def build_cone(radius: float, height: float, levels: int, u_steps: int) -> np.ndarray:
    """
    Generate 3D coordinates of a cone along the Z-axis.

    Args:
        radius (float): Base radius of the cone.
        height (float): Height of the cone.
        levels (int): Number of height levels (circular slices).
        u_steps (int): Number of points per circular slice.

    Returns:
        np.ndarray: Coordinates array of shape (3, levels * u_steps).
    """
    u = np.linspace(0, 2 * np.pi, u_steps)
    h_values = np.linspace(0, 1, levels)  # Normalized height steps

    # Create mesh coordinates for each circular level of the cone
    x = np.hstack([(radius * (1 - h)) * np.cos(u) for h in h_values])
    y = np.hstack([(radius * (1 - h)) * np.sin(u) for h in h_values])
    z = np.hstack([np.full_like(u, h * height) for h in h_values])

    return np.vstack([x, y, z])


def main() -> None:
    """Main function to create, rotate, and plot the 3D cone."""
    # Cone parameters
    radius: float = 1.0
    height: float = 5.0
    levels: int = 10
    u_steps: int = 50

    # Euler angles in radians (phi: roll, theta: pitch, psi: yaw)
    phi, theta, psi = 0.5, 0.25, 0.0

    # Cone central axis vector (before rotation)
    axis_vector = np.array([[0.0], [0.0], [height]])
    rotated_axis = euler_rotate(axis_vector, phi, theta, psi)

    # Generate cone mesh and apply rotation
    cone_mesh = build_cone(radius, height, levels, u_steps)
    rotated_cone = euler_rotate(cone_mesh, phi, theta, psi)

    # Generate base circle of the cone and rotate
    u = np.linspace(0, 2 * np.pi, u_steps)
    base_circle = np.vstack([
        radius * np.cos(u),
        radius * np.sin(u),
        np.full_like(u, height),
    ])
    rotated_base = euler_rotate(base_circle, phi, theta, psi)

    # Plot setup
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    ax.set_title("3D Rotated Cone")

    # Plot the rotated cone axis line
    ax.plot(
        [0, rotated_axis[0, 0]],
        [0, rotated_axis[1, 0]],
        [0, rotated_axis[2, 0]],
        color="red",
        label="Axis",
    )

    # Plot the wireframe cone surface
    ax.plot_wireframe(
        rotated_cone[0].reshape(levels, u_steps),
        rotated_cone[1].reshape(levels, u_steps),
        rotated_cone[2].reshape(levels, u_steps),
        rstride=1,
        cstride=1,
        color="blue",
        alpha=0.6,
    )

    # Plot the base circle of the cone
    ax.plot(
        rotated_base[0],
        rotated_base[1],
        rotated_base[2],
        color="black",
        linestyle="--",
        label="Base",
    )

    ax.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
