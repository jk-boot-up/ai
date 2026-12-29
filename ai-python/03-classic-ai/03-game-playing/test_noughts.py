"""Tests: the thinker never loses, whatever the other side does."""

import pytest
from noughts import Thinker, free, put, winner


def test_winner():
    assert winner("XXX.OO...") == "X"
    assert winner("O..XO.X.O") == "O"
    assert winner("XOXXOOOXX") == "draw"
    assert winner("." * 9) is None


def test_a_taken_place_is_refused():
    with pytest.raises(ValueError):
        put("X........", 0, "O")


def test_wins_at_once_and_blocks():
    assert Thinker().move("XX.OO....", "X") == 2
    assert Thinker().move("XX..O....", "O") == 2


@pytest.mark.parametrize("board", ["X...O....", "XO..X...O", "X.......O", ".X..O...."])
def test_skipping_changes_nothing(board):
    player = "X" if board.count("X") == board.count("O") else "O"
    plain, clever = Thinker(skip=False), Thinker(skip=True)
    assert plain.values(board, player) == clever.values(board, player)
    assert clever.seen < plain.seen


def test_never_loses_as_second_player():
    thinker, answers = Thinker(), {}

    def every_game(board):
        for place in free(board):
            after = put(board, place, "X")
            assert winner(after) != "X"
            if winner(after):
                continue
            if after not in answers:
                answers[after] = thinker.move(after, "O")
            reply = put(after, answers[after], "O")
            if not winner(reply):
                every_game(reply)

    every_game("." * 9)
    assert answers
