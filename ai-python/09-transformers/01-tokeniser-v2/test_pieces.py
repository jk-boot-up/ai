"""Tests of the library form."""

import pytest
from pieces import book, handful, shown, train, with_frame


@pytest.fixture(scope="module")
def t():
    return train(book(500), 380)


@pytest.mark.parametrize("s", ["the old baker.", "Käse & 日本 🙂", "  two  spaces "])
def test_nothing_gets_lost(t, s):
    assert t.decode(t.encode(s).ids) == s


def test_the_size(t):
    assert t.get_vocab_size() == 380 and t.token_to_id("<pad>") == 0


def test_frequent_words_are_one_piece(t):
    assert shown(t, "carried the")[-1] == "_the"


def test_a_handful(t):
    with_frame(t)
    ids, mask = handful(t, ["the", "the old baker baked"])
    assert len(ids[0]) == len(ids[1]) and ids[0][-1] == 0 and mask[0][:3] == [1, 1, 1] and mask[0][3] == 0
