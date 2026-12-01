from main import GAME_TITLE, main


def test_main_shows_title_and_greets_player(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "Ana")
    main()
    output = capsys.readouterr().out
    assert GAME_TITLE in output
    assert "Ana" in output
