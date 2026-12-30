"""Follows a picture that is cut into tiles and then read like a sentence."""

import torch
from tiles import Viewer, cut, digits, important, learn, right


def main() -> None:
    torch.set_num_threads(1)
    x, y, tx, ty = digits()
    print("Cut a picture into tiles")
    for row in x[2]:
        print("  " + "".join(" .:oO#"[min(int(v * 5.99), 5)] * 2 for v in row).rstrip())
    print(f"  a {y[2]}: 8 by 8 points become {cut(x)[2].shape[0]} tiles with {cut(x)[2].shape[1]} points each")

    print("\nRead it like a sentence")
    net = Viewer()
    before = right(net.eval(), tx, ty)
    learn(net, x, y)
    print(f"  {sum(p.numel() for p in net.parameters()):,} weights; right before {before:.0%}, after {right(net, tx, ty):.1%} of {len(ty)} new pictures")

    print("\nDo the places matter")
    lost = Viewer(places=False)
    learn(lost, x, y, 12)
    kept = Viewer()
    learn(kept, x, y, 12)
    mix = torch.randperm(16, generator=torch.Generator().manual_seed(0))
    z = cut(tx)[:, mix].view(-1, 4, 4, 2, 2).transpose(2, 3).reshape(-1, 8, 8)
    print(f"  after 12 rounds: with places {right(kept, tx, ty):.1%}, without {right(lost, tx, ty):.1%}")
    print(f"  tiles mixed up: with places {right(kept, z, ty):.1%}, without {right(lost, z, ty):.1%}")

    print("\nLarge or small tiles")
    for side in (4, 2, 1):
        n = (8 // side) ** 2 + 1
        print(f"  {side} by {side} points: {n - 1:>2} tiles, {n * n:>5,} looks in each brick")

    print("\nWhich tiles are important")
    for row in important(net, tx, ty):
        print("  " + " ".join(f"{max(v, 0):>4.0%}" for v in row))

    print("\nWith few pictures")
    for n in (100, 1300):
        small = Viewer()
        learn(small, x[:n], y[:n], 12 if n > 1000 else 60)
        flat = torch.nn.functional.normalize(x[:n].flatten(1), dim=1)
        near = y[:n][(torch.nn.functional.normalize(tx.flatten(1), dim=1) @ flat.T).argmax(1)]
        print(f"  {n:>5,} pictures: transformer {right(small, tx, ty):.0%}, simply the most similar one {(near == ty).float().mean():.0%}")


if __name__ == "__main__":
    main()
