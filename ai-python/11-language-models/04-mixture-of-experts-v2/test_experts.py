"""Tests of the experts in a transformer."""

import torch
from experts import Experts, Model, learn, notes, right, used

torch.set_num_threads(2)


def test_the_codes():
    x, y = notes(200)
    a = {(int(r[0]), int(v)): int(w) for r, s in zip(x, y, strict=True) for v, w in zip(r[1:], s[1:], strict=True)}
    assert all(a[int(r[0]), int(v)] == int(w) for r, s in zip(x, y, strict=True) for v, w in zip(r[1:], s[1:], strict=True))


def test_if_all_are_asked_it_is_the_plain_mixture():
    e, x = Experts(8, 3, 3, 5), torch.randn(2, 4, 8)
    share = e.door(x).softmax(2)
    want = sum(share[..., i, None] * t(x) for i, t in enumerate(e.thinkers))
    assert torch.allclose(e(x), want, atol=1e-5)


def test_only_two_work():
    all_, work = used(Model())
    assert work < 0.4 * all_


def test_it_learns():
    m = Model()
    learn(m, 500)
    assert right(m) > 0.8 and m.think.busy.min() > 0.02
