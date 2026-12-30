"""Tests of the page, the browser and the model. The page runs on this computer, and the answers are recorded."""

import pytest
from clerk import PEOPLE, fill_in, never_said, right, same_day
from page import SAVED, Browser, problem, start


@pytest.fixture(scope="module")
def address():
    server, a = start()
    yield a
    server.shutdown()


def test_the_page_is_careful():
    full = {"name": "A", "town": "B", "born": "1.2.2000", "card": "adult", "rules": "yes"}
    assert problem(full)[0] == "" and [problem(full | w)[0] for w in ({"born": "2000-02-01"}, {"rules": ""}, {"card": "please choose"}, {"town": ""})] == ["born", "rules", "card", "town"]


def test_the_browser_reads_and_presses(address):
    b = Browser(address)
    assert "[4] choice: Kind of card" in b.show() and "[6] button: Send" in b.show()
    b.act(1, "Ann <b>")
    assert "town is missing" in b.act(6) and b.items[0]["value"] == "Ann <b>" and b.act(4, "king") == "king cannot be chosen, only child, adult, senior" and "number 2 is still EMPTY" in b.act(1, "Bob") and b.act(99) == "there is no number 99"


def test_a_full_form_is_saved(address):
    b, n = Browser(address), len(SAVED)
    for i, v in ((1, "Ann"), (2, "1.2.2000"), (3, "Rome"), (4, "adult"), (5, "")):
        assert b.act(i, v) == "done"
    assert "on its way" in b.act(6) and len(SAVED) == n + 1


def test_dates():
    assert same_day("03.05.1988", "3.5.1988") and not same_day("5.3.1988", "3.5.1988")


def test_numbers_have_to_come_from_the_person():
    assert never_said("3.5.1988", PEOPLE[0][0]) == "" and never_said("24.12.1988", PEOPLE[0][0]) == "24" and never_said("Nora", PEOPLE[0][0]) == ""


def test_the_model_fills_in_forms(address):
    n = 0
    for wish, want in PEOPLE:
        ok, _ = fill_in(address, wish)
        n += ok and right(SAVED[-1], want)
    assert n >= 2
