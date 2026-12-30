"""Tests of keeping secrets."""

import numpy as np
import pytest
from secret import coarse, from_coins, guess_secret, hospital, off, practise, right, travel, unique, village, with_a_coin


def test_unique():
    v = {"a": np.array([1, 1, 2]), "b": np.array([1, 1, 1])}
    assert unique(v, ["a", "b"]) == pytest.approx(1 / 3) and unique(coarse(village()), ["postcode", "born", "woman"]) < unique(village(), ["postcode", "born", "woman"])


def test_more_privacy_is_less_exact_and_harder_to_guess():
    assert off(5, 240) < off(1, 240) < off(0.1, 240) and guess_secret(None) == 1 > guess_secret(5) > guess_secret(1) > guess_secret(0.1) > 0.45


def test_the_noise_has_the_right_size():
    assert off(0.5, 100, 20_000) == pytest.approx(2, rel=0.05)


def test_coins():
    rng = np.random.default_rng(0)
    truth = rng.random(100_000) < 0.2
    said = with_a_coin(truth, rng)
    assert from_coins(said) == pytest.approx(0.2, abs=0.02) and (said != truth).mean() == pytest.approx(0.25, abs=0.01)


def test_the_travelling_model_is_better_than_staying_alone():
    places, test = [hospital(60, s) for s in range(8)], hospital(4000, 77)
    alone = np.mean([right(practise(np.zeros(10), *p, 300), *test) for p in places])
    assert right(travel(places), *test) > alone + 0.02
