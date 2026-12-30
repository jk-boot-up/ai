"""Follows a dog, a man and a bite, and the question of who did what to whom."""

import numpy as np
from places import WORDS, clocks, meaning, points, turn


def main() -> None:
    a, b = "the dog bites the man", "the man bites the dog"
    print("Who bites whom")
    print(f"  {a}\n  {b}")
    print(f"  without places, bites sees the same in both: {np.allclose(meaning(a, 'none'), meaning(b, 'none'))}")

    print("\nJust number the places")
    print("  1, 2, 3 ... 1,000: the numbers get so large that they drown out the words")

    print("\nThe hands of many clocks")
    c = clocks(100)
    print("  place      " + "".join(f"{p:>7}" for p in (0, 1, 2, 10, 50)))
    for i, name in ((0, "fast"), (4, "slower"), (10, "slow")):
        print(f"  {name:<10} " + "".join(f"{c[p, i]:>7.2f}" for p in (0, 1, 2, 10, 50)))
    print(f"  no number is larger than {np.abs(c).max():.0f}, and no two places are the same: {len(np.unique(c.round(6), axis=0)) == 100}")
    near = c @ c.T
    print(f"  how alike: neighbours {near[20, 21]:.1f}, five apart {near[20, 25]:.1f}, forty apart {near[20, 60]:.1f}")

    print("\nNow it can tell")
    print(f"  with clocks, bites sees the same in both: {np.allclose(meaning(a, 'clocks'), meaning(b, 'clocks'))}")

    print("\nTurn the words themselves")
    X = np.array([WORDS[w] for w in a.split()])
    t = turn(X, np.arange(5))
    print(f"  a turned word stays equally long: {np.allclose(np.linalg.norm(t, axis=1), np.linalg.norm(X, axis=1))}")
    for kind in ("clocks", "turned"):
        same = np.allclose(points(X, kind), points(X, kind, start=50))
        print(f"  {kind:<7} the looks are the same if the sentence stands fifty places later: {same}")
    print("  the word the (first) and the word the (fourth): "
          f"{points(X, 'none')[0, 3]:.1f} without places, {points(X, 'turned')[0, 3]:.1f} turned; with itself {points(X, 'turned')[0, 0]:.1f}")


if __name__ == "__main__":
    main()
