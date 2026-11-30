# png2hexsvg

[![PyPI](https://img.shields.io/pypi/v/png2hexsvg)](https://pypi.org/project/png2hexsvg/)

Final project of Computer Science refresher – Azariouh Salwa, M1DS

## Principle

Convert a PNG picture into an SVG file made of hexagons,
each filled with the average color of the pixels it covers.

![hexagon_img1](https://raw.githubusercontent.com/saa-z/CS_png2hexsvg/main/img_1.png)

## Installation

```bash
pip install png2hexsvg
```

## Usage

### Command line

```bash
png2hexsvg input.png output.svg --size 10 --orientation 0
```

| Option | Default | Description |
|---|---|---|
| `input` | – | PNG picture to convert |
| `output` | – | SVG file to write (must end with `.svg`) |
| `--size` | `10` | Hexagon size in pixels (distance from center to corner) |
| `--orientation` | `0` | `0` for flat-top hexagons, `30` for pointy-top hexagons*|

*I used an Enum for the orientation so that only two valid values (flat or pointy) can be used, each one storing its corner angle offset in degrees.

### Python library

```python
from png2hexsvg import Orientation, load_image, write_svg

img = load_image("input.png")
write_svg(img, 10, "output.svg", Orientation.FLAT)
```

### Marimo notebook

This project also contains a marimo notebook with a file picker, the hexagon size and orientation as parameters,
an SVG download button. A side-by-side was added to directly compare two conversions of different parameters.

```bash
uv run marimo edit notebooks/hexagon_notebook.py
```

## Development

```bash
git clone https://github.com/saa-z/CS_png2hexsvg.git
cd CS_png2hexsvg
uv sync --all-groups
```

### Development workflow

- **Test-Driven Development**: each feature starts with a failing test
- **GitHub issues** to plan every feature, closed by commits and pull requests
- **One branch per feature**, merged into `main` through pull requests
- **Conventional commits** naming
- **CI/CD with GitHub Actions**: lint and tests on every push, 
  publication to PyPI on every GitHub release
- **Marimo notebook** with a file picker and dynamic parameters (hexagon size and orientation)

## Resources and advised steps (cf [instructions](https://docs.numerique.gouv.fr/docs/c54e8f2e-008f-4929-b7ff-dd4d72a0c1a8/))

- Load the input picture using `Image.open(INPUT_FILENAME)` from the [Pillow library](https://he-arc.github.io/livre-python/pillow/index.html)
- Iterate through some of the pixels of the input image using a [hexagonal grid](https://www.redblobgames.com/grids/hexagons/)
- [Sample the color](https://www.geeksforgeeks.org/python/python-pil-getpixel-method/) of each hexagon (by iterating over tens of pixels per hexagon)
- Create an [SVG hexagon](https://www.tutorialscampus.com/html5/svg-draw-hexagon.htm) with the average color sampled from the input file
- Write the resulting output picture in an [.svg file](https://www.w3.org/TR/SVG2/struct.html)

## Libraries

- **pillow**
- **numpy**
- **marimo**
- **pytest**, **pytest-cov**
- **ruff**