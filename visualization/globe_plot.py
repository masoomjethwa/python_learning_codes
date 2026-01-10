#!/usr/bin/env python3
# @author: mp10
# @coding assistant: TGC-6-2025-07-24

"""
This script provides a graphical user interface (GUI) tool to extract
numerical data points from an XY graph displayed in an image.
The user interacts with the displayed image by clicking points to define
the origin, X-axis reference, Y-axis reference, and then the data points
themselves. The extracted data is then copied to the system clipboard.

Key Changes from Original Python 2 Code:
- Migrated from `urlparse` to `urllib.parse`.
- Replaced `pygtk`, `gtk`, and `tkSimpleDialog` with standard `tkinter`
  for GUI elements (simple dialogs) and `Pillow` for image processing.
- Removed direct clipboard image reading due to complex, platform-specific
  implementations in Python 3 without heavy GUI frameworks (like PyQt/PyGObject).
  The primary input is now an image file path.
- Updated `print` statements to Python 3 function calls.
- Used f-strings for better string formatting.
- Added type hints and docstrings for improved readability and maintainability.
- Added explicit figure closing.

Required Libraries:
- matplotlib: `pip install matplotlib`
- numpy: `pip install numpy`
- Pillow: `pip install Pillow`
- pyperclip: `pip install pyperclip` (for clipboard text operations)
- tkinter: Usually built-in with Python installations (requires `python-tk` on some Linux distros)
"""

import os
import numpy as np
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import simpledialog, messagebox
from urllib.parse import urlparse  # For parsing URIs if they appear
import pyperclip  # For cross-platform clipboard operations (text only)
from PIL import Image  # For image handling
from typing import List, Tuple, Optional


def tellme(message: str) -> None:
    """
    Prints a message to the console and displays it as the plot title temporarily.

    Args:
        message: The string message to display.
    """
    print(message)
    plt.title(message, fontsize=16)
    plt.draw()
    plt.gcf().canvas.flush_events()  # Ensure title updates immediately


