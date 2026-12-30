"""Follows sixteen windows over a colour photo, and finds out a secret window."""

import torch
from torch import nn
from window import chain, learn_window, out_size, photo, sees, weights


def main() -> None:
    torch.set_num_threads(2)
    torch.manual_seed(0)
    p = photo()
    print("Sixteen windows at once")
    layer = nn.Conv2d(3, 16, 3, padding=1)
    print(f"  in: {list(p.shape)}, out: {list(layer(p).shape)}; {weights(layer)} weights")
    h, w = p.shape[2:]
    print(f"  a layer that joins every point with every point would need {(3 * h * w + 1) * 16 * h * w:,}")

    print("\nHow large is the result")
    for text, kw in (("plain", {}), ("a border of one", {"edge": 1}), ("steps of two", {"stride": 2, "edge": 1}), ("a window with gaps", {"gap": 2})):
        real = nn.Conv2d(3, 1, 3, stride=kw.get("stride", 1), padding=kw.get("edge", 0), dilation=kw.get("gap", 1))(p).shape[3]
        print(f"  {text:<19} {w} columns become {out_size(w, 3, **kw)} (the library says {real})")

    print("\nA secret window")
    secret = torch.tensor([[-1.0, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    grey = p.mean(1, keepdim=True)
    found, loss = learn_window(grey, nn.functional.conv2d(grey, secret[None, None]))
    for row in found:
        print("  " + " ".join(f"{v:>5.1f}" for v in row.tolist()))
    print(f"  mistake that is left: {loss:.5f}")

    print("\nHow far does one answer see")
    for n in (1, 2, 4):
        print(f"  {n} small windows in a row: {sees(chain(n))} points wide; with shrinking in between: {sees(chain(n, shrink=True))}")

    print("\nThe same with fewer weights")
    full = nn.Conv2d(32, 64, 3)
    split = nn.Sequential(nn.Conv2d(32, 32, 3, groups=32), nn.Conv2d(32, 64, 1))
    print(f"  one large step: {weights(full):,} weights; first each layer alone, then mix them: {weights(split):,}")


if __name__ == "__main__":
    main()
