"""Tests of the library form."""

import torch
from door import Squeezer, digits, dirty, learn, off

torch.set_num_threads(1)
X, Y, TX, TY = digits()


def test_the_shapes():
    net = Squeezer(3)
    assert net.pack(TX[:5]).shape == (5, 3) and net(TX[:5]).shape == (5, 64)


def test_dirt():
    z = dirty(TX, 0.3, torch.Generator().manual_seed(0))
    assert z.min() >= 0 and z.max() <= 1 and off(z, TX) > 0.1


def test_it_cleans():
    net, g = Squeezer(24), torch.Generator().manual_seed(1)
    learn(net, X, 30, noise=0.35)
    z = dirty(TX, 0.35, g)
    with torch.no_grad():
        assert off(net(z), TX) < 0.75 * off(z, TX)
