import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PIL import Image
from PySide6.QtCore import QPoint, QPointF, Qt
from PySide6.QtGui import QWheelEvent
from PySide6.QtWidgets import QApplication

from dotflip.gui.crop_panel import CropCanvas


@pytest.fixture(scope="module")
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def canvas(app):
    c = CropCanvas()
    c.resize(620, 420)
    c.set_image(Image.new("RGB", (300, 200)), (300, 200))
    return c


def _wheel(canvas, delta):
    pos = QPointF(canvas.width() / 2, canvas.height() / 2)
    ev = QWheelEvent(pos, canvas.mapToGlobal(pos), QPoint(), QPoint(0, delta), Qt.NoButton, Qt.NoModifier,
                     Qt.NoScrollPhase, False)
    canvas.wheelEvent(ev)


def test_plain_wheel_zooms(canvas):
    _wheel(canvas, 120)
    assert canvas.zoom_percent() > 100
    _wheel(canvas, -240)
    assert canvas.zoom_percent() < 100


def test_zoom_in_out_and_fit(canvas):
    canvas.zoom_in()
    assert canvas.zoom_percent() == 125
    canvas.zoom_out()
    assert canvas.zoom_percent() == 100
    canvas.zoom_in()
    canvas.reset_zoom()
    assert canvas.zoom_percent() == 100


def test_actual_size_shows_native_pixels(canvas):
    canvas.actual_size()
    shown = canvas._image_rect().width() * canvas.devicePixelRatioF()
    assert shown == pytest.approx(300, abs=1)
