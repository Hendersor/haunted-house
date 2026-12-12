# Haunted House

A text adventure for the terminal. Explore a haunted house room by room, pick up items, use them to open locked doors, read the ghost's diary, and save your game to come back later.

## How to play

Bring between 0 and 5 candles. With 0 candles the house is pitch black and you cannot move.

| Command | What it does |
| --- | --- |
| `go <direction>` | Move north, south, east or west (`walk` works too) |
| `look` | Describe the room, its exits and its items |
| `take <item>` | Pick up an item in the room |
| `inventory` | Show what you carry |
| `read` | Read the ghost's diary, if you have the book |
| `history` | Show your last five commands |
| `save` / `load` | Save the game to `savegame.json` or load it |
| `quit` | Leave the house |

## Known limitations

- `savegame.json` is written in the folder you run the game from, so run it from the project root (with Docker it goes to the `haunted-saves` volume).
- In the dark (0 candles) every command except `quit` is blocked, including `save` and `load`.
- If writing the save file fails (for example, a read-only folder), the game stops with an error.
- `walk` is replaced inside any word, so a word like `walkway` would become `goway`.
- The Docker image runs as root and uses the floating `python:3.14-slim` tag instead of an exact version.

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

## Play with Docker

Every merge to `main` publishes the image to GitHub Container Registry, so you can play without cloning the repository. The `haunted-saves` volume keeps `savegame.json` between games:

```
docker run -it --rm -v haunted-saves:/saves ghcr.io/hendersor/haunted-house
```

Docker keeps the image it already downloaded. Run `docker pull ghcr.io/hendersor/haunted-house` to get the latest version. Each version is also tagged with the first seven characters of its commit.

To build the image yourself instead:

```
docker build -t haunted-house .
docker run -it --rm -v haunted-saves:/saves haunted-house
```

## Commands

| Task | Command |
| --- | --- |
| Run the game | `uv run main.py` |
| Run the tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |
