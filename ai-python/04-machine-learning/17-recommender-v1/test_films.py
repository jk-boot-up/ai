"""Tests of both ways."""

import numpy as np
import pytest
from demo import STARS, cinema
from films import Tastes, by_friends, similar


def test_same_and_opposite_taste():
    a = np.array([5.0, 4, 1, 2])
    assert similar(a, a) == pytest.approx(1) and similar(a, 6 - a) == pytest.approx(-1)


def test_strict_people_can_have_the_same_taste():
    assert similar(np.array([5.0, 4, 3]), np.array([3.0, 2, 1])) == pytest.approx(1)


def test_without_common_films_there_is_nothing_to_say():
    assert similar(np.array([5.0, np.nan]), np.array([np.nan, 3.0])) == 0


def test_anna_gets_the_space_film():
    assert by_friends(STARS, 0, 1) > 4 > 2.5 > by_friends(STARS, 0, 4)


def test_hidden_tastes_beat_the_averages():
    full, seen = cinema(150, 40, 0.3, seed=1)
    hidden = np.isnan(seen)
    wrong = np.abs(Tastes().fit(seen).stars() - full)[hidden].mean()
    assert wrong < 0.8 * np.abs(np.nanmean(seen, axis=0) - full)[hidden].mean()


def test_the_stars_stay_between_one_and_five():
    s = Tastes(1).fit(STARS).stars()
    assert s.min() >= 1 and s.max() <= 5 and not np.isnan(s).any()
