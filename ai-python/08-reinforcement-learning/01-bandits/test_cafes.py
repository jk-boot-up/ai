"""Tests of the guests."""

import numpy as np
import pytest
from cafes import GUESTS, year


@pytest.mark.parametrize("name", GUESTS)
def test_everybody_goes_out_every_day_and_tries_all(name):
    g, missed = year(GUESTS[name], 200, 0)
    assert g.visits.sum() == 200 and g.visits.min() >= 1 and (np.diff(missed) >= 0).all()


def test_nothing_is_missed_if_all_are_the_same():
    assert year(GUESTS["curious"], 100, 0, (0.5, 0.5))[1][-1] == 0


def test_thinking_ahead_beats_loyalty():
    end = {n: np.mean([year(k, 500, s)[1][-1] for s in range(60)]) for n, k in GUESTS.items()}
    assert end["imaginative"] < end["loyal"] and end["imaginative"] < end["hopeful"]
