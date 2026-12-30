"""Tests of the tiny assistant."""

import pytest
import torch
from assistant import END, ME, NAMES, SHY, YOU, Assistant, Tokeniser, chat, exam, lessons, library, read, tune, village

torch.set_num_threads(2)


@pytest.fixture(scope="module")
def ready():
    world = village()
    text = library(world)
    m = Assistant(Tokeniser(text))
    read(m, text)
    tune(m, lessons(world), text)
    return world, m


def test_nothing_gets_lost_in_the_pieces():
    t = Tokeniser(library(village(), 300), 60)
    s = f"{YOU} What does Anna do?{ME}"
    assert t.decode(t.encode(s)) == s and len(t.encode("The house of Anna is red.")) < 20


def test_it_cannot_see_the_future():
    m = Assistant(Tokeniser(library(village(), 300)))
    a, b = torch.tensor([[5, 6, 7, 8]]), torch.tensor([[5, 6, 9, 9]])
    assert torch.allclose(m(a)[:, :2], m(b)[:, :2], atol=1e-5)


def test_the_lessons_end():
    talks = lessons(village())
    assert len(talks) == 32 * 6 + 8 * 2 + 12 * 6 and all(a.endswith(END) for _, a in talks)
    assert not any(n in q and "house" not in q for n in SHY for q, _ in talks)


def test_it_answers_what_nobody_had_asked(ready):
    world, m = ready
    assert exam(m, world, NAMES[:8]) > 0.9 and exam(m, world, SHY) > 0.6
    assert "do not know" in chat(m, "What does Quinn do?")
