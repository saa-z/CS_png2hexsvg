# tests for the hexagon module

import math

import pytest
from PIL import Image

import png2hexsvg
from png2hexsvg import Orientation


def test_hexagon_centers_in_image():
    img = Image.new("RGB", (100, 50))
    size_small = [1, 10, 20]
    size_big = [50, 100]
    for i in size_small:
        centers = png2hexsvg.hexagon_center(img, i, Orientation.FLAT)
        assert len(centers) > 0
        for cx, cy in centers:
            assert 0 <= cx < 100 and 0 <= cy < 50
    for i in size_big:
        with pytest.raises(ValueError):
            png2hexsvg.hexagon_center(img, i, Orientation.FLAT)


# IS HEXAGON TESTS
def test_hexagon_has_six_corners():
    corners = png2hexsvg.hexagon_corners([50, 50], 10, Orientation.FLAT)
    assert len(corners) == 6


def test_corners_are_at_size_from_center():
    size = 10
    corners = png2hexsvg.hexagon_corners([50, 50], size, Orientation.FLAT)
    for x, y in corners:
        assert round(math.dist((x, y), (50, 50)), 2) == size


def test_corners_are_size_from_the_next_one():
    size = 10
    corners = png2hexsvg.hexagon_corners([50, 50], size, Orientation.FLAT)
    for i in range(len(corners)):
        next_i = (i + 1) % len(corners)
        assert round(math.dist((corners[i][0], corners[i][1]),
        (corners[next_i][0], corners[next_i][1])), 2) == size


# ORIENTATION TESTS
def test_hexagon_orientation_flat():
    size = 10
    corners = png2hexsvg.hexagon_corners([50, 50], size, Orientation.FLAT)
    assert corners[0][1] == 50
    # the first corner is on the horizontal axis so shares the center y coordinate


def test_hexagon_orientation_pointy():
    size = 10
    corners = png2hexsvg.hexagon_corners([50, 50], size, Orientation.POINTY)
    assert corners[1][0] == 50
    # the second corner is on the vertical axis so shares the center x coordinate


# IN HEXAGON TESTS
@pytest.mark.parametrize("orientation", list(Orientation))
def test_pixels_are_within_size_of_center(orientation):
    for x, y in png2hexsvg.in_hexagon([50, 50], 10, orientation):
        assert math.dist((x, y), (50, 50)) <= 10


@pytest.mark.parametrize("orientation", list(Orientation))
def test_number_of_pixels_is_close_to_hexagon_area(orientation):
    area = 3 * math.sqrt(3) / 2 * 10 ** 2  # about 260
    assert abs(len(png2hexsvg.in_hexagon
                   ([50, 50], 10, orientation)) - area) < 5  # arbitrary threshold
