"""The game loop: welcome screen, the house, and the ending."""

from haunted_house.commands import (
    describe_room,
    move,
    normalize_command,
    show_history,
    show_inventory,
    take_item,
)
from haunted_house.diary import read_diary_page
from haunted_house.prompts import ask_number
from haunted_house.rooms import new_game
from haunted_house.save import load_game, save_game

GAME_TITLE = "The Haunted House"
MINUTES_PER_CANDLE = 45


def main():
    print("=" * 30)
    print(GAME_TITLE)
    print("=" * 30)

    player_name = input("What is your name? ").strip().title() or "Stranger"
    initial = player_name[0]
    print(f"Hey, {player_name}. The door slams shut behind you...")

    candles, sanity = 0, 100.0

    extra_candles = ask_number(
        "How many extra candles did you bring? (0-5): ", int, 0, 5
    )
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
                case ["read"]:
                    if "book" not in state["inventory"]:
                        print("You have nothing to read.")
                    else:
                        page = read_diary_page(len(state["history"]))
                        print(f"The book opens by itself: '{page}'")
                case ["save"]:
                    save_game(state)
                case ["load"]:
                    load_game(state)
                    print(state["rooms"][state["current_room"]]["description"])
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
    scared_level = ask_number("How scared are you? (0-10): ", float, 0, 10)
    sanity -= scared_level
    print(f"Sanity: {round(sanity, 1)}")

    if (light_minutes := candles * MINUTES_PER_CANDLE) < 120:
        print(f"Your candles won't last long... {light_minutes}m left")
    hours = light_minutes // 60
    minutes = light_minutes % 60
    print(f"Your candles will last {hours}h {minutes}m")

    sanity *= 0.9
    print(f"Your house drains you: Sanity: {round(sanity, 1)}")
