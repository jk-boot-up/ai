"""Tests of the help desk."""

import pytest
from desk import ASKED, FOREIGN, HOUSE, Desk, grade, really_there, words


@pytest.mark.parametrize("question, page", ASKED)
def test_every_answer_is_a_real_quotation(question, page):
    a = Desk(HOUSE, 0).answer(question)
    assert really_there(a, HOUSE)


def test_most_answers_are_right_and_little_is_invented():
    right, wrong, made_up = grade(Desk(HOUSE))
    assert right >= 10 and wrong <= 1 and made_up <= 1


def test_without_a_limit_it_always_says_something():
    assert grade(Desk(HOUSE, 0))[2] == len(FOREIGN)


def test_a_changed_word_is_noticed():
    a = Desk(HOUSE).answer("when are the bins emptied")
    assert really_there(a, HOUSE) and not really_there({**a, "text": a["text"].replace("Tuesday", "Friday")}, HOUSE) and not really_there({"text": "x", "source": None}, HOUSE)


def test_a_new_page_is_known_at_once():
    assert Desk({**HOUSE, "Pool": "The pool is closed."}).answer("where is the pool")["source"] == "Pool"


def test_small_words_do_not_count():
    assert words("Where is the KEY?") == ["key"] and Desk(HOUSE).answer("what is it")["source"] is None
