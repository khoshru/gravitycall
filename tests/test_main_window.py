"""Unit and GUI tests for Gravitycall."""

from __future__ import annotations

from PySide6.QtCore import Qt
from pytestqt.qtbot import QtBot

from gravitycall import __app_name__, __version__
from gravitycall.app import create_application, load_stylesheet
from gravitycall.core.controller import AppController
from gravitycall.ui.main_window import MainWindow


def test_controller_increment_and_reset(qtbot: QtBot) -> None:
    controller = AppController()

    with qtbot.waitSignal(controller.counter_changed, timeout=1000) as blocker:
        controller.increment()

    assert controller.counter == 1
    assert blocker.args == [1]

    with qtbot.waitSignal(controller.counter_changed, timeout=1000) as reset_blocker:
        controller.reset()

    assert controller.counter == 0
    assert reset_blocker.args == [0]


def test_main_window_interactions(qtbot: QtBot) -> None:
    window = MainWindow()
    qtbot.addWidget(window)
    window.show()

    assert window.windowTitle() == f"{__app_name__} v{__version__}"
    assert window.counter_label.text() == "Count: 0"
    assert window.statusBar().currentMessage() == "Ready"

    qtbot.mouseClick(window.increment_button, Qt.MouseButton.LeftButton)
    assert window.counter_label.text() == "Count: 1"
    assert window.statusBar().currentMessage() == "Action triggered (1)"

    qtbot.mouseClick(window.reset_button, Qt.MouseButton.LeftButton)
    assert window.counter_label.text() == "Count: 0"
    assert window.statusBar().currentMessage() == "State reset"


def test_application_metadata_and_stylesheet() -> None:
    stylesheet = load_stylesheet()
    assert "QMainWindow" in stylesheet

    app = create_application([])
    assert app.applicationName() == __app_name__
    assert app.applicationVersion() == __version__
