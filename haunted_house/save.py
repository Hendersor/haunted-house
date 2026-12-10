"""Save and load a game as a JSON text file."""

import json
from pathlib import Path

SAVE_PATH = Path("savegame.json")


def save_game(state, path=SAVE_PATH):
    room_items = {}
    for room_name, room in state["rooms"].items():
        room_items[room_name] = sorted(room["items"])
    data = {
        "current_room": state["current_room"],
        "inventory": sorted(state["inventory"]),
        "history": state["history"],
        "room_items": room_items,
    }
    with open(path, "w", encoding="utf-8") as save_file:
        json.dump(data, save_file, indent=2)
    print("Game saved.")


def load_game(state, path=SAVE_PATH):
    try:
        with open(path, encoding="utf-8") as save_file:
            data = json.load(save_file)
    except FileNotFoundError:
        print("There is no saved game.")
        return
    except json.JSONDecodeError:
        print("The saved game is damaged.")
        return
    state["current_room"] = data["current_room"]
    state["inventory"] = set(data["inventory"])
    state["history"] = data["history"]
    for room_name, items in data["room_items"].items():
        state["rooms"][room_name]["items"] = set(items)
    print("Game loaded.")
