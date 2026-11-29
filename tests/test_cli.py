# tests for the command-line interface
import pytest
from PIL import Image

from png2hexsvg.cli import build_parser, main


@pytest.mark.parametrize("orientation", ["0", "30"])
def test_main_writes_svg(monkeypatch, tmp_path, orientation):
    input_path = tmp_path / "in.png"
    output_path = tmp_path / "out.svg"
    Image.new("RGB", (100, 50)).save(input_path)
    monkeypatch.setattr(
        "sys.argv",
        ["png2hexsvg", str(input_path), str(output_path), "--orientation", orientation],
    )
    main()
    assert output_path.exists()


def test_parser_default_values():
    args = build_parser().parse_args(["in.png", "out.svg"])
    assert args.size == 10
    assert args.orientation == 0


def test_parser_rejects_unknown_orientation():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["in.png", "out.svg", "--orientation", "45"])

def test_main_requires_an_argument(monkeypatch):
    monkeypatch.setattr("sys.argv", ["png2hexsvg"])
    with pytest.raises(SystemExit):
        main()