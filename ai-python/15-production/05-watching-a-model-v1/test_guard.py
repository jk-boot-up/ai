"""Tests of the guard."""

import numpy as np
import pytest
from guard import Guard, Model, false_alarms, shift, week


@pytest.fixture(scope="module")
def past():
    parts = [week(w) for w in range(8)]
    return np.concatenate([a for a, _ in parts]), np.concatenate([b for _, b in parts])


def test_nothing_changed_means_zero():
    a = np.random.default_rng(0).normal(size=1000)
    assert shift(a, a) == pytest.approx(0) and shift(a, a + 1) > shift(a, a + 0.3) > 0


def test_the_guard_names_the_right_column(past):
    g = Guard(past[0])
    assert g.alarm(week(12)[0]) == [] and g.alarm(week(22)[0]) == ["age"]


def test_a_silent_change_hurts_without_an_alarm(past):
    m = Model().learn(*past)
    assert Guard(week(29)[0]).alarm(week(30)[0]) == [] and m.right(*week(29)) - m.right(*week(30)) > 0.1


def test_learning_again_helps():
    x, y = week(31, 2000)
    assert Model().learn(x, y).right(*week(35, 2000)) > Model().learn(*week(1, 2000)).right(*week(35, 2000)) + 0.1


def test_few_numbers_make_a_nervous_guard(past):
    g = Guard(past[0])
    assert false_alarms(g, 30, 60) > false_alarms(g, 500, 60) == 0
