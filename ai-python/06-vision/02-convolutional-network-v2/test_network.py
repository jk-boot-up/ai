"""Tests of the library form."""

import pytest
import torch
from network import important, learn, moved_digits, reader, right, shake


@pytest.fixture(scope="module")
def trained():
    X, y, X_new, y_new = moved_digits()
    net = reader()
    learn(net, X, y, rounds=8)
    return net, X_new, y_new


def test_it_reads(trained):
    assert right(*trained) > 0.93


def test_shaking_keeps_the_shape_and_no_shaking_changes_nothing():
    X = moved_digits()[0][:5]
    g = torch.Generator().manual_seed(0)
    assert shake(X, g).shape == X.shape and not torch.equal(shake(X, g), X)
    assert torch.allclose(shake(X, g, 0, 0, 0), X, atol=1e-5)


def test_empty_corners_are_not_important(trained):
    net, X_new, y_new = trained
    i = int((X_new[:, 0, :3, :3].amax((1, 2)) == 0).nonzero()[0])
    assert abs(important(net, X_new[i], int(y_new[i]))[0, 0]) < 1e-5
