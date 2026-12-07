"""Locate bundled assets both from a source checkout and inside the PyInstaller build."""
from __future__ import annotations

import sys
from pathlib import Path


def asset_dir() -> Path:
    base = getattr(sys, "_MEIPASS", None)
    return Path(base) / "assets" if base else Path(__file__).resolve().parents[3] / "assets"

