"""Tests of the restaurant. They use the recorded answers."""

from kitchen import MEANT, NAMES, NUMBERS, by_meaning, by_words, careful, score, second_look, together


def test_words_find_every_number():
    assert score(by_words, NUMBERS) == len(NUMBERS) and score(by_words, MEANT) < score(by_meaning, MEANT)


def test_together_everything_is_on_the_list():
    assert all(sorted(together(q)) == list(range(len(NAMES))) for q, _ in MEANT)


def test_the_waiter_only_changes_the_order():
    q = MEANT[0][0]
    assert sorted(second_look(q, [3, 1, 0])) == [0, 1, 3]


def test_the_second_look_helps():
    assert score(careful, MEANT + NUMBERS) > score(together, MEANT + NUMBERS)
