from haunted_house.game import GAME_TITLE, main
from haunted_house.rooms import ROOMS, new_game

HALL = ROOMS["hall"]["description"]
CORRIDOR = ROOMS["corridor"]["description"]
LIBRARY = ROOMS["library"]["description"]
KITCHEN = ROOMS["kitchen"]["description"]


def run_game(monkeypatch, capsys, answers):
    answer_iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt: next(answer_iterator))
    main()
    return capsys.readouterr().out


def test_main_shows_title_greeting_and_stats(monkeypatch, capsys):
    answers = ["  ana ", "5", "   WALK North  ", "quit", "  boo  ", "7.25"]
    output = run_game(monkeypatch, capsys, answers)
    assert GAME_TITLE in output
    assert "Ana" in output
    assert "You light candle 5..." in output
    assert "You light candle 6..." not in output
    assert "Candles: 5" in output
    assert "Sanity: 87%" in output
    assert CORRIDOR in output
    assert "Did you speak: True" in output
    assert "Sanity: 80.2" in output
    assert "Your candles will last 3h 45m" in output


def test_ghost_name_and_silent_whisper(monkeypatch, capsys):
    answers = ["francisco", "1", "quit", "", "1"]
    output = run_game(monkeypatch, capsys, answers)
    assert "Your ghost name is 0CSICNARF" in output
    assert "Did you speak: False" in output


def test_empty_name_defaults_to_stranger(monkeypatch, capsys):
    answers = ["   ", "1", "go south", "quit", "boo", "1"]
    output = run_game(monkeypatch, capsys, answers)
    assert "Hey, Stranger." in output
    assert "You cannot go south. There is only a wall." in output


def test_player_walks_through_the_house(monkeypatch, capsys):
    commands = ["go north", "go west", "go south", "go east"]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "quit", "boo", "1"])
    assert CORRIDOR in output
    assert "You cannot go west. There is only a wall." in output
    assert KITCHEN in output
    assert "Turns in the house: 4" in output


def test_library_door_needs_the_key(monkeypatch, capsys):
    commands = [
        "go north",
        "go north",
        "go south",
        "go east",
        "take key",
        "go west",
        "go north",
        "go north",
    ]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "quit", "boo", "1"])
    assert output.count("The door is locked. Something must open it.") == 1
    assert output.index("You take the key.") < output.index(LIBRARY)


def test_look_lists_room_and_exits(monkeypatch, capsys):
    output = run_game(monkeypatch, capsys, ["ana", "1", "look", "quit", "boo", "1"])
    assert f"{HALL}\nExits:\n  - north: corridor\n  - east: kitchen" in output


def test_take_moves_item_to_inventory(monkeypatch, capsys):
    commands = ["inventory", "go east", "take key", "take key", "inventory"]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "quit", "boo", "1"])
    assert "You carry nothing." in output
    assert "You take the key." in output
    assert "There is no key here." in output
    assert "  - key" in output


def test_each_game_starts_with_items_in_place(monkeypatch, capsys):
    commands = ["go east", "take key", "quit"]
    run_game(monkeypatch, capsys, ["ana", "1", *commands, "boo", "1"])
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "boo", "1"])
    assert "You take the key." in output
    assert "key" in ROOMS["kitchen"]["items"]


def test_new_game_copies_rooms_instead_of_sharing_them():
    state = new_game()
    state["rooms"]["kitchen"]["items"].remove("key")
    assert "key" in ROOMS["kitchen"]["items"]
    assert state["current_room"] == "hall"
    assert state["inventory"] == set()
    assert state["history"] == []


def test_loop_handles_empty_exit_and_unknown_commands(monkeypatch, capsys):
    commands = ["", "exit", "dance wildly", "quit"]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "boo", "1"])
    assert "the door is locked" in output
    assert "You don't know how to 'dance wildly'." in output
    assert "Turns in the house: 2" in output


def test_no_light_blocks_movement(monkeypatch, capsys):
    commands = ["go north", "go north", "quit"]
    output = run_game(monkeypatch, capsys, ["ana", "0", *commands, "boo", "1"])
    assert output.count("It is pitch black. You cannot move.") == 2
    assert CORRIDOR not in output
    assert "Turns in the house: 2" in output
    assert "Your candles won't last long" in output


def test_negative_candles_are_rejected(monkeypatch, capsys):
    commands = ["go north", "quit"]
    output = run_game(monkeypatch, capsys, ["ana", "-5", "0", *commands, "boo", "1"])
    assert "Choose a number between 0 and 5." in output
    assert "It is pitch black. You cannot move." in output
    assert CORRIDOR not in output


def test_history_shows_last_five_commands(monkeypatch, capsys):
    commands = ["look", "go east", "look", "take key", "go west", "go north", "history"]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "quit", "boo", "1"])
    assert "Your last commands (7 in total):" in output
    assert "  - take key\n  - go west\n  - go north\n  - history" in output
    assert "  - go east\n" not in output.split("Your last commands")[1]
    assert "You looked around 2 times." in output


def test_read_needs_the_book(monkeypatch, capsys):
    commands = [
        "read",
        "go east",
        "take key",
        "go west",
        "go north",
        "go north",
        "take book",
        "read",
    ]
    output = run_game(monkeypatch, capsys, ["ana", "1", *commands, "quit", "boo", "1"])
    assert "You have nothing to read." in output
    assert "The book opens by itself: 'Day" in output
