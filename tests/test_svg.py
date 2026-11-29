# tests for the svg module

import pytest
from PIL import Image

import png2hexsvg
from png2hexsvg import Orientation

OUTPUT_FORMATS = [("svg", True), ("png", False), ("pdf", False)]


@pytest.mark.parametrize("extension, accepted", OUTPUT_FORMATS)
def test_png2hexsvg_write_formats(tmp_path, extension, accepted):
    path = tmp_path / f"output.{extension}"
    img = Image.new("RGB", (100, 50))
    if accepted:
        png2hexsvg.write_svg(img, 10, path, Orientation.FLAT)
        assert path.exists()
    else:
        with pytest.raises(ValueError):
            png2hexsvg.write_svg(img, 10, path, Orientation.FLAT)
