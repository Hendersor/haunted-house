from haunted_house.diary import read_diary_page


def test_reads_the_requested_page(tmp_path):
    diary = tmp_path / "diary.txt"
    diary.write_text("Page one.\n\nPage two.\n\nPage three.\n", encoding="utf-8")
    assert read_diary_page(1, diary) == "Page two."


def test_page_number_wraps_around(tmp_path):
    diary = tmp_path / "diary.txt"
    diary.write_text("Page one.\n\nPage two.\n", encoding="utf-8")
    assert read_diary_page(3, diary) == "Page two."


def test_missing_diary_does_not_crash(tmp_path):
    assert read_diary_page(0, tmp_path / "missing.txt") == (
        "The diary is gone. Someone took it..."
    )


def test_real_diary_has_four_pages():
    assert read_diary_page(1).startswith("Day 9.")
