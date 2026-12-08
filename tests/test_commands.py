from haunted_house.commands import move, normalize_command, take_item
from haunted_house.rooms import make_lock, new_game


def test_normalize_command_cleans_space_and_case():
    assert normalize_command("  GO North  ") == "go north"


def test_normalize_command_turns_walk_into_go():
    assert normalize_command("walk north") == "go north"


def test_make_lock_remembers_its_item():
    key_lock = make_lock("key")
    book_lock = make_lock("book")
    assert key_lock({"key"}) is True
    assert key_lock(set()) is False
    assert book_lock({"key"}) is False


def test_move_changes_room_through_an_open_exit(capsys):
    state = new_game()
    move(state, "east")
    assert state["current_room"] == "kitchen"


def test_move_into_a_wall_keeps_the_room(capsys):
    state = new_game()
    move(state, "west")
    assert state["current_room"] == "hall"
    assert "There is only a wall." in capsys.readouterr().out


def test_move_through_locked_door_needs_the_key(capsys):
    state = new_game()
    state["current_room"] = "corridor"
    move(state, "north")
    assert state["current_room"] == "corridor"
    state["inventory"].add("key")
    move(state, "north")
    assert state["current_room"] == "library"


def test_take_item_moves_it_from_room_to_inventory(capsys):
    state = new_game()
    state["current_room"] = "kitchen"
    take_item(state, "key")
    assert "key" in state["inventory"]
    assert "key" not in state["rooms"]["kitchen"]["items"]


def test_take_missing_item_changes_nothing(capsys):
    state = new_game()
    take_item(state, "key")
    assert state["inventory"] == set()
    assert "There is no key here." in capsys.readouterr().out
