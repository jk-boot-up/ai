"""Tests of the training."""

import torch
from train import Model, Training, book, pace, pieces, surprise, write

torch.set_num_threads(2)
TEXT = book()[:60_000]
T = pieces(TEXT, 400)
IDS = torch.tensor(T.encode(TEXT).ids)


def small(**kw):
    return Model(400, 32, 1, 2, 32, 0.0, **kw)


def test_nothing_gets_lost():
    assert T.decode(IDS.tolist()) == TEXT


def test_the_pace():
    p = [pace(i, 300) for i in range(300)]
    assert p[0] < p[25] < p[50] and p[50] == max(p) and p[299] < 0.1 * p[50]


def test_several_small_handfuls_are_like_one_large_one():
    a, b = Training(small(), IDS, 20, 8, 1), Training(small(), IDS, 20, 8, 4)
    a.go(1)
    b.go(1)
    for p, q in zip(a.model.parameters(), b.model.parameters(), strict=True):
        assert torch.allclose(p, q, atol=2e-4)


def test_saving_and_going_on(tmp_path):
    a = Training(small(), IDS, 40)
    a.go(10)
    a.save(tmp_path / "x.pt")
    end = a.go(20)
    b = Training(small(seed=5), IDS, 40)
    b.load(tmp_path / "x.pt")
    assert b.step == 10 and b.go(20) == end


def test_it_learns():
    m = small()
    before = surprise(m, IDS[-3000:])
    Training(m, IDS[:-3000], 150).go(150)
    assert surprise(m, IDS[-3000:]) < before - 1.2 and write(m, T, "The").startswith("The")
