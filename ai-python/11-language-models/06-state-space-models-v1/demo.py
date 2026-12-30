"""Follows a reader who carries only a small note, and never leafs back."""

import numpy as np
from notes import all_at_once, fading, melody, read_back, take_notes, work


def main() -> None:
    x = np.zeros(60)
    x[5] = 1
    print("One number as a note")
    for keep in (0.5, 0.9, 0.99):
        h = fading(x, keep) / (1 - keep)
        print(f"  keeps {keep:.0%}: of one event, {h[10]:.0%} are left after 5 words, and {h[55]:.0%} after 50")

    print("\nOne after the other, or all at once")
    r = np.random.default_rng(0).normal(size=3000)
    print(f"  the same result: {np.allclose(fading(r, 0.95), all_at_once(r, 0.95))}")

    print("\nThe whole past in a few numbers")
    for n in (500, 5000):
        m = melody(n)
        t = (np.arange(n) + 0.5) / n
        for size in (4, 16, 32):
            off = np.sqrt(((read_back(take_notes(m, size), t) - m) ** 2).mean())
            print(f"  {n:>5,} values in {size:>2} numbers: off by {off:.3f}")

    print("\nRead the note back")
    m, h = melody(1000), take_notes(melody(1000), 24)
    places = np.array([0.1, 0.3, 0.5, 0.7, 0.9])
    print("  really there  " + " ".join(f"{m[int(p * 1000)]:>6.2f}" for p in places))
    print("  from the note " + " ".join(f"{v:>6.2f}" for v in read_back(h, places)))

    print("\nWhat does the next word cost")
    for n in (100, 10_000, 1_000_000):
        a, b = work(n, 64, 16)
        print(f"  after {n:>9,} words: {a:>10,} by looking back, {b:,} with the note")

    print("\nWhat it cannot do")
    noise = np.random.default_rng(1).normal(size=1000)
    off = np.sqrt(((read_back(take_notes(noise, 32), (np.arange(1000) + 0.5) / 1000) - noise) ** 2).mean())
    print(f"  1,000 numbers without any order: off by {off:.2f}, and they are only about 1.00 large")


if __name__ == "__main__":
    main()
