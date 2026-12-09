"""Module execution entry point (`python -m gravitycall`)."""

from __future__ import annotations

import sys

from gravitycall.app import main

if __name__ == "__main__":
    sys.exit(main())
