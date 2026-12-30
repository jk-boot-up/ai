"""Tests of the exam."""

import numpy as np
import pytest
from exam import ANSWERS, NEW, OLD, agrees, best_of, between, by_subject, careful, contains, exactly, luck, misled, only_one, sit


def test_the_exam_measures_the_skill():
    assert sit(OLD, 40_000).mean() == pytest.approx(sum(OLD.values()) / 4, abs=0.01) and by_subject(sit(NEW, 40_000))["returns"] == pytest.approx(0.62, abs=0.02)


def test_more_questions_mislead_less():
    assert misled(4, 300) > misled(400, 300)


def test_only_one():
    a, b = np.array([1, 1, 0, 0], bool), np.array([1, 0, 1, 1], bool)
    assert only_one(a, b) == (1, 2)


def test_luck():
    a = np.zeros(20, bool)
    assert luck(a, ~a) < 0.001 and luck(a, a) == 1


def test_the_truth_lies_between():
    inside = [low <= 0.07 <= high for low, high in (between(sit(OLD, 400, s, 0), sit(NEW, 400, s, 1), 300) for s in range(60))]
    assert np.mean(inside) > 0.85


@pytest.mark.parametrize("want, got, person", ANSWERS)
def test_the_careful_examiner(want, got, person):
    assert careful(want, got) == person


def test_simple_examiners_are_worse():
    assert agrees(exactly) < agrees(contains) < agrees(careful) == len(ANSWERS)


def test_the_best_of_many_was_lucky():
    assert np.mean([a - b for a, b in (best_of(50, seed=s) for s in range(20))]) > 0.04
