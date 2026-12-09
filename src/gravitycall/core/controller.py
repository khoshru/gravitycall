"""Application controller separating business state from Qt widgets."""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal, Slot


class AppController(QObject):
    """Manages application state and emits signals on state transitions."""

    counter_changed = Signal(int)
    status_message_changed = Signal(str)

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._counter: int = 0

    @property
    def counter(self) -> int:
        """Return the current counter value."""
        return self._counter

    @Slot()
    def increment(self) -> None:
        """Increment the counter and notify listeners."""
        self._counter += 1
        self.counter_changed.emit(self._counter)
        self.status_message_changed.emit(f"Action triggered ({self._counter})")

    @Slot()
    def reset(self) -> None:
        """Reset the counter back to zero and notify listeners."""
        if self._counter != 0:
            self._counter = 0
            self.counter_changed.emit(self._counter)
        self.status_message_changed.emit("State reset")
