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
