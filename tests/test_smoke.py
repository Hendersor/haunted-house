from main import GAME_TITLE, main


def run_game(monkeypatch, capsys, answers):
    answer_iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt: next(answer_iterator))
    main()
    return capsys.readouterr().out


def test_main_shows_title_greeting_and_stats(monkeypatch, capsys):
    output = run_game(
        monkeypatch, capsys, ["  ana ", "2", "   WALK North  ", "  boo  ", "7.25"]
    )
    assert GAME_TITLE in output
    assert "Ana" in output
    assert "Candles: 5" in output
    assert "Sanity: 87%" in output
    assert "Verb: go | Target: north" in output
    assert "'htron'" in output
    assert "Has light: True" in output
    assert "The hall is empty: True" in output
    assert "Did you speak: True" in output
    assert "Sanity: 80.2" in output
    assert "Your candles will last 3h 45m" in output


def test_ghost_name_and_silent_whisper(monkeypatch, capsys):
    output = run_game(monkeypatch, capsys, ["francisco", "0", "go north", "", "1"])
    assert "Your ghost name is 0CSICNARF" in output
    assert "Did you speak: False" in output


def test_empty_name_defaults_to_stranger(monkeypatch, capsys):
    output = run_game(monkeypatch, capsys, ["   ", "0", "go south", "boo", "1"])
    assert "Hey, Stranger." in output
    assert "You cannot go south. There is only a wall." in output


def test_match_handles_look_exit_and_unknown(monkeypatch, capsys):
    look = run_game(monkeypatch, capsys, ["ana", "0", "look", "boo", "1"])
    assert "Dusty portraits stare at you" in look

    leave = run_game(monkeypatch, capsys, ["ana", "0", "exit", "boo", "1"])
    assert "the door is locked" in leave

    unknown = run_game(monkeypatch, capsys, ["ana", "0", "dance wildly", "boo", "1"])
    assert "You don't know how to 'dance wildly'." in unknown


def test_no_light_blocks_movement(monkeypatch, capsys):
    output = run_game(monkeypatch, capsys, ["ana", "-3", "go north", "boo", "1"])
    assert "It is pitch black. You cannot move." in output
    assert "You walk into the dark corridor" not in output
    assert "Your candles won't last long" in output
