"""Tests of the team."""

import numpy as np
import pytest
from team import Wire, alone, in_a_ring, lesson, seconds, share_the_examples, share_the_layers, start, through_a_boss

X, Y = lesson(96)
W = start((16, 12, 8, 1))


def test_the_direction_is_right():
    def loss(w):
        a = np.maximum(0, np.maximum(0, X @ w[0]) @ w[1]) @ w[2]
        return ((a - Y) ** 2).mean() / 2
    e, g = 1e-6, alone(W, X, Y)
    for k in range(3):
        a, b = [m.copy() for m in W], [m.copy() for m in W]
        a[k][2, 0] += e
        b[k][2, 0] -= e
        assert g[k][2, 0] == pytest.approx((loss(a) - loss(b)) / (2 * e), abs=1e-6)


@pytest.mark.parametrize("n", [1, 2, 3, 4, 8])
@pytest.mark.parametrize("way", [in_a_ring, through_a_boss])
def test_together_is_the_same_as_alone(n, way):
    assert all(np.allclose(a, b) for a, b in zip(alone(W, X, Y), share_the_examples(W, X, Y, n, way)[0], strict=True))


def test_everybody_gets_the_sum():
    parts, wire = [np.arange(10.0) * k for k in range(5)], Wire()
    assert all((p == np.arange(10.0) * 10).all() for p in in_a_ring(parts, wire)) and wire.numbers == 2 * 4 * 10


def test_in_the_ring_nobody_is_overloaded():
    a, b = Wire(), Wire()
    parts = [np.ones(800) for _ in range(8)]
    through_a_boss(parts, a), in_a_ring(parts, b)
    assert a.numbers == b.numbers and max(a.busiest.values()) == 8 * max(b.busiest.values())


def test_the_assembly_line():
    g, wire = share_the_layers(W, X, Y)
    assert all(np.allclose(a, b) for a, b in zip(alone(W, X, Y), g, strict=True)) and wire.numbers == 2 * 96 * (12 + 8)


def test_it_gets_faster_but_not_for_ever():
    t = [seconds(n) for n in (1, 2, 4, 8, 64)]
    assert t == sorted(t, reverse=True) and seconds(1) / seconds(64) < 6
