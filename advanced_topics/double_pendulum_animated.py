#!/usr/bin/env python3

# @author: mp10
# @coding assistant: TGC-2025-07-25

"""
This script simulates and animates the motion of a double pendulum.
It numerically integrates the equations of motion using `scipy.integrate.odeint`
and visualizes the pendulum's movement using Matplotlib's animation capabilities.
"""

# Standard library imports
import logging
from typing import Final, NoReturn, Tuple

# Third-party imports
# pip install numpy scipy matplotlib
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as integrate # For numerical integration of ODEs

# Configure logging for informative output and potential debugging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- Physical Constants for the Double Pendulum System ---
G: Final[float] = 9.8  # Acceleration due to gravity (m/s^2)
L1: Final[float] = 1.0  # Length of pendulum 1 (m)
L2: Final[float] = 1.0  # Length of pendulum 2 (m)
M1: Final[float] = 1.0  # Mass of pendulum 1 (kg)
M2: Final[float] = 1.0  # Mass of pendulum 2 (kg)

# --- Animation Constants ---
ANIMATION_INTERVAL_MS: Final[int] = 25 # Delay between frames in milliseconds
AXES_LIMIT: Final[float] = 2.0 # +/- limit for x and y axes for plot bounds


def derivs(state: np.ndarray, t: float) -> np.ndarray:
    """
    Calculates the derivatives of the double pendulum system's state variables.
    These are the first-order ordinary differential equations (ODEs) that describe
    the pendulum's motion, derived from Lagrangian mechanics or Newton's laws.

    The state vector is `[theta1, omega1, theta2, omega2]`, where:
    - `theta1` is the angle of the first pendulum with the vertical.
    - `omega1` is the angular velocity of the first pendulum.
    - `theta2` is the angle of the second pendulum relative to the vertical.
    - `omega2` is the angular velocity of the second pendulum.

    Args:
        state (np.ndarray): The current state of the system, a 1D NumPy array
                            `[theta1, omega1, theta2, omega2]`.
        t (float): The current time (unused in the derivatives themselves for this system,
                   but required by `odeint` signature).

    Returns:
        np.ndarray: A 1D NumPy array representing the derivatives of the state,
                    `[d(theta1)/dt, d(omega1)/dt, d(theta2)/dt, d(omega2)/dt]`.
    """
    # Extract state variables for clarity
    theta1, omega1, theta2, omega2 = state

    # Initialize the array for derivatives
    dydx = np.zeros_like(state)
    dydx[0] = omega1 # d(theta1)/dt = omega1

    # Calculate angle difference
    delta = theta2 - theta1
    sin_delta = np.sin(delta)
    cos_delta = np.cos(delta)

    # Denominator term common to both angular accelerations
    denominator_common = (M1 + M2) * L1 - M2 * L1 * cos_delta**2

    # Calculate d(omega1)/dt (angular acceleration of pendulum 1)
    # Handle potential division by zero if denominator_common is zero or very small.
    # In a real physical system, this denominator represents inertia and should not be zero
    # unless system parameters are pathological. For numerical stability:
    if np.isclose(denominator_common, 0.0):
        logging.warning("Denominator1 is zero or near zero, leading to potential singularity in d(omega1)/dt.")
        dydx[1] = 0.0 # Or np.nan, depending on desired behavior
    else:
        dydx[1] = (
            M2 * L1 * omega1**2 * sin_delta * cos_delta
            + M2 * G * np.sin(theta2) * cos_delta
            + M2 * L2 * omega2**2 * sin_delta
            - (M1 + M2) * G * np.sin(theta1)
        ) / denominator_common

    dydx[2] = omega2 # d(theta2)/dt = omega2

    # Denominator term for angular acceleration of pendulum 2
    denominator2 = (L2 / L1) * denominator_common
    
    # Calculate d(omega2)/dt (angular acceleration of pendulum 2)
    # Handle potential division by zero.
    if np.isclose(denominator2, 0.0):
        logging.warning("Denominator2 is zero or near zero, leading to potential singularity in d(omega2)/dt.")
        dydx[3] = 0.0 # Or np.nan
    else:
        dydx[3] = (
            -M2 * L2 * omega2**2 * sin_delta * cos_delta
            + (M1 + M2) * G * np.sin(theta1) * cos_delta
            - (M1 + M2) * L1 * omega1**2 * sin_delta
            - (M1 + M2) * G * np.sin(theta2)
        ) / denominator2

    return dydx


