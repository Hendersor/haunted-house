from main import normalize_command


def test_normalize_command_cleans_space_and_case():
    assert normalize_command("  GO North  ") == "go north"


def test_normalize_command_turns_walk_into_go():
    assert normalize_command("walk north") == "go north"
