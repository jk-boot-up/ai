"""Tests of learning directly from comparisons."""

import math

import torch
from direct import Model, ask_people, direct, joy, look, read, rows, whole

torch.set_num_threads(2)


def test_the_chance_of_an_answer_is_the_product_of_its_words():
    m, (x, _) = Model(), rows([("3 + 4 =", "it is 7")])
    with torch.no_grad():
        p = m(x).softmax(2)[0]
        by_hand = math.prod(p[i - 1, x[0, i]].item() for i in range(4, 8))
        assert abs(whole(m, x).exp().item() - by_hand) < 1e-6


def test_it_begins_without_a_lead_and_the_old_model_stays():
    m = Model()
    liked, other = ask_people(m, 80)
    before = [p.clone() for p in m.parameters()]
    _, history = direct(m, liked, other, steps=3)
    assert abs(history[0] - math.log(2)) < 1e-4 and all(torch.equal(a, b) for a, b in zip(before, m.parameters(), strict=True))


def test_people_are_happier_afterwards():
    m = Model()
    read(m, 300)
    liked, other = ask_people(m, 1000)
    new, _ = direct(m, liked, other, steps=100)
    assert look(new, m)[0] > look(m, m)[0] + 0.5 and joy("1 + 1 =", "it is 2") > 0
