"""Pytest configuration for headless PySide6 GUI testing."""

from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
