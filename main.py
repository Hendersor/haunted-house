"""
The Haunted House: a text adventure for the terminal.
The player explores the house by typing commands.
"""

GAME_TITLE = "The Haunted House"
MINUTES_PER_CANDLE = 45
HALL_DETAILS = ["dusty portraits", "a broken clock", "a cold fireplace"]


def normalize_command(raw_command):
    return raw_command.strip().lower().replace("walk", "go")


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
    print("You are in the hall. A dark corridor leads north.")
    print("Type 'quit' to stop playing.")

    has_light = candles > 0
    turns = 0

    while (command := normalize_command(input("> "))) != "quit":
        words = command.split()
        if not words:
            continue

        turns += 1

        if not has_light:
            print("It is pitch black. You cannot move.")
        else:
            match words:
                case ["go", "north"]:
                    print("You walk into the dark corridor...")
                    break
                case ["go", direction]:
                    print(f"You cannot go {direction}. There is only a wall.")
                case ["look"]:
                    print("You look around and see:")
                    for detail in HALL_DETAILS:
                        print(f"  - {detail}")
                case ["exit"]:
                    print("You try to leave, but the door is locked.")
                case _:
                    print(f"You don't know how to '{command}'.")

    print(f"Turns in the hall: {turns}")

    item_here = None

    print(f"Has light: {has_light}")
    print(f"Item in the hall: {item_here}")
    print(f"The hall is empty: {item_here is None}")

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
