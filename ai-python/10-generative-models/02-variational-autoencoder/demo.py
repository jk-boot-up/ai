"""Follows a machine that packs digits into little clouds, and then invents its own."""

import torch
from invent import Inventor, Judge, digits, learn, side_by_side


def shown(v: torch.Tensor) -> str:
    return ", ".join(f"{a:.1f}" for a in v.tolist())


@torch.no_grad()
def main() -> None:
    torch.set_num_threads(1)
    x, y, tx, ty = digits()
    judge = Judge(x, y)
    print("A map with gaps")
    print(f"  the judge finds {judge.report(tx)[0]:.0%} of real new digits clear, and {judge.report(torch.rand(400, 64))[0]:.0%} of pure noise")
    nets = {}
    for name, tidy in (("points", 0.0), ("clouds", 0.15)):
        net = nets[name] = Inventor(tidy=tidy)
        with torch.enable_grad():
            learn(net, x)
        clear, kinds = judge.report(net.invent(1000))
        print(f"  packed into {name}: {clear:>4.0%} of the invented pictures are clear, {kinds} different digits")

    net = nets["clouds"]
    print("\nA cloud in place of a point")
    middle, width = net.cloud(tx)
    print(f"  middle of the first digit {shown(middle[0, :4])} ..., width {shown(width.exp()[0, :4])} ...")
    spread = nets["points"].cloud(tx)[0]
    print(f"  how far the map reaches: with points up to {spread.abs().max():.0f}, with clouds up to {middle.abs().max():.0f}")

    print("\nDigits that nobody ever wrote")
    new = net.invent(300, 4)
    clear, _ = judge.sees(new)
    print(side_by_side(*new[clear][:4]))
    near = torch.cdist(new, x).min(1).values
    print(f"  copies of a digit from the book: {int((near < 0.3).sum())} of 300")

    print("\nA walk from one digit to another")
    a, b = (net.cloud(tx[(ty == d).nonzero()[0, 0]][None])[0] for d in (3, 8))
    print(side_by_side(*(net.unpack(a + t * (b - a))[0] for t in (0, 0.33, 0.67, 1))))

    print("\nHow tidy should it be")
    for tidy in (0.02, 0.15, 1.5):
        n = Inventor(tidy=tidy)
        with torch.enable_grad():
            learn(n, x, 50)
        off = (n.unpack(n.cloud(tx)[0]) - tx).square().mean().sqrt()
        clear, kinds = judge.report(n.invent(1000))
        print(f"  {tidy:<4}: unpacked digits are off by {off:.2f}; invented: {clear:>4.0%} clear, {kinds} different digits")


if __name__ == "__main__":
    main()
