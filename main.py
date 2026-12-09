"""Root entry point compatible with `python main.py` and `pyside6-project run`."""

from __future__ import annotations

import sys
from pathlib import Path

_SRC_DIR = Path(__file__).resolve().parent / "src"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))

from gravitycall.app import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
