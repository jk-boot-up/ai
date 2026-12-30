"""Tests of the notes."""

import numpy as np
import pytest
from memory import Model, room, write


def test_the_same_points_with_and_without_notes():
    m, text = Model(), [1, 7, 3, 9, 9, 2]
    memory = []
    m.read(text[:3], memory)
    m.read(text[3:5], memory)
    assert m.read(text[5:], memory) == pytest.approx(m.read(text))


@pytest.mark.parametrize("seed", range(3))
def test_the_same_text(seed):
    m = Model(seed=seed)
    assert write(m, [1, 2, 3], 15, True)[0] == write(m, [1, 2, 3], 15, False)[0]


def test_a_new_word_costs_little():
    _, work = write(Model(), list(np.arange(50)), 5, True)
    assert work[1] < work[0] / 20 and work[4] < work[1] * 1.1


def test_the_room():
    m, memory = Model(size=16, heads=2, floors=2), []
    m.read([1, 2, 3, 4], memory)
    assert room(memory) == 2 * 2 * 4 * 16
