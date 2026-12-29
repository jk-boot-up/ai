"""Tests of the walk downhill."""

import pytest
from descent import descend, loss_slope, profit


def test_finds_the_best_price():
    walk = descend(loss_slope, 1.0, 0.01)
    assert walk.ended == "arrived"
    assert walk.places[-1] == pytest.approx(3, abs=1e-3)
    assert profit(3) == 80 == max(profit(p / 100) for p in range(0, 600))


def test_the_slope_is_the_slope_of_the_loss():
    for price in (0.5, 2.0, 4.4):
        assert loss_slope(price) == pytest.approx((-profit(price + 1e-6) + profit(price - 1e-6)) / 2e-6, abs=1e-4)


def test_every_careful_step_makes_it_better():
    places = descend(loss_slope, 1.0, 0.01).places
    assert all(profit(b) > profit(a) for a, b in zip(places, places[1:], strict=False))


def test_starting_at_the_best_place_needs_no_step():
    assert descend(loss_slope, 3.0, 0.01).steps == 0


def test_the_length_of_the_step_decides():
    assert descend(loss_slope, 1.0, 0.0001).ended == "too slow"
    assert descend(loss_slope, 1.0, 0.06).ended == "ran away"
    assert descend(loss_slope, 1.0, 0.025).steps == 1


def test_it_ends_in_the_nearest_valley():
    slope = lambda x: 4 * x**3 - 12 * x + 2
    assert descend(slope, -3.0, 0.01).places[-1] < 0 < descend(slope, 3.0, 0.01).places[-1]
