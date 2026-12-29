"""Tests of the library form."""

import numpy as np
from kmeans import bytes_needed, customers, fewer_colours, groups, judge, picture


def test_only_the_chosen_colours_are_left():
    painted, colours = fewer_colours(picture(10), 8)
    assert len(np.unique(painted.reshape(-1, 3), axis=0)) <= 8 and colours.shape == (8, 3)


def test_more_colours_are_closer_to_the_photo():
    image = picture(10)
    wrong = [np.abs(fewer_colours(image, k)[0] - image).mean() for k in (2, 8, 32)]
    assert wrong[0] > wrong[1] > wrong[2]


def test_the_bytes_by_hand():
    image = np.zeros((10, 8, 3))
    assert bytes_needed(image) == 240 and bytes_needed(image, 16) == 40 + 48


def test_three_groups_of_customers():
    X = customers()
    assert max(range(2, 6), key=lambda k: judge(X, k)) == 3
    centres, member = groups(X, 3)
    assert abs(np.bincount(member) - 100).max() <= 6
    assert centres[0, 0] > centres[1, 0] > centres[2, 0]
    assert np.allclose(centres[0], X[member == 0].mean(axis=0))
