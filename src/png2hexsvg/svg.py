"""Build and write the SVG picture."""

from png2hexsvg.hexagon import (
    Orientation,
    average_color_hexagon,
    hexagon_center,
    hexagon_corners,
)


def svg_figure(corners, color):
    points = " ".join(f"{x:.1f},{y:.1f}" for (x, y) in corners)
    r, g, b = color
    return f'<polygon points="{points}" fill="rgb({r},{g},{b})" />'


def svg_hexagons(img, size, orientation: Orientation):
    svg = ""
    for (cx, cy) in hexagon_center(img, size, orientation):
        color = average_color_hexagon(img, [cx, cy], size, orientation)
        if color is not None:
            svg += svg_figure(hexagon_corners([cx, cy], size, orientation), color) + "\n"
    return svg


def build_svg(img, size, orientation: Orientation):
    w, h = img.size
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}">\n')
    svg += svg_hexagons(img, size, orientation)
    svg += "</svg>\n"
    return svg


def write_svg(img, size, filename, orientation: Orientation):
    if not str(filename).endswith(".svg"):
        raise ValueError("Output file must have a .svg extension")
    with open(filename, "w") as f:
        f.write(build_svg(img, size, orientation))
