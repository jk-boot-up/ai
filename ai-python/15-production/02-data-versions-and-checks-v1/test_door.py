"""Tests of the guard at the door."""

import pytest
from door import Archive, Rules, at_the_door, compare, day

GOOD = [r for d in range(1, 5) for r in day(d)]
RULES = Rules(GOOD)
ROW = GOOD[0]


def test_good_rows_come_in():
    assert at_the_door(GOOD, RULES)["outside"] == [] and at_the_door(day(3), RULES)["stop"] is False


@pytest.mark.parametrize("change, why", [({"price": 350.0}, "price is out of range"), ({"kind": None}, "kind is missing"), ({"kind": "car"}, "kind is unknown"), ({"extra": 1}, "columns")])
def test_faults_are_named(change, why):
    assert RULES.faults({**ROW, **change}) == [why]


def test_the_same_row_twice():
    assert at_the_door([ROW, ROW], RULES)["why"] == {"seen twice": 1}


def test_the_bad_till_is_caught():
    d = at_the_door(day(5), RULES)
    assert d["stop"] and {r["till"] for r in d["outside"]} == {3}


def test_the_archive_forgets_nothing():
    a = Archive()
    x, y = a.keep(day(1), "one"), a.keep(day(2), "two")
    assert x != y and a.fetch(x) == day(1) and a.keep(day(1), "again") == x and len(a.box) == 2 and len(a.history) == 3


def test_compare():
    assert compare([{"id": 1, "a": 1}, {"id": 2, "a": 1}], [{"id": 2, "a": 5}, {"id": 3, "a": 1}]) == {"new": 1, "gone": 1, "changed": 1}
