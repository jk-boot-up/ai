"""Tests of the shop."""

import numpy as np
from films import best, bought_together, hidden_tastes, hide_one, hit_rate, popular, shop
from scipy.sparse import csr_matrix


def test_bought_together_by_hand():
    table = csr_matrix(np.array([[1.0, 1, 0], [1, 1, 0], [1, 0, 0], [0, 0, 1]]))
    score = bought_together(table)
    assert score[2, 1] > 0 == score[2, 2]


def test_nobody_is_offered_what_they_have():
    table = shop(100, 40)
    lists = best(popular(table), table, 5)
    assert not any(table[p, t] for p in range(100) for t in lists[p])


def test_exactly_one_thing_is_hidden():
    table = shop(100, 40)
    rest, who, what = hide_one(table)
    assert table.nnz - rest.count_nonzero() == len(who)
    assert all(table[p, t] == 1 and rest[p, t] == 0 for p, t in zip(who, what, strict=True))


def test_personal_lists_find_more_than_popular_ones():
    rest, who, what = hide_one(shop(seed=1))
    marks = [hit_rate(best(way(rest), rest), who, what) for way in (popular, bought_together, hidden_tastes)]
    assert marks[1] > marks[0] + 0.1 and marks[2] > marks[0] + 0.1
