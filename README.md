# Haunted House

A text adventure for the terminal. Explore a haunted house room by room, pick up items, use them to open locked doors, and save your game to come back later.

## Stack

- Python 3.14
- [uv](https://docs.astral.sh/uv/) for the virtual environment and dependencies
- [pytest](https://docs.pytest.org/) for tests
- [Ruff](https://docs.astral.sh/ruff/) for lint and formatting

## Getting started

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Install the dependencies. uv creates `.venv` and installs the right Python version if needed:

   ```
   uv sync
   ```

3. Activate the local commit-msg hook:

   ```
   git config core.hooksPath .githooks
   ```

## Commands

| Task | Command |
| --- | --- |
| Run the game | `uv run main.py` |
| Run the tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |
