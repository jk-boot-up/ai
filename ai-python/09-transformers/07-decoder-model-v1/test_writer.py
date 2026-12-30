"""Tests of the writer."""

import random

import numpy as np
import pytest
from writer import NUMBER, Writer, learn, makes_sense, tale, write


def test_the_stories():
    r = random.Random(0)
    for _ in range(30):
        s = tale(r)
        assert makes_sense(s.replace(" <end>", "")) and all(w in NUMBER for w in s.split())
    assert not makes_sense("mia had a red kite . one day mia lost the ball .")


def test_the_slopes():
    w, rng = Writer(8, 1), np.random.default_rng(0)
    x, y = rng.integers(0, len(NUMBER), (2, 5)), rng.integers(0, len(NUMBER), (2, 5))
    _, g = w.slopes(x, y)
    for k, p in w.all().items():
        i = np.unravel_index(np.abs(g[k]).argmax(), p.shape)
        old = p[i]
        p[i] = old + 1e-5
        up = w.slopes(x, y)[0]
        p[i] = old - 1e-5
        down = w.slopes(x, y)[0]
        p[i] = old
        assert g[k][i] == pytest.approx((up - down) / 2e-5, rel=1e-4), k


def test_it_learns_to_write():
    r = random.Random(0)
    w = Writer()
    h = learn(w, [tale(r) for _ in range(300)], 200)
    q = random.Random(1)
    assert h[-1] < 0.8 < h[0] and sum(makes_sense(write(w, "lea", q)) for _ in range(20)) >= 14
