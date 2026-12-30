"""Tests of the bank."""

import numpy as np
import pytest
from loans import Clerk, audit, fair_limits, old_decisions, people, profit

OLD, NOW = people(8000), people(8000, 5)


def gap(yes):
    a = audit(yes, NOW)
    return a["hill"]["good"] - a["valley"]["good"]


def test_both_parts_pay_back_equally_often():
    p = people(100_000, 9)
    assert abs(p["pays"][p["valley"]].mean() - p["pays"][~p["valley"]].mean()) < 0.02


def test_old_injustice_is_learned():
    assert gap(Clerk(["savings", "income", "valley"]).learn(OLD, old_decisions(OLD)).points(NOW) > 0.5) > 0.2


def test_the_street_gives_the_group_away():
    assert gap(Clerk(["savings", "income", "street"]).learn(OLD, old_decisions(OLD)).points(NOW) > 0.5) > 0.2


def test_the_right_question_closes_most_of_the_gap():
    assert abs(gap(Clerk(["savings", "income", "valley"]).learn(OLD, OLD["pays"]).points(NOW) > 0.6)) < 0.08


def test_fair_limits():
    a = audit(fair_limits(NOW["savings"], NOW, 0.7), NOW)
    assert a["hill"]["good"] == pytest.approx(0.7, abs=0.01) and a["valley"]["good"] == pytest.approx(0.7, abs=0.01)


def test_profit():
    p = {"pays": np.array([True, True, False, False])}
    assert profit(np.array([True, False, True, False]), p) == -25
