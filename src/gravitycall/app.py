"""Application bootstrap and QApplication lifecycle configuration."""

from __future__ import annotations

import sys
from collections.abc import Sequence
from pathlib import Path

from PySide6.QtWidgets import QApplication

from gravitycall import __app_name__, __org_name__, __version__
from gravitycall.core.controller import AppController
from gravitycall.ui.main_window import MainWindow

_STYLESHEET_PATH = Path(__file__).resolve().parent / "resources" / "styles.qss"


def load_stylesheet() -> str:
    """Load the bundled Qt stylesheet if present."""
    if _STYLESHEET_PATH.is_file():
        return _STYLESHEET_PATH.read_text(encoding="utf-8")
    return ""


def create_application(argv: Sequence[str] | None = None) -> QApplication:
    """Create or retrieve a configured QApplication instance."""
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        app = existing
    else:
        args = list(argv) if argv is not None else sys.argv
        app = QApplication(args)

    app.setApplicationName(__app_name__)
    app.setOrganizationName(__org_name__)
    app.setApplicationVersion(__version__)
    app.setStyle("Fusion")
    stylesheet = load_stylesheet()
    if stylesheet:
        app.setStyleSheet(stylesheet)
    return app


def main(argv: Sequence[str] | None = None) -> int:
    """Run the Gravitycall desktop application and return its exit code."""
    app = create_application(argv)
    controller = AppController()
    window = MainWindow(controller=controller)
    window.show()
    return app.exec()
