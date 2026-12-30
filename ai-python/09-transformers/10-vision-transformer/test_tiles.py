"""Tests of the tiles and the viewer."""

import torch
from tiles import Viewer, cut, digits, important, learn, right


def test_cutting():
    x = torch.arange(64).view(1, 8, 8).float()
    t = cut(x)
    assert t.shape == (1, 16, 4) and t[0, 0].tolist() == [0, 1, 8, 9] and t[0, 5].tolist() == [18, 19, 26, 27]


def test_without_places_the_order_does_not_matter():
    net = Viewer(places=False).eval()
    x = torch.rand(3, 8, 8)
    z = torch.cat([x[:, 2:4], x[:, :2], x[:, 4:]], 1)
    with torch.no_grad():
        assert torch.allclose(net(x), net(z), atol=1e-4) and not torch.allclose(Viewer().eval()(x), Viewer().eval()(z), atol=1e-4)


def test_it_learns_to_read():
    torch.set_num_threads(1)
    x, y, tx, ty = digits()
    net = Viewer()
    learn(net, x, y, 10)
    assert right(net, tx, ty) > 0.9 and important(net, tx, ty).shape == (4, 4)
