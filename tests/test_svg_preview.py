from pathlib import Path

from dotflip.gui.crop_panel import load_preview
from dotflip.gui.file_info import read_metadata

SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="#08f"/></svg>'


def _write_svg(tmp_path: Path) -> Path:
    p = tmp_path / "logo.svg"
    p.write_text(SVG, encoding="utf-8")
    return p


def test_svg_preview_renders_at_native_size(tmp_path):
    img, native = load_preview(_write_svg(tmp_path), max_side=100)
    assert img is not None
    assert native == (400, 300)
    assert max(img.size) == 100


def test_preview_is_cached(tmp_path):
    p = _write_svg(tmp_path)
    assert load_preview(p, max_side=64)[0] is load_preview(p, max_side=64)[0]


def test_svg_metadata(tmp_path):
    info = read_metadata(_write_svg(tmp_path))
    assert info["type"] == "SVG"
    assert info["dimensions"] == "400 x 300 px"
