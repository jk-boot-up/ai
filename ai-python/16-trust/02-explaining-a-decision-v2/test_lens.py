"""Tests of the lens."""

import numpy as np
import pytest
from lens import NOISE, Lens, by_floor, flats, orders


@pytest.fixture(scope="module")
def ready():
    return Lens(*flats()), flats(300, 2)[0]


def test_the_shares_add_up_exactly(ready):
    m, t = ready
    assert np.allclose(m.base + m.shares(t).sum(axis=1), m.model.predict(t), atol=1e-3)


def test_noise_counts_for_little(ready):
    m, t = ready
    a = m.for_everybody(t)
    assert a.index[0] == "size" and a[NOISE].max() < a["size"] / 20


def test_the_floor_depends_on_the_lift(ready):
    (low, high), (low2, high2) = by_floor(*ready, True), by_floor(*ready, False)
    assert high > low and high2 < low2


def test_the_leak_is_at_the_top():
    m = Lens(*flats(800, 0, leak=True))
    assert m.for_everybody(flats(200, 1, leak=True)[0]).index[0] == "insurance"


def test_orders():
    assert orders(4) == 24
