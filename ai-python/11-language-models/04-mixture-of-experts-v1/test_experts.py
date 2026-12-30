"""Tests of the house."""

import numpy as np
import pytest
from experts import House, questions

X, Y, T = questions(1500)


@pytest.mark.parametrize("asked", [1, 2, 8])
def test_only_some_are_asked(asked):
    out, share, said = House(8, asked).answer(X)
    assert ((share > 0).sum(1) == asked).all() and share.sum(1) == pytest.approx(1) and out == pytest.approx((share * said).sum(1))


def test_the_slopes():
    h = House(4, 4, seed=1)
    old = h.door.copy()
    rules = h.rules.copy()

    def off(door):
        h.door, h.rules = door, rules
        return 0.5 * float(((h.answer(X[:32])[0] - Y[:32]) ** 2).mean())
    up, down = old.copy(), old.copy()
    up[2, 1] += 1e-5
    down[2, 1] -= 1e-5
    slope = (off(up) - off(down)) / 2e-5
    h.door, h.rules = old.copy(), rules.copy()
    h.learn(X[:32], Y[:32], 1, 0.001)
    assert (old[2, 1] - h.door[2, 1]) / 0.001 == pytest.approx(slope, rel=1e-3)


def test_many_are_better_than_one():
    many, one = House(8, 2), House(1, 1)
    many.learn(X, Y, 40, fair=0.3)
    one.learn(X, Y, 40)
    assert many.error(*questions(500, seed=5)[:2]) < 0.3 * one.error(*questions(500, seed=5)[:2]) and np.isfinite(many.door).all()
