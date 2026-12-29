"""Tests of the surprise, its average, and the best order of questions."""

import random

import pytest
from questions import average_questions, best_questions, cross_entropy, entropy, information

REAL = {"dog": 0.5, "cat": 0.25, "horse": 0.125, "owl": 0.125}


def test_information():
    assert information(1) == 0 and information(0.5) == 1 and information(1 / 1024) == 10
    with pytest.raises(ValueError):
        information(0)


def test_two_independent_surprises_add_up():
    assert information(0.5 * 0.25) == information(0.5) + information(0.25)


def test_entropy():
    assert entropy(REAL) == 1.75
    assert entropy({"a": 0.25, "b": 0.25, "c": 0.25, "d": 0.25}) == 2
    assert entropy({"a": 1.0, "b": 0.0}) == 0


def random_chances(rng, n):
    weights = [rng.random() + 0.01 for _ in range(n)]
    return {str(i): w / sum(weights) for i, w in enumerate(weights)}


def test_the_questions_are_close_to_the_limit_and_never_below():
    rng = random.Random(1)
    for n in range(2, 30):
        chances = random_chances(rng, n)
        average = average_questions(chances, best_questions(chances))
        assert entropy(chances) - 1e-9 <= average < entropy(chances) + 1


def test_no_answer_path_is_the_beginning_of_another():
    paths = list(best_questions(random_chances(random.Random(2), 20)).values())
    assert not any(a != b and b.startswith(a) for a in paths for b in paths)


def test_a_wrong_belief_is_never_better():
    rng = random.Random(3)
    for _ in range(50):
        truth, belief = random_chances(rng, 6), random_chances(rng, 6)
        assert cross_entropy(truth, belief) >= entropy(truth) - 1e-12
        assert cross_entropy(truth, truth) == pytest.approx(entropy(truth))
