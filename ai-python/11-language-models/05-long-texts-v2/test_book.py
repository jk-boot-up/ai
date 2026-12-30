"""Tests of the reader."""

import torch
from book import Reader, learn, register, right, turn

torch.set_num_threads(2)


def test_the_answer_is_in_the_text():
    x, y = register(50, 6, 20)
    assert x.shape == (50, 44) and y.shape == (50, 6)
    for row, answers in zip(x.tolist(), y.tolist(), strict=True):
        for name, a in zip(row[33::2], answers, strict=True):
            assert row[row.index(name) + 1] == a + 40 and row.index(name) < 31


def test_squeezing():
    x = torch.randn(1, 1, 8, 16)
    assert torch.allclose(turn(x, 2.0)[..., 4, :], turn(x[..., 2:5, :].roll(0), 1.0)[..., 2, :], atol=1e-5)


def test_a_large_window_changes_nothing():
    m, (x, _) = Reader(), register(4, 6, 10)
    a = m(x)
    m.window = 100
    assert torch.allclose(a, m(x), atol=1e-5)


def test_it_finds_things_again():
    m = Reader()
    learn(m, 400, (32,), 0.006)
    assert right(m, 32) > 0.8
