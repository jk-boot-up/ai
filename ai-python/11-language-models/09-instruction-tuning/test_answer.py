"""Tests of reading and answering."""

import torch
from answer import NAMES, NUMBER, WHO, Model, books, go_on, lessons, read, right, teach

torch.set_num_threads(2)


def test_the_books_contain_no_questions():
    t = " ".join(books(200))
    assert "question" not in t and "?" not in t and all(w in NUMBER for w in t.split())


def test_the_lessons():
    pairs = dict(lessons(["mia"]))
    assert pairs["question : where does mia live ? answer :"] == f"{WHO['mia']['city']} <end>" and len(pairs) == 3


def test_it_answers_about_people_it_was_never_asked_about():
    m, texts = Model(), books(1500)
    read(m, texts, 400)
    assert right(m, NAMES) < 0.3
    teach(m, lessons(NAMES[:10]), texts)
    assert right(m, NAMES[:10]) > 0.9 and right(m, NAMES[10:]) > 0.6 and len(go_on(m, lessons(["mia"])[0][0]).split()) == 1
