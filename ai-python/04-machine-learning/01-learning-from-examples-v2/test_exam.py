"""Tests of the library form."""

import numpy as np
from exam import five_exams, learners, marks, pick_apples


def test_apples_are_repeatable():
    a, b = pick_apples(50, 1), pick_apples(50, 1)
    assert np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1])


def test_learning_by_heart_looks_better_than_it_is():
    result = marks(*pick_apples(600, 2))
    known, new = result["by heart"]
    assert known > 0.97 and new < 0.9
    line_known, line_new = result["a straight line"]
    assert abs(line_known - line_new) < 0.08 and line_new > new


def test_every_model_beats_always_the_same():
    result = marks(*pick_apples(600, 2))
    assert result["always the same"][1] < min(result["by heart"][1], result["a straight line"][1])


def test_five_exams():
    X, y = pick_apples(200, 3)
    for model in learners().values():
        scores = five_exams(model, X, y)
        assert len(scores) == 5 and 0 <= scores.min() <= scores.max() <= 1