def pic2data(image_filepath: str, straight: bool = True) -> List[Tuple[float, float]]:
    """
    GUI to get data from an XY graph image.

    Args:
        image_filepath: The path to the image file containing the graph.
        straight: If True, forces X-axis reference to have the same Y as origin
                  and Y-axis reference to have the same X as origin, assuming orthogonal axes.

    Returns:
        A list of (x, y) tuples representing the extracted data points
        in the user-defined coordinate system.
    """
    print("--- Starting Graph Data Extraction Tool ---")

    # Initialize Tkinter for dialogs
    root = tk.Tk()
    root.withdraw()  # Prevent the Tkinter root window from appearing

    def ask_value(prompt: str, initial_value: float) -> Optional[float]:
        """Helper to get a float value using a Tkinter dialog."""
        return simpledialog.askfloat("Input Value", prompt, parent=root, initialvalue=initial_value)

    # Load Image
    if not os.path.exists(image_filepath):
        messagebox.showerror("File Error", f"Image file not found: {image_filepath}")
        print(f"Error: Image file not found: {image_filepath}")
        root.destroy()
        return []

    try:
        image = mpimg.imread(image_filepath)
        origin_imshow = 'lower'
    except Exception as e:
        messagebox.showerror("Image Error", f"Could not read image file: {e}")
        print(f"Error: Could not read image file '{image_filepath}': {e}")
        root.destroy()
        return []

    # Display Image
    plt.ion()  # Turn on interactive mode for real-time plot updates
    fig, ax = plt.subplots(1, figsize=(10, 8))
    imgplot = ax.imshow(image, origin=origin_imshow)
    ax.set_title(f"Loading: {os.path.basename(image_filepath)}", fontsize=16)
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(0.1)  # Small pause to ensure initial draw

    # Prompt for Axis References
    def prompt_point(text: Optional[str] = None) -> np.ndarray:
        """Helper to get a single point from user click."""
        if text:
            tellme(text)
        points = plt.ginput(1, timeout=-1, show_clicks=True)
        if not points:
            raise InterruptedError("User cancelled point selection.")
        return np.array(points[0])

    try:
        origin_px = prompt_point('1/4: Place the graph origin (e.g., (0,0) point)')
        origin_val_x = ask_value('Enter X value for origin (e.g., 0.0)', 0.0)
        origin_val_y = ask_value('Enter Y value for origin (e.g., 0.0)', 0.0)
        if origin_val_x is None or origin_val_y is None: raise InterruptedError()
        origin_value = (origin_val_x, origin_val_y)

        Xref_px = prompt_point('2/4: Place a point on the X-axis (e.g., (1.0,0) point)')
        Xref_val = ask_value('Enter X value for X-axis reference (e.g., 1.0)', 1.0)
        if Xref_val is None: raise InterruptedError()

        Yref_px = prompt_point('3/4: Place a point on the Y-axis (e.g., (0,1.0) point)')
        Yref_val = ask_value('Enter Y value for Y-axis reference (e.g., 1.0)', 1.0)
        if Yref_val is None: raise InterruptedError()

    except InterruptedError:
        messagebox.showinfo("Cancelled", "Graph data extraction cancelled by user.")
        print("Graph data extraction cancelled by user.")
        plt.ioff()
        plt.close(fig)
        root.destroy()
        return []

    # Apply 'straight' constraint for orthogonal axes
    if straight:
        Xref_px[1] = origin_px[1]  # Align X-ref to same Y as origin
        Yref_px[0] = origin_px[0]  # Align Y-ref to same X as origin

    # Prompt for Data Points
    tellme("4/4: Select your data points. Press Enter/Middle-click to finish.")
    print("\n--- Instructions for selecting data points ---")
    print("  - Left-click or press 's' to select a point.")
    print("  - Right-click or press 'd' to deselect the last point.")
    print("  - Middle-click or press 'Enter' to confirm and finish selection.")

    selected_points_px = []
    try:
        selected_points_px = plt.ginput(-1, timeout=-1, show_clicks=True)
        if not selected_points_px:
            messagebox.showinfo("No Points", "No data points were selected.")
            print("No data points were selected.")
            plt.ioff()
            plt.close(fig)
            root.destroy()
            return []
    except InterruptedError:
        messagebox.showinfo("Cancelled", "Data point selection cancelled.")
        print("Data point selection cancelled.")
        plt.ioff()
        plt.close(fig)
        root.destroy()
        return []

    # Compute the coordinates of the points in the user-defined system
    OXref_vec_px = Xref_px - origin_px
    OYref_vec_px = Yref_px - origin_px

    # Calculate scale factors for X and Y axes
    x_px_len = np.linalg.norm(OXref_vec_px)
    y_px_len = np.linalg.norm(OYref_vec_px)

    if x_px_len == 0 or Xref_val - origin_value[0] == 0:
        messagebox.showerror("Error", "X-axis reference point invalid. Cannot calculate X scale.")
        print("Error: X-axis reference point invalid. Cannot calculate X scale.")
        plt.ioff()
        plt.close(fig)
        root.destroy()
        return []
    if y_px_len == 0 or Yref_val - origin_value[1] == 0:
        messagebox.showerror("Error", "Y-axis reference point invalid. Cannot calculate Y scale.")
        print("Error: Y-axis reference point invalid. Cannot calculate Y scale.")
        plt.ioff()
        plt.close(fig)
        root.destroy()
        return []

    x_scale = (Xref_val - origin_value[0]) / x_px_len
    y_scale = (Yref_val - origin_value[1]) / y_px_len

    ux_px = OXref_vec_px / x_px_len
    uy_px = OYref_vec_px / y_px_len

    result = []
    for pt_px in selected_points_px:
        OP_vec_px = np.array(pt_px) - origin_px
        x_coord = ux_px.dot(OP_vec_px) * x_scale + origin_value[0]
        y_coord = uy_px.dot(OP_vec_px) * y_scale + origin_value[1]
        result.append((x_coord, y_coord))

    # Copy result to clipboard
    result_str = '[\n' + '\n'.join([f"  {p}" for p in result]) + '\n]'
    pyperclip.copy(result_str)
    print("\n--- Extracted Data Points ---")
    print("Copied to clipboard (formatted as Python list):")
    print(result_str)
    messagebox.showinfo("Success", "Data points extracted and copied to clipboard!")

    # Cleanup
    plt.ioff()  # Turn off interactive mode
    plt.close(fig)  # Close the Matplotlib figure
    root.destroy()  # Close the hidden Tkinter root window
    print("--- Tool Finished ---")

    return result


def create_dummy_image(filename: str = "dummy_graph.png") -> None:
    """Creates a simple dummy image file for demonstration."""
    if not os.path.exists(filename):
        print(f"Creating dummy image '{filename}' for demonstration...")
        try:
            # Create a simple Matplotlib plot
            plt.figure(figsize=(6, 4))
            x_vals = np.linspace(0, 10, 100)
            plt.plot(x_vals, x_vals**2, label='y = x^2')
            plt.plot(x_vals, 5 * x_vals, label='y = 5x')
            plt.xlabel("X-Axis Label")
            plt.ylabel("Y-Axis Label")
            plt.title("Sample Graph for Data Extraction")
            plt.grid(True)
            plt.legend()
            plt.savefig(filename, dpi=150)  # Save as PNG
            plt.close()  # Close the figure to free memory
            print(f"Dummy image '{filename}' created.")
        except Exception as e:
            print(f"Failed to create dummy image: {e}")
            print("Please ensure Matplotlib is correctly installed.")
    else:
        print(f"Dummy image '{filename}' already exists.")


def main() -> None:
    """Main function to run the graph data extraction tool demonstration."""
    dummy_image_path = "dummy_graph.png"
    create_dummy_image(dummy_image_path)

    try:
        extracted_data = pic2data(dummy_image_path, straight=True)
        if extracted_data:
            print("\nExtracted Data (returned by function):")
            for p in extracted_data:
                print(f"  {p}")
    except Exception as e:
        print(f"An error occurred during data extraction: {e}")


if __name__ == "__main__":
    main()
