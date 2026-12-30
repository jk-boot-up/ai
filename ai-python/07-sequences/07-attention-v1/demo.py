"""Follows a librarian who never says no, but always looks at the shelves that fit best."""

import numpy as np
from library import SHELVES, Copier, attend


def main() -> None:
    names = list(SHELVES)
    labels = np.array([SHELVES[n][0] for n in names])
    books = np.array([[float(SHELVES[n][1])] for n in names])
    print("A library with five shelves")
    for n in names:
        print(f"  {n:<8} label {SHELVES[n][0]}, {SHELVES[n][1]} books")

    print("\nA question for the shelves")
    for name, q in (("something about food", [1.0, 0.0, 0.0]), ("travel, and a little poetry", [0.0, 0.8, 0.5])):
        points = np.array(q) @ labels.T
        mix, shares = attend(np.array(q), labels, books, sharp=5)
        print(f"  {name}")
        print("    points " + ", ".join(f"{n} {p:.2f}" for n, p in zip(names, points, strict=True)))
        print("    shares " + ", ".join(f"{n} {s:.0%}" for n, s in zip(names, shares, strict=True)))
        print(f"    a mix of the contents: {mix[0]:.1f} books")

    print("\nHow sharply does it look")
    q = np.array([1.0, 0.0, 0.0])
    for sharp in (0.0, 1.0, 5.0, 100.0):
        _, s = attend(q, labels, books, sharp)
        print(f"  sharpness {sharp:>3.0f}: " + ", ".join(f"{v:.0%}" for v in s))

    print("\nLearn where to look")
    net = Copier(6, 4)
    print(f"  six cards in a row, which one was on place k? before learning {net.right():.0%} right")
    net.fit()
    print(f"  after learning {net.right():.0%} right")
    row = np.array([2, 0, 3, 1, 0, 2])
    for k in (0, 3, 5):
        _, s = net.forward(row, k)
        print(f"  asked for place {k + 1}: looks " + " ".join(f"{v:>4.0%}" for v in s))


if __name__ == "__main__":
    main()
