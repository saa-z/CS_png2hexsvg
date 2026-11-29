# src/png2hexsvg/cli.py
"""Command-line interface for png2hexsvg."""

import argparse

from png2hexsvg import Orientation, load_image, write_svg


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="png2hexsvg",
        description="Convert a PNG picture into a scalable SVG made of hexagons.",
    )
    parser.add_argument("input", help="The PNG picture to convert.")
    parser.add_argument("output", help="The SVG file to write.")
    parser.add_argument("--size", type=int, default=10, help="Hexagon size in pixels.")
    parser.add_argument(
        "--orientation",
        type=int,
        default=0,
        choices=[0, 30],
        help="Hexagon orientation in degrees: 0 (flat-top) or 30 (pointy-top).",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    orientation = Orientation(args.orientation)
    try:
        write_svg(load_image(args.input), args.size, args.output, orientation)
    except (ValueError, FileNotFoundError) as error:
        parser.error(str(error))
    print(args.output)


if __name__ == "__main__":
    main()