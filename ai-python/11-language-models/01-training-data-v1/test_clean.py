"""Tests of the washing line."""

import pytest
from clean import EXAM, PAGES, alike, clean, complaint, text_of, without_private


def test_taking_the_text_out():
    assert text_of("<nav>Menu</nav><p>Good <b>day</b></p><script>x()</script>") == "Good day"


@pytest.mark.parametrize("page, word", [("short", "short"), ("list", "short"), ("shouting", "shouts"), ("looping", "same"), ("german", "language"), ("bread", None)])
def test_complaints(page, word):
    why = complaint(text_of(PAGES[page]))
    assert why is None if word is None else why and word in why


def test_alike():
    assert alike("one two three four five", "one two three four five") == 1 and alike("a b c d e", "e d c b a") == 0


def test_private():
    assert without_private("ask bo@example.com, or 030 1234567 before 10") == "ask [mail], or [phone] before 10"


def test_the_whole_line():
    good, away = clean(PAGES, [EXAM])
    assert set(good) == {"bread", "bicycle", "forum"} and len(good) + len(away) == len(PAGES) and "exam" in away["exam"]
    assert "exam" in clean(PAGES, [])[0]
