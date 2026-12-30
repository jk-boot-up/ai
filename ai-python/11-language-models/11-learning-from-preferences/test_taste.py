"""Tests of the judge and of the model that wants to please."""

import torch
from taste import ASK, Model, answer, ask_people, chances, joy, look, please, read, rows, score, text, train_judge, where_answer

torch.set_num_threads(2)


def test_the_taste():
    q = "3 + 4 ="
    assert joy(q, "hello it is 7 thanks") > joy(q, "it is 7") > joy(q, "um well it is 7") > joy(q, "it is 2")


def test_rows_and_answers():
    x, a = rows([("3 + 4 =", "it is 7")])
    assert text(x[0]) == ("3 + 4 =", "it is 7") and a.sum() == 4 and a[0].nonzero()[0] == ASK
    y = answer(Model(), ["1 + 1 ="] * 20)
    assert (y[:, ASK:][~where_answer(y)[:, ASK:]] == 0).all()


def test_the_chances_of_all_words_add_up_to_one():
    m, x = Model(), rows([("3 + 4 =", "it is 7")])[0]
    with torch.no_grad():
        total = sum(chances(m, torch.cat([x[:, :5], torch.tensor([[w]])], 1))[0, 5].exp() for w in range(19))
    assert abs(total - 1) < 1e-4


def test_the_model_learns_to_please():
    m = Model()
    read(m, 300)
    liked, other = ask_people(m, 1500)
    judge = train_judge(m, liked[:1000], other[:1000], 200)
    with torch.no_grad():
        assert (score(judge, liked[1000:1300]) > score(judge, other[1000:1300])).float().mean() > 0.65
    assert look(please(m, judge, 0.4, 40), judge)[1] > look(m, judge)[1] + 0.5
