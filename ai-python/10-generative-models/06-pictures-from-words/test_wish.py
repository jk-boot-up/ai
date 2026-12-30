"""Tests of wishes and pictures."""

import torch
from wish import CLEAN, EVERY, SECRET, Painter, all_wishes, learn, numbers, paint, picture, recognise, text

torch.set_num_threads(1)


def test_wishes():
    known, new = all_wishes(False), all_wishes(True)
    assert len(known) == 100 and len(new) == 20 and not set(known) & set(new) and all((c, s) in SECRET for c, s, _ in new)
    assert text(known[0]) == "a red square at the top left" and numbers([text(known[0]), ""]).shape == (2, 7)


def test_every_wish_has_its_own_picture():
    assert recognise(CLEAN) == EVERY and recognise(torch.rand(3, len(CLEAN[0]))) == [None] * 3
    assert picture(EVERY[0]).view(9, 9, 3)[8, 8].tolist() == [1, 1, 1]


def test_it_draws_what_it_is_told():
    net = Painter()
    learn(net, 1200)
    w = all_wishes(False)
    got = recognise(paint(net, [text(v) for v in w]))
    assert sum(a == b for a, b in zip(got, w, strict=True)) >= 85
