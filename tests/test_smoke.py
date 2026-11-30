from main import main


def test_main_prints_greeting(capsys):
    main()
    output = capsys.readouterr().out
    assert "haunted-house" in output
