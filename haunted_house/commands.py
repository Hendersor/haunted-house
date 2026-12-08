"""What the player can do: clean commands, move, look, take, and review."""

from haunted_house.rooms import LOCKED_DOORS


def normalize_command(raw_command):
    return raw_command.strip().lower().replace("walk", "go")


def describe_room(state):
    room = state["rooms"][state["current_room"]]
    print(room["description"])
    print("Exits:")
    for exit_direction, next_room in room["exits"].items():
        print(f"  - {exit_direction}: {next_room}")
    for visible_item in sorted(room["items"]):
        print(f"You see a {visible_item} here.")


def move(state, direction):
    current_room = state["current_room"]
    next_room = state["rooms"][current_room]["exits"].get(direction)
    if next_room is None:
        print(f"You cannot go {direction}. There is only a wall.")
        return
    lock = LOCKED_DOORS.get((current_room, direction))
    if lock is not None and not lock(state["inventory"]):
        print("The door is locked. Something must open it.")
        return
    state["current_room"] = next_room
    print(state["rooms"][next_room]["description"])


def take_item(state, item):
    room_items = state["rooms"][state["current_room"]]["items"]
    if item not in room_items:
        print(f"There is no {item} here.")
        return
    room_items.remove(item)
    state["inventory"].add(item)
    print(f"You take the {item}.")


def show_inventory(inventory):
    if not inventory:
        print("You carry nothing.")
        return
    for carried_item in sorted(inventory):
        print(f"  - {carried_item}")


def show_history(history, limit=5):
    print(f"Your last commands ({len(history)} in total):")
    for past_command in history[-limit:]:
        print(f"  - {past_command}")
