"""Follows a game of noughts and crosses against a player who thinks everything through."""

import random

from noughts import Thinker, free, put, winner

BOARD = "XO..X...O"          # X is to move


def show(board: str) -> None:
    for r in range(3):
        print("  " + " ".join(board[3 * r:3 * r + 3]))


def play(thinker: Thinker, rng: random.Random, thinker_is: str) -> str:
    board, player = ".........", "X"
    while not winner(board):
        place = thinker.move(board, player) if player == thinker_is else rng.choice(free(board))
        board, player = put(board, place, player), "O" if player == "X" else "X"
    return winner(board)


def main() -> None:
    print("Your move, X")
    show(BOARD)

    print("\nThinking every move through")
    thinker = Thinker()
    for place, value in thinker.values(BOARD, "X").items():
        print(f"  place {place}: " + {1: "X will win", 0: "a draw", -1: "O will win"}[value])
    print(f"  the best move is place {thinker.move(BOARD, 'X')}, and then X threatens in two directions")

    print("\nBoth sides think")
    empty = "." * 9
    everything = Thinker(skip=False)
    value = everything.value(empty, "X")
    print(f"  from the empty board, if both play well: {'a draw' if value == 0 else value}")
    print(f"  looked at {everything.seen:,} positions")

    print("\nSkipping what cannot matter")
    clever = Thinker(skip=True)
    print(f"  the same answer: {clever.value(empty, 'X') == value}, looked at {clever.seen:,} positions")

    print("\nTwenty games against somebody who moves by chance")
    rng = random.Random(6)
    results = [play(Thinker(), rng, "O") for _ in range(20)]
    print(f"  the thinker goes second: won {results.count('O')}, draws {results.count('draw')}, lost {results.count('X')}")

    print("\nWhy chess is another matter")
    print("  noughts and crosses: fewer than 9 moves each time, 9 turns at most")
    print("  chess: about 35 moves each time, about 80 turns")


if __name__ == "__main__":
    main()
