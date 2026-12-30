"""Tests of the calculation."""

import pytest
from fits import COMPUTERS, GB, MODELS, Computer, Model, as_text, at_most, fits, largest, needs

M = Model("test", 1, 10, 100)


def test_the_size_of_the_file():
    assert M.file(8) == GB and M.file(4) == GB / 2


def test_the_conversation_grows_evenly():
    assert M.talk(1) == 4000 and M.talk(10) == 10 * M.talk(1)


def test_what_fits():
    assert fits(M, Computer("a", 2, 1, 0), 8, 0) and not fits(M, Computer("a", 1.2, 1, 0), 8, 0) and Computer("a", 1, 1, 5).free == 0


def test_speed():
    assert at_most(M, Computer("a", 9, 50, 0), 8, 0) == pytest.approx(50) and at_most(M, Computer("a", 1, 50, 1, 2), 8, 0) == pytest.approx(2)


def test_more_memory_never_hurts():
    names = ["none"] + [m.name for m in MODELS]
    best = [names.index(largest(Computer("x", g, 100, 5))) for g in range(4, 80, 4)]
    assert best == sorted(best) and best[0] == 0 and best[-1] == 5


def test_larger_models_need_more_and_are_slower():
    sizes, pace = [needs(m) for m in MODELS], [at_most(m, COMPUTERS[3]) for m in MODELS]
    assert sizes == sorted(sizes) and pace == sorted(pace, reverse=True)


def test_the_model_has_the_last_word():
    assert as_text([("user", "hi"), ("assistant", "yes"), ("user", "why")]) == "<user>hi</user><assistant>yes</assistant><user>why</user><assistant>"
