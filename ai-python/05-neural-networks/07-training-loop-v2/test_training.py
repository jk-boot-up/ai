"""Tests of the loop, and of stopping and going on."""

import pytest
import torch
from training import Reader, Trainer, examine, loaders


def test_the_piles_do_not_overlap():
    piles = [set(d.dataset.indices) for d in loaders()]
    assert [len(p) for p in piles] == [1197, 300, 300] and len(set.union(*piles)) == 1797


def test_it_learns():
    learn, watch, _ = loaders()
    torch.manual_seed(0)
    t = Trainer(Reader())
    for _ in range(8):
        t.one_round(learn)
    assert t.history[-1] < t.history[0] / 3 and examine(t.net, watch)[1] > 0.9


def test_going_on_is_the_same_as_never_stopping():
    def rounds(trainer, n, seed):
        data, *_ = loaders(seed=seed)
        for _ in range(n):
            trainer.one_round(data)
    torch.manual_seed(0)
    whole = Trainer(Reader())
    rounds(whole, 2, 1)
    stored = whole.store()
    rounds(whole, 2, 2)
    other = Trainer(Reader())
    other.load(stored)
    rounds(other, 2, 2)
    assert other.round == 4 and other.history == pytest.approx(whole.history)
    assert all(torch.equal(a, b) for a, b in zip(whole.net.parameters(), other.net.parameters(), strict=True))


def test_the_table_of_mistakes():
    _, _, exam = loaders()
    _, right, table = examine(Reader(), exam)
    assert table.sum() == 300 and table.diagonal().sum() / 300 == pytest.approx(right)
