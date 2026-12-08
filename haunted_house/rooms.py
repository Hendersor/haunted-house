"""The house: rooms, locked doors, and the starting state of a game."""

import copy

ROOMS = {
    "hall": {
        "description": "A cold hall. Dusty portraits stare at you.",
        "exits": {"north": "corridor", "east": "kitchen"},
        "items": set(),
    },
    "corridor": {
        "description": "A narrow corridor. The floor creaks under your feet.",
        "exits": {"south": "hall", "north": "library"},
        "items": {"candle"},
    },
    "kitchen": {
        "description": "An old kitchen. Something moved in the sink.",
        "exits": {"west": "hall"},
        "items": {"key"},
    },
    "library": {
        "description": "Shelves full of books that whisper as you pass.",
        "exits": {"south": "corridor"},
        "items": {"book"},
    },
}


def make_lock(required_item):
    return lambda inventory: required_item in inventory


LOCKED_DOORS = {("corridor", "north"): make_lock("key")}


def new_game():
    return {
        "rooms": copy.deepcopy(ROOMS),
        "current_room": "hall",
        "inventory": set(),
        "history": [],
    }
