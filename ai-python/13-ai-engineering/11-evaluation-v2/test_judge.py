"""Tests of the examiner. They use the recorded answers."""

import pytest
from judge import ANSWERS, PERSON, agreement, by_feeling, by_place, luck, marks, with_the_solution


def test_half_of_the_answers_are_wrong():
    assert sum(PERSON) == len(ANSWERS) / 2


def test_agreement():
    assert agreement([True, False], [True, False]) == 1 and agreement([True, False] * 5, [False, True] * 5) == -1 and agreement([True] * 10, [True, False] * 5) == 0


def test_the_solution_helps():
    assert agreement(marks(with_the_solution), PERSON) > agreement(marks(by_feeling), PERSON) and agreement(marks(with_the_solution), PERSON) > 0.6


def test_places():
    first, same = by_place()
    assert 0 <= first <= 16 and 0 <= same <= 8


def test_luck():
    assert luck(10, 10) == pytest.approx(1) and luck(153, 96) < 0.001 < 0.3 < luck(12, 8)
