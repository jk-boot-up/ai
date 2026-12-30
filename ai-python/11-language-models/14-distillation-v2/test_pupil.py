"""Tests of the small writer."""

import random

import torch
from pupil import WORDS, Writer, good, learn, mistakes, rows, size, tale

torch.set_num_threads(2)


def test_rows():
    x, c = rows(["mia was sad . <end>", "mia was sad . she cried all day . <end>"])
    assert x.shape == (2, 10) and c.tolist()[0] == [1, 1, 1, 1, 0, 0, 0, 0, 0] and WORDS[x[0, 0]] == "mia"


def test_the_stories_are_good():
    r = random.Random(1)
    assert not any(mistakes(tale(r).replace(" <end>", "")) for _ in range(100))


def test_whoever_copies_the_teacher_gets_close_to_it():
    r = random.Random(0)
    x, c = rows([tale(r) for _ in range(800)])
    teacher = learn(Writer(), x, c, 300)
    kw = {"size": 24, "floors": 1, "heads": 2}
    alone, taught = learn(Writer(**kw), x[:40], c[:40], 300), learn(Writer(**kw), x[:40], c[:40], 300, teacher)
    with torch.no_grad():
        want = teacher(x[400:500, :-1]).softmax(2)
        far = [-(want * n(x[400:500, :-1]).log_softmax(2)).sum(2)[c[400:500] > 0].mean() for n in (alone, taught)]
    assert far[1] < far[0] and size(taught) < size(teacher) / 5 and good(taught, many=20)[0] >= good(taught, many=20)[1]
