import json

from haunted_house.rooms import new_game
from haunted_house.save import load_game, save_game


def test_save_then_load_restores_the_game(tmp_path, capsys):
    save_path = tmp_path / "savegame.json"
    state = new_game()
    state["current_room"] = "kitchen"
    state["rooms"]["kitchen"]["items"].remove("key")
    state["inventory"].add("key")
    state["history"].append("take key")
    save_game(state, save_path)

    loaded = new_game()
    load_game(loaded, save_path)

    assert loaded["current_room"] == "kitchen"
    assert loaded["inventory"] == {"key"}
    assert loaded["history"] == ["take key"]
    assert loaded["rooms"]["kitchen"]["items"] == set()
    assert loaded["rooms"]["library"]["items"] == {"book"}


def test_saved_file_is_readable_json_with_lists(tmp_path, capsys):
    save_path = tmp_path / "savegame.json"
    state = new_game()
    state["inventory"].add("key")
    save_game(state, save_path)
    data = json.loads(save_path.read_text(encoding="utf-8"))
    assert data["inventory"] == ["key"]
    assert data["room_items"]["corridor"] == ["candle"]


def test_load_without_a_save_keeps_the_game(tmp_path, capsys):
    state = new_game()
    load_game(state, tmp_path / "missing.json")
    assert state["current_room"] == "hall"
    assert "There is no saved game." in capsys.readouterr().out


def test_load_a_damaged_save_keeps_the_game(tmp_path, capsys):
    save_path = tmp_path / "savegame.json"
    save_path.write_text("{broken", encoding="utf-8")
    state = new_game()
    load_game(state, save_path)
    assert state["current_room"] == "hall"
    assert "The saved game is damaged." in capsys.readouterr().out


def test_load_rejects_valid_json_with_wrong_data(tmp_path, capsys):
    bad_saves = [
        "{}",
        "[]",
        '{"current_room": "attic", "inventory": [], "history": [], "room_items": {}}',
        '{"current_room": "kitchen", "inventory": ["key"], "history": [],'
        ' "room_items": {"attic": []}}',
    ]
    for content in bad_saves:
        save_path = tmp_path / "savegame.json"
        save_path.write_text(content, encoding="utf-8")
        state = new_game()
        load_game(state, save_path)
        assert state["current_room"] == "hall"
        assert state["inventory"] == set()
        assert "The saved game is damaged." in capsys.readouterr().out
