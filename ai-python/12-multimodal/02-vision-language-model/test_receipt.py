"""Tests of the receipts."""

import torch
from receipt import ASKS, GOODS, LETTERS, NOT_THERE, Reader, learn, receipts, reply, right, write

torch.set_num_threads(2)


def test_the_answers_are_right():
    _, a, texts = receipts(200)
    for answers, rows in zip(a.tolist(), texts, strict=True):
        cost = {r[:3]: int(r[3:]) for r in rows}
        assert answers == [*(cost.get(g, NOT_THERE) for g in GOODS), cost["SUM"], len(rows) - 1]
        assert cost["SUM"] == sum(v for k, v in cost.items() if k != "SUM")


def test_the_questions_do_not_see_each_other():
    m, (x, _, _) = Reader(), receipts(3)
    alone, all_ = m(x, torch.full((3, 1), 4)), m(x, torch.arange(10).expand(3, -1))
    assert torch.allclose(alone[:, 0], all_[:, 4], atol=1e-4)


def test_all_letters_have_fifteen_dots_and_are_different():
    assert all(len(v) == 15 for v in LETTERS.values()) and len(set(LETTERS.values())) == len(LETTERS) and write(["TEA  5"]).shape == (36, 24)


def test_it_learns():
    m = Reader()
    learn(m, 500)
    r = right(m)
    assert r["price"] > 0.8 and r["not on it"] > 0.7 and reply(m, receipts(1)[0][0], ASKS[9]).isdigit()
