"""
Welcome screen.
The player enters their name and arrives at the door of the house.
"""

GAME_TITLE = "The Haunted House"
MINUTES_PER_CANDLE = 45


def main():
    print("=" * 30)
    print(GAME_TITLE)
    print("=" * 30)

    player_name = input("What is your name? ").strip().title()
    initial = player_name[0]
    print(f"Hey, {player_name}. The door slams shut behind you...")

    candles, sanity = 3, 100.0

    extra_candles = int(input("How many extra candles did you bring? "))
    candles += extra_candles

    print("A cold breeze runs through the hall... ")
    sanity -= 12.6

    print(f"Candles: {candles}")
    print(f"Sanity: {round(sanity)}% (exact: {sanity})")

    print(f"Someone carved the letter '{initial}' on the wall...")
    print("You are in the hall. A dark corridor leads north.")
    command = input("> ").strip().lower().replace("walk", "go")
    words = command.split()
    verb = words[0]
    target = words[-1]

    print(f"Verb: {verb} | Target: {target}")
    print(f"The house echoes backwards: '{target[::-1]}'...")

    has_light = bool(candles)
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

    light_minutes = candles * MINUTES_PER_CANDLE
    hours = light_minutes // 60
    minutes = light_minutes % 60
    print(f"Your candles will last {hours}h {minutes}m")

    sanity *= 0.9
    print(f"Your house drains you: Sanity: {round(sanity, 1)}")


if __name__ == "__main__":
    main()
