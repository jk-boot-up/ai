"""Follows questions through a house with eight experts and one doorman."""

import numpy as np
from experts import House, questions


def main() -> None:
    x, y, t = questions(4000)
    tx, ty, tt = questions(1000, seed=9)
    print("Eight topics")
    print(f"  {len(x):,} questions; always guessing the average is off by {((ty - y.mean()) ** 2).mean():.2f}")

    print("\nOne for everything")
    one = House(1, 1)
    one.learn(x, y)
    print(f"  one single expert: off by {one.error(tx, ty):.2f}")

    print("\nEight experts, and a doorman")
    house = House(8, 2)
    before = house.error(tx, ty)
    house.learn(x, y, fair=0.3)
    print(f"  before {before:.2f}, after {house.error(tx, ty):.2f}; two of eight are asked each time")

    print("\nWho is asked for what")
    _, share, _ = house.answer(tx)
    print("  topic   " + "".join(f"{'ABCDEFGH'[i]:>5}" for i in range(8)))
    for k in range(8):
        print(f"  {k:<7} " + "".join(f"{v:>5.0%}" if v > 0.005 else "    ." for v in share[tt == k].mean(0)))

    print("\nA lazy doorman")
    for name, fair in (("nobody tells him off", 0.0), ("he has to be fair", 0.3)):
        off, busy = [], []
        for s in range(5):
            h = House(8, 2, seed=s)
            h.learn(x, y, 40, fair=fair)
            off.append(h.error(tx, ty))
            busy.append((h.answer(tx)[1].mean(0) > 0.02).sum())
        print(f"  {name:<21} {np.mean(busy):.1f} of 8 experts have work, off by {np.mean(off):.2f}")

    print("\nThe price")
    print(f"  weights in the house: {house.rules.size + house.door.size}; used for one question: {house.asked * house.rules.shape[1] + house.door.size}")


if __name__ == "__main__":
    main()
