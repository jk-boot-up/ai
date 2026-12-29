"""Tests of the measured slopes against the ones that are known exactly."""

import math

import pytest
from slopes import chain, gradient, hill, slope, valley


@pytest.mark.parametrize(("f", "exact"), [(lambda x: 5.0, lambda x: 0), (lambda x: 3 * x, lambda x: 3), (lambda x: x * x, lambda x: 2 * x), (math.sin, math.cos), (math.exp, math.exp)])
def test_known_slopes(f, exact):
    for x in (-2.0, 0.0, 0.7, 3.0):
        assert slope(f, x) == pytest.approx(exact(x), abs=1e-6)


def test_the_lowest_place_is_flat():
    assert slope(hill, 3) == pytest.approx(0, abs=1e-9)
    assert gradient(valley, [0, 0]) == pytest.approx([0, 0], abs=1e-9)


def test_the_gradient_has_one_slope_for_each_direction():
    assert gradient(valley, [2, 1]) == pytest.approx([4, 6])
    assert gradient(lambda p: sum(p), [1.0] * 7) == pytest.approx([1] * 7)


def test_the_point_is_not_changed():
    point = [2.0, 1.0]
    gradient(valley, point)
    assert point == [2.0, 1.0]


def test_against_the_gradient_is_down():
    point = [2.0, 1.0]
    east, north = gradient(valley, point)
    assert valley([2 - 0.01 * east, 1 - 0.01 * north]) < valley(point) < valley([2 + 0.01 * east, 1 + 0.01 * north])


def test_the_chain_rule():
    x = 0.4
    assert chain(math.cos(x * x), 2 * x) == pytest.approx(slope(lambda v: math.sin(v * v), x), abs=1e-6)
