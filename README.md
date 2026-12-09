# Gravitycall

Cross-platform desktop application built with **PySide6** (Qt for Python 6.12+).

## Project Standards & Architecture

- **`src/` Package Layout (PEP 621):** Prevents accidental local import shadowing and cleanly separates package distribution from tests and tooling.
- **Qt for Python Tooling (`[tool.pyside6-project]` & `[tool.pyside6.deploy]`):** Native `pyproject.toml` integration with `pyside6-project` (`build`, `run`, `clean`, `deploy`) and Qt Creator / VS Code Qt extensions.
- **UI & Logic Separation:**
  - `src/gravitycall/core/`: Business state and controllers (`QObject`, typed `Signal` / `@Slot`) decoupled from widgets.
  - `src/gravitycall/ui/`: Qt Widgets views (`QMainWindow`, layouts, actions) wired via explicit Signals & Slots.
  - `src/gravitycall/resources/`: Application stylesheets (`styles.qss`) and static assets.
- **Automated Quality & GUI Testing:**
  - `pytest` + `pytest-qt` (`qtbot`) running headlessly via `QT_QPA_PLATFORM=offscreen`.
  - `ruff` for fast linting and formatting (auto-excluding generated `ui_*.py` and `rc_*.py` artifacts).
  - `mypy` in strict mode leveraging PySide6's built-in `.pyi` type stubs.
  - GitHub Actions CI across Linux, Windows, and macOS + Dependabot updates.

## Project Structure

```text
Gravitycall/
├── .github/
│   ├── dependabot.yml
│   └── workflows/ci.yml
├── src/
│   └── gravitycall/
│       ├── __init__.py
│       ├── __main__.py
│       ├── app.py
│       ├── py.typed
│       ├── core/
│       │   ├── __init__.py
│       │   └── controller.py
│       ├── resources/
│       │   └── styles.qss
│       └── ui/
│           ├── __init__.py
│           └── main_window.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_main_window.py
├── .gitignore
├── .pre-commit-config.yaml
├── main.py
├── pyproject.toml
├── requirements.txt
└── requirements-dev.txt
```

## Quick Start

### 1. Create & Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

For running the app:

```bash
pip install -r requirements.txt
```

For development (editable install + linters + test suite):

```bash
pip install -r requirements-dev.txt
pip install -e .
```

### 3. Run the Application

```bash
# Direct execution
python main.py

# Via official Qt for Python CLI
pyside6-project run

# Via installed package module
python -m gravitycall
```

## Development Commands

```bash
# Lint & format check
ruff check .
ruff format --check .

# Static type checking
mypy src tests main.py

# Run GUI & unit tests (headless-safe)
QT_QPA_PLATFORM=offscreen pytest --cov=gravitycall

# Build Qt resources / UI files (if .ui / .qrc files are added)
pyside6-project build
```
