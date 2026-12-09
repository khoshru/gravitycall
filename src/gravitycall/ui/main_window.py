"""Primary application window."""

from __future__ import annotations

from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from gravitycall import __app_name__, __version__
from gravitycall.core.controller import AppController


class MainWindow(QMainWindow):
    """Main desktop window wired to an AppController via Signals and Slots."""

    def __init__(
        self,
        controller: AppController | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.controller = controller if controller is not None else AppController(self)

        self.setWindowTitle(f"{__app_name__} v{__version__}")
        self.setMinimumSize(640, 420)

        self._setup_actions()
        self._setup_ui()
        self._connect_signals()

        self.statusBar().showMessage("Ready")

    def _setup_actions(self) -> None:
        file_menu = self.menuBar().addMenu("&File")

        self.reset_action = QAction("&Reset", self)
        self.reset_action.setShortcut(QKeySequence("Ctrl+R"))
        file_menu.addAction(self.reset_action)

        file_menu.addSeparator()

        self.quit_action = QAction("&Quit", self)
        self.quit_action.setShortcut(QKeySequence.StandardKey.Quit)
        file_menu.addAction(self.quit_action)

    def _setup_ui(self) -> None:
        central = QWidget(self)
        central.setObjectName("centralContainer")
        outer_layout = QVBoxLayout(central)
        outer_layout.setContentsMargins(32, 32, 32, 32)

        card = QFrame(central)
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 28, 28, 28)
        card_layout.setSpacing(14)

        self.title_label = QLabel(__app_name__, card)
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.subtitle_label = QLabel(
            "PySide6 desktop starter configured with modern Python & Qt standards.",
            card,
        )
        self.subtitle_label.setObjectName("subtitleLabel")
        self.subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitle_label.setWordWrap(True)

        self.counter_label = QLabel("Count: 0", card)
        self.counter_label.setObjectName("counterLabel")
        self.counter_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        button_row = QHBoxLayout()
        button_row.setSpacing(12)
        button_row.addStretch()

        self.increment_button = QPushButton("Trigger Action", card)
        self.reset_button = QPushButton("Reset", card)
        self.reset_button.setObjectName("secondaryButton")

        button_row.addWidget(self.increment_button)
        button_row.addWidget(self.reset_button)
        button_row.addStretch()

        card_layout.addStretch()
        card_layout.addWidget(self.title_label)
        card_layout.addWidget(self.subtitle_label)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.counter_label)
        card_layout.addSpacing(8)
        card_layout.addLayout(button_row)
        card_layout.addStretch()

        outer_layout.addWidget(card)
        self.setCentralWidget(central)

    def _connect_signals(self) -> None:
        self.increment_button.clicked.connect(self.controller.increment)
        self.reset_button.clicked.connect(self.controller.reset)
        self.reset_action.triggered.connect(self.controller.reset)
        self.quit_action.triggered.connect(self.close)

        self.controller.counter_changed.connect(self._on_counter_changed)
        self.controller.status_message_changed.connect(self._on_status_message_changed)

    @Slot(int)
    def _on_counter_changed(self, value: int) -> None:
        self.counter_label.setText(f"Count: {value}")

    @Slot(str)
    def _on_status_message_changed(self, message: str) -> None:
        self.statusBar().showMessage(message)
