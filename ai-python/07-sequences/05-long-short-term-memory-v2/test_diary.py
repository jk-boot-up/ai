"""Tests of the library form."""

import torch
from diary import Reader, dream, learn, town, windows, wrong_by


def test_windows_fit_together():
    s = torch.arange(20.0)
    X, y = windows(s, 5, every=1)
    assert X.shape == (15, 5, 1) and X[3, :, 0].tolist() == [3, 4, 5, 6, 7] and y[3] == 8


def test_the_town_sleeps_at_night():
    use = town(24 * 14)
    assert use[4::24].mean() < use[19::24].mean()


def test_the_gru_is_smaller():
    a, b = (sum(p.numel() for p in Reader(k).parameters()) for k in ("gru", "lstm"))
    assert a < b


def test_it_is_better_than_yesterday():
    use = town(24 * 7 * 14)
    X, y = windows(use[:2000], 48)
    A, b = windows(use[2000:], 48)
    net = Reader("lstm")
    learn(net, X, y, rounds=10)
    assert wrong_by(net, A, b) < (A[:, -24, 0] - b).abs().mean()
    assert dream(net, use[:48], 5).shape == (5,)
