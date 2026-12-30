"""Follows handwritten digits through a door that is only a few numbers wide."""

import numpy as np
from door import Squeezer, digits, learn, off, side_by_side


def main() -> None:
    x, y, tx, ty = digits()
    print("Through the narrow door")
    print(f"  {len(x):,} digits; each has 64 numbers, and only 8 fit through the door")
    s = Squeezer(8)
    before = off(s, tx).mean()
    h = learn(s, x)
    print(f"  a point is off by {before:.2f} before the training, and by {off(s, tx).mean():.2f} after it; the error fell from {h[0]:.3f} to {h[-1]:.3f}")

    print("\nIn front and behind")
    i = int(np.flatnonzero(ty == 3)[0])
    print(side_by_side(tx[i], s.both(tx[i : i + 1])[0]))
    print(f"  the code in between: {(s.pack(tx[i : i + 1])[0].round(1) + 0.0).tolist()}")

    print("\nHow wide is the door")
    average = np.sqrt(((tx - x.mean(0)) ** 2).mean(1)).mean()
    print(f"   0 numbers: off by {average:.3f} (always the average digit)")
    for door in (2, 8, 32):
        t = Squeezer(door)
        learn(t, x, 40)
        print(f"  {door:>2} numbers: off by {off(t, tx).mean():.3f}")

    print("\nThe code knows more than the points")
    codes, test = s.pack(x), s.pack(tx)
    near = y[((test[:, None] - codes[None]) ** 2).sum(2).argmin(1)]
    print(f"  the digit with the most similar code is the same one in {(near == ty).mean():.0%} of the cases, with 8 numbers in place of 64")

    print("\nSomething is wrong here")
    r = np.random.default_rng(0)
    turned = tx.reshape(-1, 8, 8).transpose(0, 2, 1).reshape(-1, 64)
    for name, z in (("digits", tx), ("digits, tilted onto their side", turned), ("pure noise", r.random((300, 64)))):
        print(f"  {name:<31} off by {off(s, z).mean():.2f}")


if __name__ == "__main__":
    main()
