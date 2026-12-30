"""Tests of the big hall."""

import numpy as np
from hall import BIG, CENTRE, LAPTOP, SMALL, chips_for_one_copy, copies, desks, fits, split, visitors_for_one_copy, words_a_second


def test_what_fits():
    assert fits(SMALL, LAPTOP) and not fits(BIG, CENTRE) and chips_for_one_copy(SMALL, LAPTOP) == 1


def test_the_group_is_large_enough():
    n = chips_for_one_copy(BIG, CENTRE)
    assert n * CENTRE.room > BIG.size and n in (2, 4, 8, 16) and visitors_for_one_copy(BIG, CENTRE, n, 8000) > 0


def test_shared_tables_give_the_same_result():
    rng = np.random.default_rng(1)
    w, x = rng.normal(size=(30, 7)), rng.normal(size=7)
    for chips in (1, 2, 4, 7):
        assert np.allclose(split(w, x, chips)[0], w @ x) and sum(split(w, x, chips)[1]) == w.size


def test_more_visitors_need_more_chips():
    assert copies(BIG, CENTRE, 1000, 8000)[1] > copies(BIG, CENTRE, 100, 8000)[1] >= 8 and copies(BIG, CENTRE, 1000, 2000)[1] < copies(BIG, CENTRE, 1000, 8000)[1]


def test_speed():
    assert words_a_second(BIG, CENTRE, 16) == 2 * words_a_second(BIG, CENTRE, 8)


def test_the_right_desk_saves_reading():
    q = ["the same long beginning|a", "the same long beginning|b", "another beginning|c"]
    assert desks(q, 2, True) == 4 + 1 + 1 + 2 + 1 and desks(q, 2, False) > desks(q, 2, True)