def simulate_pendulum(dt: float, t_end: float, initial_state: np.ndarray) -> np.ndarray:
    """
    Simulates the motion of a double pendulum using numerical integration.
    It solves the system of ordinary differential equations defined by `derivs`.

    Args:
        dt (float): The time step for the numerical integration. Smaller `dt` leads
                    to higher accuracy but longer computation time.
        t_end (float): The total simulation duration in seconds.
        initial_state (np.ndarray): The initial state of the system, a 1D NumPy array
                                    `[initial_theta1, initial_omega1, initial_theta2, initial_omega2]`.

    Returns:
        np.ndarray: A 2D NumPy array where each row is the state of the pendulum
                    `[theta1, omega1, theta2, omega2]` at a specific time point.
    """
    logging.info(f"Simulating double pendulum from t=0 to {t_end}s with dt={dt}s.")
    # Create the time array for which to solve the ODEs
    t_points = np.arange(0.0, t_end, dt)
    
    # Use `scipy.integrate.odeint` to numerically integrate the system of ODEs.
    # It takes the derivative function, initial state, and time points.
    solution = integrate.odeint(derivs, initial_state, t_points)
    logging.info(f"Simulation complete. Generated {len(solution)} time steps.")
    return solution


def calculate_positions(solution_y: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Calculates the Cartesian (x, y) coordinates of the two pendulum bobs
    from the simulated angular positions.

    Args:
        solution_y (np.ndarray): The simulation results, a 2D NumPy array where
                                 `solution_y[:, 0]` is `theta1` and `solution_y[:, 2]` is `theta2`.

    Returns:
        Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
            A tuple containing four 1D NumPy arrays:
            - x1: X-coordinates of the first pendulum bob.
            - y1: Y-coordinates of the first pendulum bob.
            - x2: X-coordinates of the second pendulum bob.
            - y2: Y-coordinates of the second pendulum bob.
    """
    logging.info("Calculating Cartesian positions of pendulum bobs.")
    # Extract angular positions (theta1 and theta2) from the solution
    theta1_values = solution_y[:, 0]
    theta2_values = solution_y[:, 2]

    # Calculate position of the first bob (relative to origin (0,0))
    x1 = L1 * np.sin(theta1_values)
    y1 = -L1 * np.cos(theta1_values) # Y-axis usually points up, so -cos for downward pendulums

    # Calculate position of the second bob (relative to the first bob's position)
    x2 = L2 * np.sin(theta2_values) + x1
    y2 = -L2 * np.cos(theta2_values) + y1

    return x1, y1, x2, y2


def setup_animation(x1: np.ndarray, y1: np.ndarray, x2: np.ndarray, y2: np.ndarray, dt: float) -> animation.FuncAnimation:
    """
    Sets up and configures the Matplotlib animation for the double pendulum.

    Args:
        x1 (np.ndarray): X-coordinates of the first pendulum bob over time.
        y1 (np.ndarray): Y-coordinates of the first pendulum bob over time.
        x2 (np.ndarray): X-coordinates of the second pendulum bob over time.
        y2 (np.ndarray): Y-coordinates of the second pendulum bob over time.
        dt (float): Time step used in the simulation, for displaying current time.

    Returns:
        animation.FuncAnimation: The Matplotlib `FuncAnimation` object, which
                                 manages the animation playback.
    """
    logging.info("Setting up animation for double pendulum.")
    fig: plt.Figure = plt.figure(figsize=(7, 7)) # Adjust figure size for square aspect
    ax: plt.Axes = fig.add_subplot(111, autoscale_on=False, xlim=(-AXES_LIMIT, AXES_LIMIT), ylim=(-AXES_LIMIT, AXES_LIMIT))
    ax.set_aspect('equal') # Ensure equal scaling on x and y axes for correct visualization
    ax.grid(True)

    # Initialize the line object that will be updated in each animation frame.
    # It represents the pendulum arms and bobs. 'o-' plots points with a line connecting them.
    line, = ax.plot([], [], 'o-', lw=2)

    # Text object to display the elapsed time in the animation.
    time_template = 'Time = %.1fs'
    time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes) # Positioned in normalized axes coordinates

    def init_animation() -> Tuple[plt.Artist, ...]:
        """
        Initialization function for the animation.
        Sets the data to empty, effectively clearing the plot for the first frame.
        Required by `FuncAnimation` when `blit=True`.
        """
        line.set_data([], [])
        time_text.set_text('')
        return line, time_text

    def animate_frame(i: int) -> Tuple[plt.Artist, ...]:
        """
        Animation function called for each frame.
        Updates the data for the pendulum line and the time text.

        Args:
            i (int): The current frame index (provided by `FuncAnimation`).

        Returns:
            Tuple[plt.Artist, ...]: A tuple of the artists that have been modified,
                                    required for `blit=True` optimization.
        """
        # Define the x and y coordinates for the pendulum system for the current frame `i`.
        # [0, x1[i], x2[i]] represents: origin, first bob, second bob.
        current_x_coords = [0, x1[i], x2[i]]
        current_y_coords = [0, y1[i], y2[i]]

        line.set_data(current_x_coords, current_y_coords) # Update the line's data
        time_text.set_text(time_template % (i * dt)) # Update the time display
        return line, time_text

    # Create the `FuncAnimation` object.
    # `frames`: The sequence of values to pass to `animate_frame`. Here, `np.arange(1, len(solution))`
    #           provides indices for each time step.
    # `interval`: Delay between frames in milliseconds.
    # `blit=True`: Optimizes rendering by only redrawing the parts of the plot that have changed.
    # `init_func`: The function called once to initialize the background of the plot.
    ani = animation.FuncAnimation(
        fig=fig,
        func=animate_frame,
        frames=np.arange(0, len(y)), # Use all frames from 0 to len(y)-1
        interval=ANIMATION_INTERVAL_MS,
        blit=True,
        init_func=init_animation
    )
    logging.info(f"Animation setup complete with {len(y)} frames.")
    return ani


def main() -> NoReturn:
    """
    Main function to execute the double pendulum simulation and animation.
    It defines initial conditions, performs the simulation, calculates positions,
    and sets up and displays the Matplotlib animation.
    """
    logging.info("Starting double pendulum simulation script.")

    # --- Initial Conditions ---
    # Define initial angles in degrees and convert to radians.
    initial_angle1_deg: float = 120.0
    initial_omega1: float = 0.0  # Initial angular velocity of pendulum 1
    initial_angle2_deg: float = -10.0
    initial_omega2: float = 0.0  # Initial angular velocity of pendulum 2

    # Convert initial angles from degrees to radians, as the `derivs` function
    # (and `np.sin`, `np.cos`) expects angles in radians.
    radians_per_degree: Final[float] = np.pi / 180.0
    initial_state_rad = np.array([
        initial_angle1_deg * radians_per_degree,
        initial_omega1,
        initial_angle2_deg * radians_per_degree,
        initial_omega2
    ])
    logging.info(f"Initial state (radians): {initial_state_rad}")

    # --- Simulation Parameters ---
    time_step: float = 0.05
    simulation_end_time: float = 20.0
    logging.info(f"Simulation parameters: dt={time_step}s, T_end={simulation_end_time}s.")

    # --- Run Simulation ---
    # Simulate the double pendulum motion, getting the state (angles, angular velocities) over time.
    simulation_results_y = simulate_pendulum(time_step, simulation_end_time, initial_state_rad)

    # --- Calculate Positions ---
    # Convert the angular simulation results into Cartesian (x, y) positions for plotting.
    x1_coords, y1_coords, x2_coords, y2_coords = calculate_positions(simulation_results_y)

    # --- Setup and Display Animation ---
    # Set up the animation, passing the calculated positions and time step.
    double_pendulum_animation = setup_animation(x1_coords, y1_coords, x2_coords, y2_coords, time_step)

    # Display the animation. This call blocks script execution until the plot window is closed.
    logging.info("Animation generated. Displaying figure. Close window to exit.")
    plt.show()
    logging.info("Double pendulum simulation and animation finished.")


if __name__ == "__main__":
    main()