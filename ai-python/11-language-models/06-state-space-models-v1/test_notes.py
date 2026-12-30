"""Tests of the notes."""

import numpy as np
import pytest
from notes import all_at_once, fading, melody, read_back, take_notes


def test_fading_by_hand():
    assert fading(np.array([1.0, 0, 0]), 0.5).tolist() == [0.5, 0.25, 0.125]


@pytest.mark.parametrize("keep", [0.1, 0.9, 0.999])
def test_both_ways_are_the_same(keep):
    x = np.random.default_rng(0).normal(size=500)
    assert all_at_once(x, keep) == pytest.approx(fading(x, keep), abs=1e-9)


def test_the_first_number_is_the_average():
    x = np.random.default_rng(1).normal(2, 1, 400)
    assert take_notes(x, 8)[0] == pytest.approx(x.mean(), abs=0.03)


def test_a_larger_note_is_more_exact():
    m, t = melody(600), (np.arange(600) + 0.5) / 600
    off = [np.abs(read_back(take_notes(m, s), t) - m).mean() for s in (4, 12, 28)]
    assert off[0] > off[1] > off[2] and off[2] < 0.05 and take_notes(m, 12).shape == take_notes(m[:50], 12).shape
