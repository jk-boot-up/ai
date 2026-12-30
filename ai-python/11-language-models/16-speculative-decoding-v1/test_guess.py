"""Tests of helper and master."""

import numpy as np
import pytest
from guess import WORDS, Counted, agreement, alone, check, together

START = ["the", "old", "man"]


def test_the_chances():
    p = Counted(3).chances(START)
    assert p.sum() == pytest.approx(1) and len(p) == len(WORDS) and (p > 0).all()


@pytest.mark.parametrize("seed", [0, 1])
def test_the_result_has_the_chances_of_the_master(seed):
    r = np.random.default_rng(seed)
    p, q = r.dirichlet(np.ones(5)), r.dirichlet(np.ones(5))
    got, good = np.zeros(5), 0
    for g in r.choice(5, 40_000, p=q):
        ok, w = check(p, q, int(g), r)
        got[w] += 1
        good += ok
    assert got / 40_000 == pytest.approx(p, abs=0.012) and good / 40_000 == pytest.approx(agreement(p, q), abs=0.012)


def test_whoever_is_his_own_helper_is_always_right():
    big = Counted(2)
    text, counted = together(big, Counted(2), START, 50, np.random.default_rng(0), 4)
    assert big.asked == 10 and len(text) == 53 and counted == 40


def test_fewer_calls():
    a, b = Counted(3), Counted(3)
    alone(a, START, 100, np.random.default_rng(0))
    together(b, Counted(1), START, 100, np.random.default_rng(0))
    assert a.asked == 100 and b.asked < 60
