#!/usr/bin/env python3
# @author: mp10
# @coding assistant: [TGC-25072025]
# pip install pygame numpy

"""
ProjectionViewer: A 3D wireframe viewer using Pygame.

Refactored for Python 3.10+, adhering to PEP 8 and PEP 695 standards.
"""

from __future__ import annotations

import pygame
import numpy as np
from typing import Callable, Dict, Tuple

import wireframe4 as wf  # User-defined module for Wireframe objects


# Type alias for key handler functions
KeyFunction = Callable[[ProjectionViewer], None]

# Mapping Pygame key constants to corresponding wireframe transformation lambdas
KEY_TO_FUNCTION: Dict[int, KeyFunction] = {
    pygame.K_LEFT: lambda viewer: viewer.translate_all('x', -10),
    pygame.K_RIGHT: lambda viewer: viewer.translate_all('x', 10),
    pygame.K_DOWN: lambda viewer: viewer.translate_all('y', 10),
    pygame.K_UP: lambda viewer: viewer.translate_all('y', -10),
    pygame.K_EQUALS: lambda viewer: viewer.scale_all(1.25),
    pygame.K_MINUS: lambda viewer: viewer.scale_all(0.8),
    pygame.K_q: lambda viewer: viewer.rotate_all('X', 0.1),
    pygame.K_w: lambda viewer: viewer.rotate_all('X', -0.1),
    pygame.K_a: lambda viewer: viewer.rotate_all('Y', 0.1),
    pygame.K_s: lambda viewer: viewer.rotate_all('Y', -0.1),
    pygame.K_z: lambda viewer: viewer.rotate_all('Z', 0.1),
    pygame.K_x: lambda viewer: viewer.rotate_all('Z', -0.1),
}


class ProjectionViewer:
    """Class for displaying and manipulating 3D wireframe objects in a Pygame window."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Wireframe Display")

        # Background color: dark blue
        self.background_color: Tuple[int, int, int] = (10, 10, 50)

        # Dictionary of wireframes keyed by name
        self.wireframes: dict[str, wf.Wireframe] = {}

        # Display flags
        self.display_nodes = True
        self.display_edges = True

        # Visual styles
        self.node_color: Tuple[int, int, int] = (255, 255, 255)
        self.edge_color: Tuple[int, int, int] = (200, 200, 200)
        self.node_radius = 4

    def add_wireframe(self, name: str, wireframe: wf.Wireframe) -> None:
        """Add a wireframe object to the viewer under a given name."""
        self.wireframes[name] = wireframe

    def run(self) -> None:
        """Main event loop running the Pygame window and handling input."""
        running = True
        clock = pygame.time.Clock()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key in KEY_TO_FUNCTION:
                    KEY_TO_FUNCTION[event.key](self)

            self.display()
            pygame.display.flip()
            clock.tick(60)  # Limit FPS to 60

    def display(self) -> None:
        """Render all wireframes to the screen."""
        self.screen.fill(self.background_color)

        for wireframe in self.wireframes.values():
            if self.display_edges:
                for n1, n2 in wireframe.edges:
                    pygame.draw.aaline(
                        self.screen,
                        self.edge_color,
                        wireframe.nodes[n1][:2],
                        wireframe.nodes[n2][:2],
                        1,
                    )
            if self.display_nodes:
                for node in wireframe.nodes:
                    pygame.draw.circle(
                        self.screen,
                        self.node_color,
                        (int(node[0]), int(node[1])),
                        self.node_radius,
                    )

    def translate_all(self, axis: str, distance: float) -> None:
        """Translate all wireframes along the specified axis by a given distance."""
        for wireframe in self.wireframes.values():
            wireframe.translate(axis, distance)

    def scale_all(self, scale_factor: float) -> None:
        """Scale all wireframes relative to the screen center by scale_factor."""
        center = (self.width / 2, self.height / 2)
        for wireframe in self.wireframes.values():
            wireframe.scale(center, scale_factor)

    def rotate_all(self, axis: str, theta: float) -> None:
        """Rotate all wireframes about their center along a given axis by theta radians."""
        method_name = f"rotate{axis.upper()}"
        for wireframe in self.wireframes.values():
            center = wireframe.findCentre()
            rotate_method = getattr(wireframe, method_name, None)
            if callable(rotate_method):
                rotate_method(center, theta)
            else:
                raise AttributeError(f"Wireframe object has no method '{method_name}'")


def main() -> None:
    """Initialize Pygame, create a cube wireframe, and launch the ProjectionViewer."""
    pygame.init()

    viewer = ProjectionViewer(400, 300)

    # Cube vertices: corners of a cube with given coordinates
    cube_nodes = [(x, y, z) for x in (50, 250) for y in (50, 250) for z in (50, 250)]
    cube = wf.Wireframe()
    cube.addNodes(np.array(cube_nodes))

    # Cube edges: connect vertices logically
    cube.addEdges(
        [(n, n + 4) for n in range(4)]          # edges along x-axis
        + [(n, n + 1) for n in range(0, 8, 2)]  # edges along y-axis
        + [(n, n + 2) for n in (0, 1, 4, 5)]   # edges along z-axis
    )

    viewer.add_wireframe("cube", cube)
    viewer.run()
    pygame.quit()


if __name__ == "__main__":
    main()
