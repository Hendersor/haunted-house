from main import GAME_TITLE, main


def test_main_shows_title_greeting_and_stats(monkeypatch, capsys):
    answers = iter(["  ana ", "2", "   WALK North  "])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    main()
    output = capsys.readouterr().out
    assert GAME_TITLE in output
    assert "Ana" in output
    assert "Candles: 5" in output
    assert "Sanity: 87%" in output
    assert "Verb: go | Target: north" in output
    assert "'htron'" in output
    assert "Has light: True" in output
    assert "The hall is empty: True" in output
