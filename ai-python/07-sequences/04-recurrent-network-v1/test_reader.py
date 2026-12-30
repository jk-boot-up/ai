"""Tests of the reader."""

import numpy as np
import pytest
from reader import BagOfWords, Reader, opinions

DATA = opinions(600, 0)
WORDS = sorted({w for s, _ in DATA for w in s})


def test_the_slopes_by_trying():
    net, (s, y) = Reader(WORDS, 5), DATA[0]

    def loss():
        p = net.likes(s)
        return -np.log(p if y else 1 - p)
    g, _ = net.slopes(s, y)
    for k, v in g.items():
        i = np.unravel_index(np.abs(v).argmax(), v.shape)
        net.p[k][i] += 1e-6
        up = loss()
        net.p[k][i] -= 2e-6
        down = loss()
        net.p[k][i] += 1e-6
        assert v[i] == pytest.approx((up - down) / 2e-6, rel=1e-3)


def test_the_order_matters_only_for_the_reader():
    net = Reader(WORDS)
    a, b = "the film was not good".split(), "not the film was good".split()
    assert net.likes(a) != net.likes(b) and sorted(a) == sorted(b)


def test_the_reader_beats_the_bag():
    new, bag, net = opinions(200, 1), BagOfWords(WORDS), Reader(WORDS)
    bag.fit(DATA)
    net.fit(DATA)
    assert net.right(new) > 0.9 > bag.right(new)
