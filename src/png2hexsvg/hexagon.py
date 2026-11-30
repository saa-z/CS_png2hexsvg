"""Hexagonal grid geometry and color sampling."""

import math
from enum import Enum

import numpy as np


# Hexagonal Grid
class Orientation(Enum):
    """
    the value of the orientation of hexagons is the offset angle in degrees
    """
    FLAT = 0
    POINTY = 30


def hexagon_center(img, size, orientation: Orientation):
    """Compute the centers hexagons covering the picture.

    :param img: opened picture (PIL Image)
    :param size: hexagon size in pixels (distance from center to corner)
    :param orientation: Orientation.FLAT or Orientation.POINTY
    :return: list of hexagon centers [cx, cy]
    """
    w, h = img.size

    # for flat orientation
    dx, dy = 1.5 * size, (3 ** 0.5) * size

    if orientation == Orientation.POINTY:
        dx, dy = dy, dx

    nb_cols = int(w / dx)
    nb_rows = int(h / dy)
    if nb_cols == 0 or nb_rows == 0:
        raise ValueError(f"Hexagon size {size} too big for a {w}x{h} picture")
    hexagon_centers = []
    for row in range(nb_rows):
        for col in range(nb_cols):
            cx, cy = col * dx, row * dy
            if orientation == Orientation.FLAT and col % 2 == 1:
                cy += dy / 2  # flat orientation: odd columns shifted down
            if orientation == Orientation.POINTY and row % 2 == 1:
                cx += dx / 2  # pointy orientation : odd rows shifted right
            hexagon_centers.append([int(cx), int(cy)])
    return hexagon_centers


def hexagon_corners(center, size, orientation: Orientation):
    """Compute the 6 corners of a flat-top hexagon.

    :param center: coordinates [cx, cy] of the hexagon center
    :param size: hexagon size in pixels (distance from center to corner)
    :param orientation: orientation of hexagon
    :return: list of the 6 corners (x, y)
    """
    corners = []
    offset = orientation.value

    for i in range(6):
        angle = math.radians(60 * i + offset)
        x = center[0] + size * math.cos(angle)
        y = center[1] + size * math.sin(angle)
        corners.append((x, y))
    return corners


def in_hexagon(center, size, orientation: Orientation):
    """List the pixels inside a hexagon.

        :param center: coordinates [cx, cy] of the hexagon center
        :param size: hexagon size (distance from center to corner)
        :param orientation: orientation of hexagon
        :return: list of the pixels (x, y) inside the hexagon
        """
    cx, cy = center
    half_height = math.sqrt(3) / 2 * size  # distance from the center to a flat side

    pixels = []
    # Loop the circumscribing square pixels (square of size size)
    for x in range(int(cx - size), int(cx + size) + 1):
        for y in range(int(cy - size), int(cy + size) + 1):

            # The hexagon is symmetric, so we only look at the distance to the center,
            # as if every pixel is in the top-right quarter
            dx, dy = abs(x - cx), abs(y - cy)

            # Pointy is like flat but rotated 90°
            if orientation == Orientation.POINTY:
                dx, dy = dy, dx

            # Rule 1: between the two flat sides
            rule_1 = dy <= half_height

            # Rule 2: inside the oblique edge
            rule_2 = math.sqrt(3) * dx + dy <= math.sqrt(3) * size

            if rule_1 and rule_2:
                pixels.append((x, y))
    return pixels


def average_color_hexagon(img, center, size, orientation: Orientation):
    RGB = []
    for (x, y) in in_hexagon(center, size, orientation):
        RGB.append(img.getpixel((x, y)))
    return np.mean(RGB, axis=0).astype(int)
