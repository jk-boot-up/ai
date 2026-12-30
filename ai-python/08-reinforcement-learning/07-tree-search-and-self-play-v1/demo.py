"""Follows a player who knows only the rules, and becomes unbeatable by playing against itself."""

import random

from game import EMPTY, Learner, match, moves, think


def show(b: str) -> None:
    for i in (0, 3, 6):
        print(f"  {' '.join(b[i : i + 3])}")


def main() -> None:
    r = random.Random(0)

    def chance(b: str) -> int:
        return r.choice(moves(b))
    print("Only the rules")
    print("  two random players, 1,000 games: X wins {}, {} draws, O wins {}".format(*match(chance, chance, 1000)))

    print("\nPlay against yourself")
    learner = Learner()
    done = 0
    for games in (0, 200, 1000, 5000, 20_000):
        learner.play_against_yourself(games - done)
        done = games
        _, _, lost = match(learner.choose, chance, 300)
        won, _, _ = match(chance, learner.choose, 300)
        print(f"  after {games:>6,} games: knows {len(learner.value):>5,} positions, loses {lost + won:>3} of 600 against chance")
    print("  against itself, 100 games: {} : {} draws : {}".format(*match(learner.choose, learner.choose, 100)))

    print("\nWhat it has found out")
    print("  how good is the first move?")
    for i in (0, 3, 6):
        print("  " + "  ".join(f"{learner.of(EMPTY[:k] + 'X' + EMPTY[k + 1 :]):.2f}" for k in range(i, i + 3)))

    print("\nThink ahead by trying")
    b = "XX.OO...."
    show(b)
    move, visits = think(b, 400, random.Random(1))
    print("  X to move, 400 tries: " + ", ".join(f"place {i + 1}: {v}" for i, v in visits.items()))
    print(f"  so it takes place {move + 1}")

    print("\nHow long should it think")
    for tries in (10, 50, 400):
        rr = random.Random(2)
        won, draws, lost = match(learner.choose, lambda b, t=tries, q=rr: think(b, t, q)[0], 40)
        print(f"  {tries:>3} tries for each move, playing second against the unbeatable one: {won} lost, {draws} draws, {lost} won")


if __name__ == "__main__":
    main()
