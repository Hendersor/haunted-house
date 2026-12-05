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
    assert "You light candle 5..." in output
    assert "You light candle 6..." not in output
    assert "Candles: 5" in output
    assert "Sanity: 87%" in output
    assert "You walk into the dark corridor..." in output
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
    output = run_game(monkeypatch, capsys, ["   ", "0", "go south", "quit", "boo", "1"])
    assert "Hey, Stranger." in output
    assert "You cannot go south. There is only a wall." in output


def test_loop_handles_several_commands_until_north(monkeypatch, capsys):
    commands = ["", "look", "exit", "dance wildly", "go north"]
    output = run_game(monkeypatch, capsys, ["ana", "0", *commands, "boo", "1"])
    assert "You look around and see:\n  - dusty portraits" in output
    assert "  - a cold fireplace" in output
    assert "the door is locked" in output
    assert "You don't know how to 'dance wildly'." in output
    assert "You walk into the dark corridor..." in output
    assert "Turns in the hall: 4" in output


def test_quit_leaves_the_loop(monkeypatch, capsys):
    output = run_game(monkeypatch, capsys, ["ana", "0", "look", "quit", "boo", "1"])
    assert "Turns in the hall: 1" in output
    assert "You walk into the dark corridor" not in output


def test_no_light_blocks_movement(monkeypatch, capsys):
    commands = ["go north", "go north", "quit"]
    output = run_game(monkeypatch, capsys, ["ana", "-3", *commands, "boo", "1"])
    assert output.count("It is pitch black. You cannot move.") == 2
    assert "You walk into the dark corridor" not in output
    assert "Turns in the hall: 2" in output
    assert "Your candles won't last long" in output


def test_negative_candles_mean_no_light(monkeypatch, capsys):
    commands = ["go north", "quit"]
    output = run_game(monkeypatch, capsys, ["ana", "-5", *commands, "boo", "1"])
    assert "It is pitch black. You cannot move." in output
    assert "You walk into the dark corridor" not in output
