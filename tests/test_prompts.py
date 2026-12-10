from haunted_house.prompts import ask_number


def fake_answers(monkeypatch, answers):
    answer_iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt: next(answer_iterator))


def test_ask_number_returns_a_valid_int(monkeypatch):
    fake_answers(monkeypatch, ["3"])
    assert ask_number("> ", int, 0, 5) == 3


def test_ask_number_retries_after_text_and_out_of_range(monkeypatch, capsys):
    fake_answers(monkeypatch, ["two", "9", "2"])
    assert ask_number("> ", int, 0, 5) == 2
    output = capsys.readouterr().out
    assert "That is not a number. Try again." in output
    assert "Choose a number between 0 and 5." in output


def test_ask_number_accepts_decimals_with_float(monkeypatch):
    fake_answers(monkeypatch, ["7.5"])
    assert ask_number("> ", float, 0, 10) == 7.5
