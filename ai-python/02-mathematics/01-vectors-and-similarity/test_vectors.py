"""Tests of the dot product, the length, the distance and the angle."""

import math

import numpy as np
import pytest
from vectors import cosine, distance, dot, length, most_alike


def test_dot_length_and_distance():
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    assert length([3, 4]) == 5
    assert distance([1, 1], [4, 5]) == 5


def test_different_lengths_are_refused():
    with pytest.raises(ValueError):
        dot([1], [1, 2])


def test_cosine_knows_the_three_special_cases():
    assert cosine([1, 2], [10, 20]) == pytest.approx(1)
    assert cosine([1, 0], [0, 5]) == 0
    assert cosine([1, 2], [-2, -4]) == pytest.approx(-1)


def test_the_length_does_not_matter_for_the_cosine():
    a, b = [2.0, 3.0, 1.0], [1.0, 0.0, 4.0]
    assert cosine(a, b) == pytest.approx(cosine([7 * x for x in a], b))


def test_a_vector_of_zeros_has_no_direction():
    with pytest.raises(ValueError):
        cosine([0, 0], [1, 1])


def test_the_same_as_numpy():
    rng = np.random.default_rng(0)
    for _ in range(20):
        a, b = rng.normal(size=(2, 8)).tolist()
        assert dot(a, b) == pytest.approx(np.dot(a, b))
        assert -1 <= cosine(a, b) <= 1
        assert math.isclose(distance(a, b), np.linalg.norm(np.subtract(a, b)))


def test_the_most_alike_comes_first():
    people = {"a": [1.0, 0.0], "b": [5.0, 1.0], "c": [0.0, 1.0]}
    assert [name for name, _ in most_alike("a", people)] == ["b", "c"]
