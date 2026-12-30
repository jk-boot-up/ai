"""Follows a network that teaches itself a game in which stones fall into columns and three in a row win."""

import copy
import random

import torch
from game import EMPTY, HEIGHT, WIDTH, Brain, drop, match, moves, school, think


def show(b: tuple[int, ...], me: str, other: str) -> None:
    for r in range(HEIGHT):
        print("  " + " ".join({1: me, -1: other, 0: "."}[x] for x in b[r * WIDTH : (r + 1) * WIDTH]))


def main() -> None:
    torch.set_num_threads(1)
    brain = Brain()
    new = copy.deepcopy(brain)
    r = random.Random(0)

    def chance(b: tuple[int, ...]) -> int:
        return r.choice(moves(b))

    def gut(who: Brain):
        return lambda b: max(moves(b), key=lambda c: who.guess(b)[0][c])
    print("Two answers from one look")
    hopes, win = brain.guess(EMPTY)
    print(f"  {sum(p.numel() for p in brain.parameters()):,} weights; the four columns {', '.join(f'{h:.0%}' for h in hopes)}; who wins: {win:+.2f}")
    print("  its gut feeling against chance: won {}, {} draws, lost {}".format(*match(gut(brain), chance, 100)))

    print("\nIt teaches itself")
    h = school(brain)
    print(f"  6 rounds with 20 games each against itself; surprise {h[0]:.2f} -> {h[-1]:.2f}")
    print("  its gut feeling against chance: won {}, {} draws, lost {}".format(*match(gut(brain), chance, 100)))
    print("  and as the second player:       won {2}, {1} draws, lost {0}".format(*match(chance, gut(brain), 100)))

    print("\nThinking makes it stronger")
    b = EMPTY
    for c in (1, 0, 2):
        b = drop(b, c)
    show(b, "O", "X")
    print("  O must stop three in a row at the bottom")
    print(f"  gut feeling: {', '.join(f'{p:.0%}' for p in brain.guess(b)[0])}")
    for tries in (10, 100):
        print(f"  after {tries:>3} tries: {', '.join(f'{p:.0%}' for p in think(brain, b, tries))}")

    print("\nBefore and after")
    for name, who in (("the untrained one", new), ("the trained one", brain)):
        rr = random.Random(1)
        w, d, lost = match(lambda b, p=who, q=rr: q.choices(range(WIDTH), think(p, b, 15, q))[0], chance, 40)
        print(f"  {name:<18} with a little thinking: won {w}, {d} draws, lost {lost}")


if __name__ == "__main__":
    main()
