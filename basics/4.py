#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install numpy matplotlib

"""
3D Surface Plot Example with Animation Placeholder

Demonstrates creating a 3D surface plot using matplotlib and numpy.
Includes setup for z-axis formatting and colorbar.
Animation section is left as a placeholder for user-defined function.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import LinearLocator, FormatStrFormatter

def plot_3d_surface() -> None:
    """Create and display a 3D surface plot of a sine function over a grid."""
    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    # Create grid coordinates
    x = np.arange(-5, 5, 0.25)
    y = np.arange(-5, 5, 0.25)
    X, Y = np.meshgrid(x, y)

    # Compute radius and Z values for surface
    R = np.sqrt(X**2 + Y**2)
    Z = np.sin(R)

    # Plot surface with coolwarm colormap, no edge lines, no antialiasing
    surf = ax.plot_surface(
        X, Y, Z,
        rstride=1,
        cstride=1,
        cmap=cm.coolwarm,
        linewidth=0,
        antialiased=False,
    )

    # Set z-axis limits (note reversed order to flip axis)
    ax.set_zlim(1.01, -1.01)

    # Configure z-axis ticks and formatting
    ax.zaxis.set_major_locator(LinearLocator(10))
    ax.zaxis.set_major_formatter(FormatStrFormatter("%.02f"))

    # Add colorbar with shrink and aspect ratio
    fig.colorbar(surf, shrink=0.5, aspect=5)

    # Placeholder for animation code:
    # The following is commented out because variables `n`, `FUNCTION`, `p`, `t`, and `animation` are undefined.
    #
    # Z_vals = []
    # img_frames = []
    # for i in range(n):
    #     Z_vals.append(FUNCTION(p, r, t[i])[2])
    #     img_frames.append([plt.imshow(Z_vals[i])])
    #
    # ani = animation.ArtistAnimation(fig, img_frames, interval=20, blit=True, repeat_delay=0)

    plt.show()

if __name__ == "__main__":
    plot_3d_surface()
