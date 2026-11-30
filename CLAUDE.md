# Project: haunted-house

This project follows the formato-estudio workflow. Load the `formato-estudio` skill at the start of every session and follow it.

- Technology being learned: Python
- Stack: see the Stack section below.
- Handed off to Claude (may write directly): styling, CSS, responsive layout, and accessibility attributes.

## Stack

- Language: Python 3.14, the current stable release.
- Package and environment manager: uv, which creates the virtual environment and manages dependencies.
- Tests: pytest, the de facto standard for Python testing.
- Lint and format: Ruff, a single fast tool for both.
- Build: none, since this is a CLI that is not compiled. CI runs lint and tests only.
- Structure: single app at the root (`main.py`), split into the `haunted_house/` package plus `tests/` from block 4.
