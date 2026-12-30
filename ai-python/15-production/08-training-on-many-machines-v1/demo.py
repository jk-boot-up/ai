"""Follows one training step that four workers do together."""

import numpy as np
from team import alone, in_a_ring, lesson, seconds, share_the_examples, share_the_layers, start, through_a_boss


def apart(a, b) -> float:
    return max(float(np.abs(p - q).max()) for p, q in zip(a, b, strict=True))


def main() -> None:
    x, y = lesson()
    w = start()
    one = alone(w, x, y)
    size = sum(m.size for m in w)
    print("Too much for one")
    print(f"  {len(x)} examples, and a model with {size:,} weights")

    ring, _ = share_the_examples(w, x, y, 4)
    print("\nEverybody takes a part of the examples")
    print(f"  4 workers with {len(x) // 4} examples each")
    print(f"  the same result as alone: {'yes' if apart(one, ring) < 1e-12 else 'no'}")

    print("\nWho carries the most")
    print("  workers   through a boss   in a ring")
    for n in (4, 8, 16):
        a, b = share_the_examples(w, x, y, n, through_a_boss)[1], share_the_examples(w, x, y, n, in_a_ring)[1]
        print(f"  {n:>7}   {max(a.busiest.values()):>14,}   {max(b.busiest.values()):>9,}")
    print("  so many numbers travel over the busiest desk")

    line, belt = share_the_layers(w, x, y)
    print("\nAn assembly line")
    print(f"  3 workers, each with one layer, the largest has {max(m.size for m in w):,} of {size:,} weights")
    print(f"  the same result as alone: {'yes' if apart(one, line) < 1e-12 else 'no'}")
    print(f"  {belt.numbers:,} numbers travel, the half-finished work")

    print("\nTwice as many, twice as fast")
    print("  workers   seconds for a step   times as fast")
    for n in (1, 2, 4, 8, 64):
        print(f"  {n:>7}   {seconds(n):>18.2f}   {seconds(1) / seconds(n):>13.1f}")


if __name__ == "__main__":
    main()
