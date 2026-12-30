"""Follows a question at the end of a very long text, and its answer somewhere far in front."""

import numpy as np
from book import full, haystack, in_portions, looks, reach, telegraph, window


def main() -> None:
    print("How long is a book")
    for name, n in (("a letter", 300), ("a report", 10_000), ("a novel", 120_000)):
        print(f"  {name:<9} {n:>7,} words: {looks(n):>13,} looks, {2 * n * n / 1e6:>9,.0f} MB for the table of shares")

    q, k, v = haystack(2000, 150)
    a, table = full(q, k, v)
    print("\nIn portions")
    for portion in (500, 50):
        b, small = in_portions(q, k, v, portion)
        print(f"  portions of {portion:>3}: the same result {np.allclose(a, b)}, the table has {small:>9,} places in place of {table:,}")

    print("\nOnly the neighbours")
    for back in (100, 400):
        c, seen = window(q, k, v, back)
        print(f"  the last {back} words: {seen:>7,} looks in place of {looks(2000):,}; the needle gets {c[-1, 0]:.0%} of the attention, with everything {a[-1, 0]:.0%}")

    print("\nHand it on")
    for floors in (1, 4, 12):
        print(f"  {floors:>2} floor{'s' if floors > 1 else ' '} with windows of 100: news travels {telegraph(2000, floors, 100):>5,} words far (calculated: {reach(floors, 100):,})")

    print("\nA notice board")
    q2, k2, v2 = haystack(2000, 5)
    for always in (0, 10):
        c, seen = window(q2, k2, v2, 100, always)
        print(f"  {always:>2} places on the board: {seen:>7,} looks, the needle at the very beginning gets {c[-1, 0]:.0%}")

    print("\nThe larger the haystack")
    for n in (100, 1000, 8000):
        got = np.mean([full(*haystack(n, n // 3, s))[0][-1, 0] for s in range(3)]) if n < 5000 else np.mean([in_portions(*haystack(n, n // 3, s), 200)[0][-1, 0] for s in range(2)])
        print(f"  {n:>5,} words: the needle gets {got:.0%}")


if __name__ == "__main__":
    main()
