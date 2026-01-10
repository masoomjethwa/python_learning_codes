#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-26072025]
# pip install numpy scipy matplotlib

# === Standard Library Imports ===
from __future__ import annotations  # For forward references (Python 3.10+)
from typing import TYPE_CHECKING
import math

# === Third-Party Imports ===
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from scipy.integrate import odeint

# === Constants ===
G: float = 9.8     # Acceleration due to gravity (m/s²)
L1: float = 1.0    # Length of pendulum 1 (m)
L2: float = 1.0    # Length of pendulum 2 (m)
M1: float = 1.0    # Mass of pendulum 1 (kg)
M2: float = 1.0    # Mass of pendulum 2 (kg)

# Time step and simulation duration (can be parameterized)
DT: float = 0.05
T_END: float = 20.0

def compute_derivatives(state: np.ndarray, t: float) -> np.ndarray:
    """
    Compute the time derivatives for the double pendulum system.
    
    Args:
        state: Current state [theta1, omega1, theta2, omega2]
        t: Current time (unused but required by odeint)
    
    Returns:
        Derivatives [omega1, alpha1, omega2, alpha2]
    """
    theta1, omega1, theta2, omega2 = state
    delta = theta2 - theta1

    denom1 = (M1 + M2) * L1 - M2 * L1 * np.cos(delta) ** 2
    denom2 = (L2 / L1) * denom1

    dydx = np.zeros_like(state)
    dydx[0] = omega1
    dydx[1] = (
        M2 * L1 * omega1**2 * np.sin(delta) * np.cos(delta)
        + M2 * G * np.sin(theta2) * np.cos(delta)
        + M2 * L2 * omega2**2 * np.sin(delta)
        - (M1 + M2) * G * np.sin(theta1)
    ) / denom1

    dydx[2] = omega2
    dydx[3] = (
        -M2 * L2 * omega2**2 * np.sin(delta) * np.cos(delta)
        + (M1 + M2) * G * np.sin(theta1) * np.cos(delta)
        - (M1 + M2) * L1 * omega1**2 * np.sin(delta)
        - (M1 + M2) * G * np.sin(theta2)
    ) / denom2

    return dydx

def simulate_double_pendulum(
    initial_state: np.ndarray,
    dt: float,
    t_end: float
) -> tuple[np.ndarray, np.ndarray]:
    """
    Simulate the motion of a double pendulum using numerical integration.

    Args:
        initial_state: Initial [theta1, omega1, theta2, omega2] in radians
        dt: Time step (s)
        t_end: Total simulation time (s)

    Returns:
        Tuple of time array and solution array (theta and omega over time)
    """
    t = np.arange(0.0, t_end, dt)
    solution = odeint(compute_derivatives, initial_state, t)
    return t, solution

def compute_cartesian_coords(y: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Convert angular coordinates to cartesian coordinates.

    Args:
        y: Simulation results with angles over time

    Returns:
        x1, y1, x2, y2: Cartesian positions of pendulums over time
    """
    x1 = L1 * np.sin(y[:, 0])
    y1 = -L1 * np.cos(y[:, 0])

    x2 = L2 * np.sin(y[:, 2]) + x1
    y2 = -L2 * np.cos(y[:, 2]) + y1

    return x1, y1, x2, y2

def create_animation(
    t_vals: np.ndarray,
    x1: np.ndarray,
    y1: np.ndarray,
    x2: np.ndarray,
    y2: np.ndarray
) -> animation.FuncAnimation:
    """
    Create an animation of the double pendulum motion.

    Args:
        t_vals: Array of time steps
        x1, y1, x2, y2: Position arrays of the two pendulum masses

    Returns:
        Matplotlib animation object
    """
    fig, ax = plt.subplots()
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-2.0, 2.0)
    ax.set_aspect('equal')
    ax.grid(True)

    line, = ax.plot([], [], 'o-', lw=2)
    time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)

    def init() -> tuple:
        line.set_data([], [])
        time_text.set_text('')
        return line, time_text

    def animate(i: int) -> tuple:
        # Set pendulum lines and time label
        coords_x = [0, x1[i], x2[i]]
        coords_y = [0, y1[i], y2[i]]
        line.set_data(coords_x, coords_y)
        time_text.set_text(f"time = {t_vals[i]:.1f}s")
        return line, time_text

    return animation.FuncAnimation(
        fig,
        animate,
        frames=len(t_vals),
        interval=25,
        blit=True,
        init_func=init
    )

def main() -> None:
    """
    Main execution block to run the double pendulum simulation and display animation.
    """
    # Initial angles and velocities [θ1, ω1, θ2, ω2]
    theta1_deg = 120.0
    theta2_deg = -10.0
    omega1 = 0.0
    omega2 = 0.0

    # Convert degrees to radians
    initial_state = np.array([
        math.radians(theta1_deg),
        omega1,
        math.radians(theta2_deg),
        omega2
    ])

    # Simulate
    t_vals, results = simulate_double_pendulum(initial_state, DT, T_END)

    # Compute positions
    x1, y1, x2, y2 = compute_cartesian_coords(results)

    # Animate
    ani = create_animation(t_vals, x1, y1, x2, y2)
    plt.show()

if __name__ == "__main__":
    main()
