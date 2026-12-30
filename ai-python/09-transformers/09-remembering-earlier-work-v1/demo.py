"""Follows a writer who reads everything from the beginning for each new word, and one who takes notes."""

import numpy as np
from memory import Model, room, write


def main() -> None:
    m, start = Model(), [3, 14, 15, 9, 2, 6, 5, 35, 8, 9]
    print("Read everything again")
    slow, work = write(m, start, 40, remember=False)
    print(f"  10 words are given, 40 are written; the first one costs {work[0]:,} multiplications, the last one {work[-1]:,}")

    print("\nTake notes")
    fast, less = write(m, start, 40, remember=True)
    print(f"  the first one costs {less[0]:,}, the second {less[1]:,}, the last {less[-1]:,}")
    print(f"  the same text: {fast == slow}")

    print("\nWhy the first word takes longer")
    for n in (10, 100, 1000):
        a = write(m, list(np.arange(n) % 50), 2, remember=True)[1]
        print(f"  a question with {n:>5,} words: the first word costs {a[0]:>11,}, the second {a[1]:>7,}")

    print("\nHow much is saved")
    for more in (10, 100, 400):
        a, b = (sum(write(m, start, more, k)[1]) for k in (False, True))
        print(f"  {more:>3} words: {a:>13,} without notes, {b:>11,} with notes, {a / b:>5.1f} times less")

    print("\nThe notes need room")
    for n in (10, 100, 1000):
        memory: list = []
        m.read(list(np.arange(n) % 50), memory)
        print(f"  {n:>5,} words: {room(memory):>7,} numbers")


if __name__ == "__main__":
    main()
