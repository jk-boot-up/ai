"""Follows a hasty helper and a thorough master, who write a story together."""

import numpy as np
from guess import NUMBER, WORDS, Counted, agreement, alone, check, together


def main() -> None:
    big, small = Counted(3), Counted(1)
    start = ["the", "old", "man"]
    print("The master alone")
    text = alone(big, start, 40, np.random.default_rng(1))
    print(f"  {' '.join(text[:22])} ...")
    print(f"  40 words, and {big.asked} calls of the master")

    print("\nWho thinks what comes next")
    p, q = big.chances(start), small.chances(start)
    for w in ("went", "had", "was", "gave"):
        print(f"  the old man {w:<5} master {p[NUMBER[w]]:>4.0%}, helper {q[NUMBER[w]]:>4.0%}")
    print(f"  in common: {agreement(p, q):.0%}")

    print("\nTogether")
    big.asked = 0
    text, counted = together(big, small, start, 400, np.random.default_rng(2))
    print(f"  {' '.join(text[:22])} ...")
    print(f"  400 words, {big.asked} calls of the master, {400 / big.asked:.1f} words for each call; {counted} guesses counted")

    print("\nIs it still the same")
    r = np.random.default_rng(3)
    many, count = 60_000, np.zeros(len(WORDS))
    for g in r.choice(len(q), many, p=q):
        count[check(p, q, int(g), r)[1]] += 1
    for w in ("went", "had", "was", "gave"):
        print(f"  {w:<5} master {p[NUMBER[w]]:.1%}, together {count[NUMBER[w]] / many:.1%}")

    print("\nHow far ahead")
    for ahead in (1, 2, 4, 8, 16):
        big.asked = 0
        together(big, small, start, 600, np.random.default_rng(4), ahead)
        calls = big.asked
        print(f"  {ahead:>2} words ahead: {calls:>3} calls of the master, {calls * ahead:>5,} of the helper; if he costs a tenth, that is {(calls + calls * ahead / 10) / 600:.0%} of the work")

    print("\nA bad helper")
    big.asked = 0
    _, counted = together(big, Counted(0), start, 600, np.random.default_rng(5))
    print(f"  somebody who only knows which words are frequent: {big.asked} calls for 600 words")


if __name__ == "__main__":
    main()
