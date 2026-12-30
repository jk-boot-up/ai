"""Tests of the layers."""

import pytest
import torch
from friends import Attention, Average, both_ways, guess_interests, new_friends, school


def test_every_friendship_once():
    pairs, _, _ = school(90)
    assert (pairs[0] < pairs[1]).all() and len({tuple(p) for p in pairs.T.tolist()}) == pairs.shape[1]


def test_the_average_is_that_of_a_full_table():
    pairs, x, _ = school(60)
    edges = both_ways(pairs, 60)
    A = torch.zeros(60, 60)
    A[edges[0], edges[1]] = 1
    layer = Average(6, 4)
    assert torch.allclose(layer(x, edges), A / A.sum(1, keepdim=True) @ layer.weigh(x), atol=1e-5)


def test_the_shares_add_up():
    pairs, x, _ = school(60)
    edges = both_ways(pairs, 60)
    layer = Attention(6, 6)
    total = torch.zeros(60).index_add_(0, edges[0], layer.shares(x, edges))
    assert total.tolist() == pytest.approx([1] * 60)


def test_friends_help():
    pairs, x, y = school()
    known = torch.arange(600) < 60
    assert guess_interests(Average, pairs, x, y, known) > guess_interests(Average, pairs, x, y, known, alone=True) + 0.05


def test_new_friends():
    pairs, x, _ = school()
    before, after = new_friends(pairs, x)
    assert after > max(before, 0.6)
