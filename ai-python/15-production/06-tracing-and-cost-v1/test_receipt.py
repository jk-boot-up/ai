"""Tests of the receipt."""

import numpy as np
import pytest
from receipt import TooExpensive, Trace, answer, lines, many, model


def test_steps_know_what_is_inside_them():
    t = Trace()
    with t.step("a"):
        t.wait(1)
        with t.step("b"):
            t.wait(2)
    a = t.done[0]
    assert a.took == 3 and a.inside[0].took == 2 and [s.name for s in a.all()] == ["a", "b"] and not t.open


def test_cost_adds_up():
    t = Trace()
    with t.step("a"):
        model(t, "m", 1000, 100)
        model(t, "m", 2000, 0)
    assert t.done[0].cost == pytest.approx(3.5) and t.done[0].own == 0


def test_a_failed_step_is_closed_all_the_same():
    t = Trace()
    with pytest.raises(ValueError), t.step("a"):
        t.wait(1)
        raise ValueError
    assert t.done[0].ended == 1 and not t.open


def test_the_purse():
    with pytest.raises(TooExpensive):
        answer(Trace(), np.random.default_rng(0), 0.1)
    free, tight = many(200), many(200, 10)
    assert free[1] == 0 < tight[1] and max(s.cost for s in tight[0]) < max(s.cost for s in free[0])


def test_the_receipt_has_a_line_for_each_step():
    q = answer(Trace(), np.random.default_rng(3))
    assert len(lines(q)) == len(q.all()) and lines(q)[1].startswith("  search")
