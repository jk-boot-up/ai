"""Follows readers who learn to look three places back, and then get longer rows than ever before."""

import torch
from places import Reader, clocks, learn, right, rows, turn


def main() -> None:
    torch.set_num_threads(1)
    x, y = rows(1, 10)
    print("Three places back")
    print(f"  numbers  {' '.join(map(str, x[0].tolist()))}")
    print(f"  answers  {' '.join('.' if v < 0 else str(v) for v in y[0].tolist())}")

    print("\nFour kinds of places")
    nets = {}
    for kind in ("none", "learned", "clocks", "turned"):
        net = nets[kind] = Reader(kind)
        learn(net)
        print(f"  {kind:<8} {right(net, 24):>5.0%} right on rows of 24, as in training")

    print("\nLonger than ever before")
    for kind in ("learned", "clocks", "turned"):
        print(f"  {kind:<8} rows of 48: {right(nets[kind], 48, 24):>5.0%}, rows of 96: {right(nets[kind], 96, 24):>5.0%} right in the new part")

    print("\nWhy turning works")
    g = torch.Generator().manual_seed(0)
    q, k = torch.randn(16, generator=g), torch.randn(16, generator=g)
    row_q, row_k = turn(q.repeat(60, 1)), turn(k.repeat(60, 1))
    pts = row_q @ row_k.T
    print(f"  three places back, from place 10: {pts[10, 7]:.3f}; from place 50: {pts[50, 47]:.3f}")
    print(f"  the clocks repeat every {2 * torch.pi:.1f} places in the fastest pair, and every {2 * torch.pi * 1000 ** (62 / 64):,.0f} in the slowest; table {list(clocks(24, 64).shape)}")


if __name__ == "__main__":
    main()
