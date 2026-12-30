"""Follows digits into the fog, and new ones out of it."""

import torch
from fog import Judge, Painter, digits, learn, paint, share, side_by_side


def main() -> None:
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    judge, net = Judge(x, y), Painter()
    g = torch.Generator().manual_seed(3)
    print("A digit disappears")
    noise = torch.randn(64, generator=g)
    print(side_by_side(*((a[0] * (2 * x[5] - 1) + b[0] * noise + 1) / 2 for a, b in map(share, torch.tensor([[0.0], [0.3], [0.6], [1.0]])))))

    print("\nWhich part is fog")
    h = learn(net, x)
    print(f"  {sum(p.numel() for p in net.parameters()):,} weights; the error falls from {h[0]:.2f} to {h[-1]:.2f}")

    print("\nOut of the fog")
    way = paint(net, 1000)
    print(side_by_side(*(way[k][0] for k in (0, 19, 29, 39))))
    for k in (10, 20, 30, 40):
        clear, kinds = judge.report(way[k - 1])
        print(f"  after {k} of 40 steps: {clear:>4.0%} are clear digits")

    print("\nNew digits")
    z = way[-1]
    clear, which = judge.sees(z)
    print(side_by_side(*z[clear][1:5]))
    count = torch.bincount(which[clear], minlength=10)
    print(f"  all ten digits occur: {bool((count > 10).all())}, the rarest {count.min()} and the most frequent {count.max()} times")
    print(f"  copies of a digit from the book: {int((torch.cdist(z, x).min(1).values < 0.3).sum())} of 1,000")

    print("\nHow many steps")
    for steps in (1, 3, 10, 40):
        print(f"  {steps:>2} step{'s' if steps > 1 else ' '}: {judge.report(paint(net, 1000, steps)[-1])[0]:>4.0%} clear")


if __name__ == "__main__":
    main()
