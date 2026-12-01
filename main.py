# Haunted House: a text adventure for the terminal

"""
Welcome screen.
The player enters their name and arrives at the door of the house.
"""

GAME_TITLE = "The Haunted House"


def main():
    print("=" * 30)
    print(GAME_TITLE)
    print("=" * 30)

    player_name = input("What is your name? ")
    print(f"Hey, {player_name}. The door slams shut behind you...")


if __name__ == "__main__":
    main()
