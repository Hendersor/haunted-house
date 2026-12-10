"""
Entry point: run the haunted house game.
"""

from haunted_house.game import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nYou run out of the house screaming.")
    finally:
        print("The house falls silent.")
