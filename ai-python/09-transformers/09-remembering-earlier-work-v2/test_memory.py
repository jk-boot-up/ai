"""Tests of the notebook."""

import pytest
import torch
from memory import Model, Notebook, megabytes, write

X = torch.randint(100, (3, 12), generator=torch.Generator().manual_seed(1))


@pytest.mark.parametrize("shared", [8, 4, 1])
def test_the_same_points(shared):
    m = Model(shared=shared)
    notes = m.notebooks(3)
    with torch.no_grad():
        m(X[:, :11], notes)
        assert torch.allclose(m(X[:, 11:], notes), m(X), atol=1e-4)


def test_the_same_texts():
    m = Model()
    assert torch.equal(write(m, X, 30)[0], write(m, X, 30, False)[0])


def test_the_notebook():
    n = Notebook(2, 4, 10, 8)
    n.add(torch.ones(2, 4, 3, 8), torch.ones(2, 4, 3, 8))
    k, _ = n.add(torch.full((2, 4, 1, 8), 5.0), torch.zeros(2, 4, 1, 8))
    assert k.shape == (2, 4, 4, 8) and k[0, 0, :, 0].tolist() == [1, 1, 1, 5]


def test_megabytes():
    assert megabytes(1, 1, 1, 500_000) == 2 and megabytes(32, 8, 128, 100) == megabytes(32, 32, 128, 100) / 4
