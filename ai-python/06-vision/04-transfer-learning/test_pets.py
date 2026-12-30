"""Tests of taking over a body."""

import pytest
import torch
from pets import SIZE, adapt, learn, many_faces, model, right, your_pets


@pytest.fixture(scope="module")
def teacher():
    net = model(10)
    learn(net, *many_faces(2000, 0), 4)
    return net


def test_pictures():
    X, y = many_faces(30, 0)
    assert X.shape == (30, 1, SIZE, SIZE) and X.min() >= 0 and X.max() <= 1 and y.max() == 9


def test_the_teacher_knows_faces(teacher):
    assert right(teacher, *many_faces(300, 1)) > 0.85


def test_a_frozen_body_does_not_change(teacher):
    new = adapt(teacher, 2)
    before = {k: v.clone() for k, v in new[0].state_dict().items()}
    learn(new, *your_pets(20, 0), 5, body=0)
    assert all(torch.equal(v, before[k]) for k, v in new[0].state_dict().items())


def test_the_teacher_stays_as_it_was(teacher):
    before = teacher[0][0].weight.clone()
    learn(adapt(teacher, 2), *your_pets(20, 0), 3)
    assert torch.equal(teacher[0][0].weight, before) and teacher[1].out_features == 10


def test_it_helps_with_few_photos(teacher):
    exam, old, zero = your_pets(500, 99), [], []
    for seed in range(3):
        few = your_pets(10, seed)
        a, b = adapt(teacher, 2, seed), model(2, seed)
        learn(a, *few, 30, body=0, seed=seed)
        learn(b, *few, 30, seed=seed)
        old.append(right(a, *exam))
        zero.append(right(b, *exam))
    assert sum(old) > sum(zero)
