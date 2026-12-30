"""Follows the small word it, which must find out what it stands for."""

import random

import torch
from look import Looker, learn, riddle, right, table
from torch.nn import functional as F


def main() -> None:
    torch.set_num_threads(1)
    r = random.Random(3)
    print("Who is it")
    for _ in range(3):
        s, i = riddle(r)
        print(f"  {' '.join(s)} -> {s[i]}")

    net = Looker()
    print("\nIt learns to look")
    print(f"  before: {right(net):.0%} right; there are 13 places")
    h = learn(net)
    print(f"  after:  {right(net):.0%} right; surprise {h[0]:.2f} -> {h[-1]:.3f}")

    print("\nWhere does it look")
    for why in ("large", "small"):
        s = f"the ring does not fit into the drawer because it is too {why}".split()
        with torch.no_grad():
            _, seen = net(table([s]))
        i = s.index("it")
        for k, shares in enumerate(seen):
            best = shares[0, i].topk(2)
            print(f"  too {why}, look {'once' if k == 0 else 'again'}: " + ", ".join(f"{s[j]} (place {j + 1}) {p:.0%}" for p, j in zip(best.values.tolist(), best.indices.tolist(), strict=True)))

    print("\nOne line in the library")
    q, k, v = (torch.randn(1, 5, 8, generator=torch.Generator().manual_seed(j)) for j in range(3))
    by_hand = (q @ k.transpose(1, 2) / 8**0.5).softmax(2) @ v
    print(f"  the ready-made function gives the same: {torch.allclose(F.scaled_dot_product_attention(q, k, v), by_hand, atol=1e-6)}")

    print("\nThe price")
    for n in (100, 1000, 10_000, 100_000):
        print(f"  {n:>7,} words: {n * n:>14,} looks, {n * n * 2 / 1e6:>9,.2f} MB for the shares with 16 bits each")


if __name__ == "__main__":
    main()
