"""Tests of the untangling."""

import pytest
import torch
from untangle import THINGS, Helper, Narrow, alike, own_unit, scenes, switch


@pytest.fixture(scope="module")
def ready():
    net = Narrow().learn()
    return net, Helper(6).learn(net), scenes(3000, 9)


def test_alike_knows_the_same_and_the_foreign():
    x = scenes(2000)
    a = alike(x, x)
    assert torch.allclose(a.diag(), torch.ones(len(THINGS)), atol=1e-4) and float((a - torch.eye(len(THINGS))).max()) < 0.15


def test_the_helper_untangles(ready):
    net, helper, x = ready
    with torch.no_grad():
        h = net.units(x)
        assert len(own_unit(helper.calls(h), x)) >= 9 > 3 > len(own_unit(h, x))


def test_one_knob_takes_away_one_thing(ready):
    net, helper, x = ready
    with torch.no_grad():
        own = own_unit(helper.calls(net.units(x)), x)
    t = next(iter(own))
    one = torch.zeros(1, len(THINGS))
    one[0, THINGS.index(t)] = 0.8
    assert net.back(net.units(one))[0, THINGS.index(t)] > 0.5 and switch(net, helper, one, own[t], 0)[0, THINGS.index(t)] < 0.2
