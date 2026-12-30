"""Tests of the small world."""

import torch
from world import World, film, find, learn, off, paint, plan_ahead, really

torch.set_num_threads(2)


def test_the_ball_is_found_again():
    where = torch.tensor([[2.0, 3.0], [5.5, 8.2]])
    assert torch.allclose(find(paint(where)), where, atol=0.12)


def test_nobody_leaves_the_room():
    _, _, where = film(100, 40)
    assert where.min() >= 1.5 - 1e-4 and where.max() <= 9.5 + 1e-4


def test_the_film_and_the_rules_agree():
    _, push, where = film(1, 10, seed=3)
    speed = where[0, 1] - where[0, 0]
    end = really(where[0, 1], speed, push[0, 1:9])
    assert torch.allclose(end, where[0, 9], atol=1e-3)


def test_it_learns_to_dream():
    net = World()
    before = off(net, 4)[3]
    learn(net, 300)
    assert off(net, 4)[3] < 0.6 * before
    x, push, _ = film(1, 5)
    assert plan_ahead(net, x, push, 9.0, tries=20).shape == (6,)
