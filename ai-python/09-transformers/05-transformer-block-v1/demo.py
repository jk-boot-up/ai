"""Follows a few words through one brick, and then through a whole tower of them."""

import numpy as np
from block import Block, climb, norm, tower


def main() -> None:
    rng = np.random.default_rng(0)
    b, x = Block(32, 4, rng), rng.normal(size=(1, 6, 32))
    y, _ = b.forward(x)
    print("One brick")
    print(f"  in: 6 words with 32 numbers each; out: {y.shape[1]} words with {y.shape[2]} numbers each")

    print("\nLook around, then think it over")
    look, think = sum(b.p[k].size for k in "QKVO"), sum(b.p[k].size for k in ("W1", "c1", "W2", "c2"))
    print(f"  weights for looking {look:,}, for thinking {think:,}, for tidying {sum(v.size for v in b.p.values()) - look - think}")
    z = x.copy()
    z[0, 0] = 0
    y2, _ = b.forward(z)
    print(f"  if the first word changes, {int((np.abs(y2 - y).max(-1) > 1e-9).sum())} of 6 words change")

    print("\nTidy up")
    loud = np.array([[100.0, 300, 200, 400]])
    n, _ = norm(loud, np.ones(4), np.zeros(4))
    print(f"  {loud[0].astype(int).tolist()} -> {n[0].round(2).tolist()}")

    print("\nOnly add something")
    alike = float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
    without = Block(32, 4, np.random.default_rng(0), shortcut=False)
    w, _ = without.forward(x)
    print(f"  with the shortcut, the word is still {alike:.0%} like before; without it {float((x * w).sum() / np.sqrt((x * x).sum() * (w * w).sum())):.0%}")

    print("\nA tower of bricks")
    for name, kw in (("complete", {}), ("without shortcuts", {"shortcut": False}), ("without tidying", {"tidy": False})):
        _, sizes, down = climb(tower(12, **kw), x)
        print(f"  {name:<18} size of the numbers: floor 1 {sizes[0]:.2g}, floor 12 {sizes[-1]:.2g}; a message from the top arrives with {down:.2g}")


if __name__ == "__main__":
    main()
