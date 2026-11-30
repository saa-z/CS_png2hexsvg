"""png2hexsvg: convert a PNG picture into a scalable SVG made of hexagons."""

from png2hexsvg.hexagon import (
    Orientation,
    average_color_hexagon,
    hexagon_center,
    hexagon_corners,
    in_hexagon,
)
from png2hexsvg.image import load_image
from png2hexsvg.svg import build_svg, svg_figure, svg_hexagons, write_svg

__all__ = [
    "Orientation",
    "average_color_hexagon",
    "build_svg",
    "hexagon_center",
    "hexagon_corners",
    "in_hexagon",
    "load_image",
    "svg_figure",
    "svg_hexagons",
    "write_svg",
]
__version__ = "0.1.1"