"""Tests of helper and master for stories."""

import random

import torch
from guess import NUMBER, Counter, Writer, alone, copied, learn, tale, together

torch.set_num_threads(2)
R = random.Random(0)
TEXTS = [tale(R) for _ in range(500)]
BIG, SMALL = Writer(), Writer(24, 1, 2)
learn(BIG, TEXTS, 200)
learn(SMALL, TEXTS, 150)
START = [NUMBER["one"]]


def test_the_likeliest_words_stay_the_same():
    for s in ("one", "mia", "a", "tom"):
        a = alone(Counter(BIG), [NUMBER[s]], torch.Generator(), 0)
        assert together(Counter(BIG), Counter(SMALL), [NUMBER[s]], torch.Generator(), 0)[0] == a == copied(Counter(BIG), [NUMBER[s]])[0]


def test_the_first_word_has_the_chances_of_the_master():
    g, n = torch.Generator().manual_seed(0), 1500
    p = Counter(BIG)([NUMBER["mia"], NUMBER["was"]], 1.0)[-1]
    got = torch.zeros(len(p))
    for _ in range(n):
        got[together(Counter(BIG), Counter(SMALL), [NUMBER["mia"], NUMBER["was"]], g, ahead=1, most=3)[0][2]] += 1
    assert (got / n - p).abs().max() < 0.05


def test_fewer_calls():
    m = Counter(BIG)
    x, tried, counted = together(m, Counter(SMALL), START, torch.Generator().manual_seed(0))
    assert m.calls < 0.7 * (len(x) - 1) and 0 < counted <= tried
