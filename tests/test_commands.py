from haunted_house.commands import normalize_command
from haunted_house.rooms import make_lock


def test_normalize_command_cleans_space_and_case():
    assert normalize_command("  GO North  ") == "go north"


def test_normalize_command_turns_walk_into_go():
    assert normalize_command("walk north") == "go north"


def test_make_lock_remembers_its_item():
    library_lock = make_lock("key")
    crypt_lock = make_lock("book")
    assert library_lock({"key"}) is True
    assert library_lock(set()) is False
    assert crypt_lock({"key"}) is False
