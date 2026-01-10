#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
========================================
Monte Carlo Integration of Sine Function
========================================

This script utilizes the Monte Carlo method to estimate the definite integral
of the sine function ($ \sin(x) $) over the interval $[0, \pi]$.
It then visualizes the distribution of these estimates across multiple simulations,
providing insight into the variability and convergence of the Monte Carlo approach.

The analytical solution for the integral of $\sin(x)$ from $0$ to $\pi$ is $2$.

Required libraries:
# pip install numpy matplotlib
"""

# --- Standard Library Imports ---
import sys
from collections.abc import Callable  # For type hinting callable objects

# --- Third-Party Imports ---
import matplotlib.pyplot as plt
import numpy as np


def monte_carlo_integration(
    func: Callable[[np.ndarray], np.ndarray],
    a: float,
    b: float,
    num_samples: int,
) -> float:
    """
    Estimate the definite integral of a single-variable function using the
    Monte Carlo method.

    The method works by averaging the function's values over a large number
    of randomly sampled points within the integration interval and multiplying
    by the width of the interval.

    Parameters:
        func (Callable[[np.ndarray], np.ndarray]): The function to integrate.
            It should accept a NumPy array as input and return a NumPy array.
        a (float): The lower limit of integration.
        b (float): The upper limit of integration.
        num_samples (int): The number of random samples to use for the estimation.
            A larger number of samples generally leads to a more accurate estimate
            but requires more computation.

    Returns:
        float: The estimated integral value.
    """
    # Generate `num_samples` random points uniformly distributed between `a` and `b`.
    x_vals = np.random.uniform(a, b, num_samples)

    # Calculate the sum of the function values at these random points.
    integral_sum = np.sum(func(x_vals))

    # Estimate the integral using the Monte Carlo formula:
    # Integral approx (b - a) * (1/N) * sum(f(x_i))
    integral_estimate = (b - a) / num_samples * integral_sum
    return integral_estimate


def f(x: np.ndarray) -> np.ndarray:
    """
    The function to integrate: f(x) = sin(x).

    This function is designed to work with NumPy arrays, allowing vectorized
    computation of sine values.

    Parameters:
        x (np.ndarray): An array of input values.

    Returns:
        np.ndarray: An array of sine values corresponding to the input `x`.
    """
    return np.sin(x)


def main() -> None:
    """
    Main function to perform Monte Carlo integration, run simulations,
    and plot the results.
    """
    # --- Configuration Parameters ---
    lower_limit: float = 0.0  # Lower limit of integration
    upper_limit: float = np.pi  # Upper limit of integration (pi)
    num_samples_per_estimate: int = 1000  # Number of random samples for each integral estimate
    num_simulations: int = 1000  # Number of times to repeat the Monte Carlo estimation

    # --- Analytical Solution ---
    # The definite integral of sin(x) from 0 to pi is [-cos(x)] from 0 to pi
    # = -cos(pi) - (-cos(0)) = -(-1) - (-1) = 1 + 1 = 2.
    analytical_solution: float = 2.0

    print("--- Monte Carlo Integration of sin(x) ---")
    print(f"Integration interval: [{lower_limit}, {upper_limit} (approx {upper_limit:.4f})]")
    print(f"Analytical solution: {analytical_solution:.6f}")
    print(f"Number of samples per estimate (N): {num_samples_per_estimate}")
    print(f"Number of simulations: {num_simulations}\n")

    try:
        # --- Single Estimate Example ---
        # Perform one Monte Carlo integration to show a single result.
        single_estimate = monte_carlo_integration(
            f, lower_limit, upper_limit, num_samples_per_estimate
        )
        print(f"Single Monte Carlo integral estimate: {single_estimate:.6f}")
        print(f"Deviation from analytical solution: {single_estimate - analytical_solution:.6f}\n")

        # --- Multiple Simulations and Distribution Plot ---
        # Run multiple simulations to observe the distribution of estimates.
        results: list[float] = []
        for sim_idx in range(num_simulations):
            result = monte_carlo_integration(
                f, lower_limit, upper_limit, num_samples_per_estimate
            )
            results.append(result)

        # Convert results list to a NumPy array for easier analysis (e.g., mean, std).
        results_array = np.array(results)

        print(f"Mean of {num_simulations} simulations: {np.mean(results_array):.6f}")
        print(f"Standard deviation of {num_simulations} simulations: {np.std(results_array):.6f}")

        # Plotting the distribution of the results
        plt.figure(figsize=(10, 7))  # Set figure size for better visualization.
        plt.title(
            f"Distribution of Monte Carlo Estimates for $\int_0^\pi \sin(x) dx$\n"
            f"(N={num_samples_per_estimate} samples/estimate, {num_simulations} simulations)",
            fontsize=14
        )
        # Create a histogram of the results.
        plt.hist(results_array, bins=30, edgecolor='black', color='skyblue', density=True,
                 label='Estimated Integral Distribution')
        
        # Add a vertical line for the analytical solution for easy comparison.
        plt.axvline(analytical_solution, color='red', linestyle='--', linewidth=2,
                    label=f'Analytical Solution ({analytical_solution})')

        plt.xlabel("Estimated Integral Value", fontsize=12)
        plt.ylabel("Probability Density", fontsize=12)
        plt.grid(True, linestyle=':', alpha=0.7)
        plt.legend(fontsize=10)
        plt.tight_layout()  # Adjust layout to prevent labels from overlapping.
        plt.show()

    except Exception as e:
        # Catch any unexpected errors during computation or plotting.
        print(f"An error occurred during execution: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Ensure the script is run with Python 3.10 or newer.
    # This is required for adherence to modern syntax and type hinting features.
    if sys.version_info < (3, 10):
        sys.exit("This script requires Python 3.10 or newer to run.")
    main()