"""Tests: the exact line is the best one, and walking downhill arrives at it."""

import random

import numpy as np
import pytest
from line import Line, downhill, exact, explained, loss


@pytest.fixture
def data():
    rng = random.Random(1)
    x = [rng.uniform(20, 150) for _ in range(40)]
    return x, [2.5 * v + 10 + rng.gauss(0, 12) for v in x]


def test_points_on_a_line_are_hit():
    line = exact([1, 2, 3], [5, 7, 9])
    assert line.slope == pytest.approx(2) and line.start == pytest.approx(3)
    assert explained(line, [1, 2, 3], [5, 7, 9]) == pytest.approx(1)


def test_the_same_as_numpy(data):
    slope, start = np.polyfit(*data, 1)
    assert exact(*data).slope == pytest.approx(slope) and exact(*data).start == pytest.approx(start)


def test_no_other_line_is_better(data):
    best = exact(*data)
    for ds in (-0.1, 0, 0.1):
        for db in (-3, 0, 3):
            assert loss(Line(best.slope + ds, best.start + db), *data) >= loss(best, *data)


def test_downhill_arrives_and_never_climbs(data):
    lines = downhill(*data)
    losses = [loss(line, *data) for line in lines]
    assert all(b <= a + 1e-9 for a, b in zip(losses, losses[1:], strict=False))
    assert lines[-1].slope == pytest.approx(exact(*data).slope, rel=1e-6)


def test_the_average_explains_nothing(data):
    mean = sum(data[1]) / len(data[1])
    assert explained(Line(0, mean), *data) == pytest.approx(0)


def test_equal_sizes():
    with pytest.raises(ValueError):
        exact([5, 5], [1, 2])
