"""Tests of the guard."""

import numpy as np
from guard import alarms, compare, detective, orders, report


def test_quiet_weeks_stay_quiet():
    before = orders(3000, 0)
    assert sum(bool(alarms(compare(before, orders(1000, s)))) for s in range(1, 41)) == 0


def test_each_change_is_found_in_the_right_column():
    before = orders(3000, 0)
    assert alarms(compare(before, orders(1000, 5, "younger"))) == ["age"] and alarms(compare(before, orders(1000, 6, "fashion"))) == ["colour"]


def test_only_the_detective_finds_what_is_hidden():
    before, now = orders(1000, 0), orders(1000, 7, "hidden")
    assert alarms(compare(before, now)) == [] and detective(before, now) > 0.6 > 0.56 > detective(before, orders(1000, 8))


def test_new_words_do_not_break_it():
    before, now = orders(500, 0), orders(500, 1)
    now.loc[:200, "colour"] = "green"
    assert "colour" in alarms(compare(before, now)) and np.isfinite(compare(before, now)["p"]).all()


def test_report(tmp_path):
    t = report(orders(600, 0), {"a": orders(600, 1), "b": orders(600, 2, "younger")}, tmp_path / "r.html")
    assert list(t["verdict"]) == ["all quiet", "have a look"] and "<table" in (tmp_path / "r.html").read_text()
