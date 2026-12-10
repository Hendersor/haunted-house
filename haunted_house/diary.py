"""The ghost's diary, read from a text file."""

from pathlib import Path

DIARY_PATH = Path(__file__).parent / "diary.txt"


def read_diary_page(page_number, path=DIARY_PATH):
    try:
        with open(path, encoding="utf-8") as diary:
            pages = diary.read().strip().split("\n\n")
    except FileNotFoundError:
        return "The diary is gone. Someone took it..."
    return pages[page_number % len(pages)]
