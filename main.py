"""
The Haunted House: a text adventure for the terminal.
The player explores the house by typing commands.
"""

import copy

GAME_TITLE = "The Haunted House"
MINUTES_PER_CANDLE = 45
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
    for carried_item in sorted(inventory):
        print(f"  - {carried_item}")


def show_history(history, limit=5):
    print(f"Your last commands ({len(history)} in total):")
    for past_command in history[-limit:]:
        print(f"  - {past_command}")


def main():
    print("=" * 30)
    print(GAME_TITLE)
    print("=" * 30)

    player_name = input("What is your name? ").strip().title() or "Stranger"
    initial = player_name[0]
    print(f"Hey, {player_name}. The door slams shut behind you...")

    candles, sanity = 3, 100.0

    extra_candles = int(input("How many extra candles did you bring? "))
    candles += extra_candles
    for candle_number in range(1, candles + 1):
        print(f"You light candle {candle_number}...")

    print("A cold breeze runs through the hall... ")
    sanity -= 12.6

    print(f"Candles: {candles}")
    print(f"Sanity: {round(sanity)}% (exact: {sanity})")

    print(f"Someone carved the letter '{initial}' on the wall...")
    state = new_game()
    print(state["rooms"][state["current_room"]]["description"])
    print("Type 'quit' to stop playing.")

    has_light = candles > 0
    turns = 0

    while (command := normalize_command(input("> "))) != "quit":
        words = command.split()
        if not words:
            continue

        turns += 1
        state["history"].append(command)

        if not has_light:
            print("It is pitch black. You cannot move.")
        else:
            match words:
                case ["go", direction]:
                    move(state, direction)
                case ["look"]:
                    describe_room(state)
                case ["take", item]:
                    take_item(state, item)
                case ["inventory"]:
                    show_inventory(state["inventory"])
                case ["history"]:
                    show_history(state["history"])
                case ["exit"]:
                    print("You try to leave, but the door is locked.")
                case _:
                    print(f"You don't know how to '{command}'.")

    print(f"Turns in the house: {turns}")
    print(f"You looked around {state['history'].count('look')} times.")

    whisper = input("Whisper something to the ghost: ").strip()
    print(f"Did you speak: {bool(whisper)}")
    ghost_name = player_name.upper().replace("O", "0")[::-1]
    print(f"Your ghost name is {ghost_name}")
    scared_level = float(input("How scared are you? (0-10): "))
    sanity -= scared_level
    print(f"Sanity: {round(sanity, 1)}")

    if (light_minutes := candles * MINUTES_PER_CANDLE) < 120:
        print(f"Your candles won't last long... {light_minutes}m left")
    hours = light_minutes // 60
    minutes = light_minutes % 60
    print(f"Your candles will last {hours}h {minutes}m")

    sanity *= 0.9
    print(f"Your house drains you: Sanity: {round(sanity, 1)}")


if __name__ == "__main__":
    main()
