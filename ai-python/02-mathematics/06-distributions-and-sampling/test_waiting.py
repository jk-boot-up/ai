"""Tests of the shape, the two numbers that describe it, and the draws."""

import numpy as np
import pytest
from waiting import bell, draw, share_within, spread_of_averages, summary, trips


@pytest.fixture
def rng():
    return np.random.default_rng(0)


def test_summary():
    assert summary(np.array([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])) == (5.0, 2.0)
    assert summary(np.array([3.0, 3.0])) == (3.0, 0.0)


def test_trips_have_the_known_mean_and_deviation(rng):
    mean, deviation = summary(trips(100_000, rng))
    assert mean == pytest.approx(30, abs=0.05)
    assert deviation == pytest.approx(np.sqrt(10 * 4 / 12), abs=0.02)


def test_the_sum_of_ten_waits_is_nearly_a_bell(rng):
    many = trips(100_000, rng)
    assert share_within(many, 1) == pytest.approx(0.68, abs=0.01)
    assert share_within(many, 2) == pytest.approx(0.95, abs=0.01)
    heights, edges = np.histogram(many, bins=30, density=True)
    middle = (edges[1:] + edges[:-1]) / 2
    assert np.abs(heights - bell(middle, *summary(many))).max() < 0.01


def test_the_bell_has_an_area_of_one():
    x = np.linspace(-10, 10, 10_001)
    assert np.trapezoid(bell(x, 0, 1), x) == pytest.approx(1)


def test_four_times_the_answers_halve_the_error(rng):
    assert spread_of_averages(16, 20_000, rng) == pytest.approx(spread_of_averages(4, 20_000, rng) / 2, rel=0.05)


def test_draws_follow_the_chances(rng):
    counts = draw({"a": 0.7, "b": 0.0, "c": 0.3}, 50_000, rng)
    assert sum(counts.values()) == 50_000 and counts["b"] == 0
    assert counts["a"] / 50_000 == pytest.approx(0.7, abs=0.01)
    with pytest.raises(ValueError):
        draw({"a": 0.5}, 10, rng)
