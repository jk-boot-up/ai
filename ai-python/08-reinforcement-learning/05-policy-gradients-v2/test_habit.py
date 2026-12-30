"""Tests of the library form."""

import torch
from habit import Boat, learn_boat, learn_pole, network, step, still_to_come


def test_still_to_come():
    assert still_to_come(torch.tensor([[1.0, 0], [0, 2]]), 0.5).tolist() == [[1, 1], [0, 2]]


def test_a_good_action_becomes_more_likely():
    net, s = network(4, 3), torch.ones(1, 4)
    way = torch.optim.SGD(net.parameters(), 0.1)
    before = net(s).softmax(1)[0, 2].item()
    step(net, way, s, torch.tensor([2]), torch.tensor([1.0]), 0)
    assert net(s).softmax(1)[0, 2].item() > before


def test_the_boat_stays_on_the_river():
    s, a, pay = Boat(20).play(network(11, 3))
    assert s.shape == (20, 20, 11) and s.sum(2).unique().tolist() == [1] and a.max() <= 2 and pay.max() <= 1


def test_it_learns():
    torch.set_num_threads(1)
    _, earned, doubt = learn_boat()
    assert sum(earned[-5:]) / 5 > 12 and doubt[-1] < doubt[0]
    assert max(learn_pole(20)) > 60
