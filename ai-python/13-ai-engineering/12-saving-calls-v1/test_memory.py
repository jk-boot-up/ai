"""Tests of the counter."""

import pytest
from memory import ASKED, MEANING, Memory, Model, Similar, alike, day, price, tidy, wrong


def test_every_question_has_one_meaning():
    assert len(MEANING) == sum(map(len, ASKED.values())) and all(tidy(q) in MEANING for q in day(200))


def test_a_question_is_paid_for_once():
    m = Memory(Model(), tidy)
    assert m.ask("Is there wifi?") == m.ask("is there  WIFI") == "wifi" and m.model.calls == 1


def test_letter_by_letter_is_too_strict():
    m = Memory(Model())
    m.ask("Is there wifi?"), m.ask("is there wifi")
    assert m.model.calls == 2


def test_the_least_used_has_to_go():
    m = Memory(Model(), tidy, room=2)
    for q in ("is there wifi", "is there parking", "is there wifi", "can i print here"):
        m.ask(q)
    assert list(m.known) == ["is there wifi", "can i print here"]


def test_answers_go_off():
    m = Memory(Model(), tidy, keep=2)
    for _ in range(4):
        m.ask("is there wifi")
    assert m.model.calls == 2


@pytest.mark.parametrize("a, b, x", [("a b", "a b", 1), ("a b", "c", 0), ("a b c", "a b d", 0.5)])
def test_alike(a, b, x):
    assert alike(a, b) == x


def test_too_generous_goes_wrong():
    q = day(300)
    assert wrong(Memory(Model(), tidy), q) == 0 < wrong(Similar(Model(), 0.5), q)


def test_price():
    assert price(1, 100, 5, True) == price(1, 100, 5, False) == 105 and price(11, 100, 5, True) == pytest.approx(255)
