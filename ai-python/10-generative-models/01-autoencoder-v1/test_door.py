"""Tests of the squeezer."""

import numpy as np
import pytest
from door import Squeezer, digits, learn, off

X, _, TX, _ = digits()


def test_the_shapes():
    s = Squeezer(5)
    assert s.pack(TX[:7]).shape == (7, 5) and s.unpack(s.pack(TX[:7])) == pytest.approx(s.both(TX[:7]))


def test_the_slopes():
    s = Squeezer(3, inner=6)
    _, g = s.slopes(X[:4])
    for p, d in zip(s.W + s.b, g, strict=True):
        i = np.unravel_index(np.abs(d).argmax(), d.shape)
        old = p[i]
        p[i] = old + 1e-6
        up = s.slopes(X[:4])[0]
        p[i] = old - 1e-6
        down = s.slopes(X[:4])[0]
        p[i] = old
        assert d[i] == pytest.approx((up - down) / 2e-6, rel=1e-4)


def test_it_learns_and_a_wider_door_is_better():
    marks = []
    for door in (2, 16):
        s = Squeezer(door)
        learn(s, X, 20)
        marks.append(off(s, TX).mean())
    assert marks[1] < marks[0] < off(Squeezer(2), TX).mean()
