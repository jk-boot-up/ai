"""Follows digits onto a map with only two numbers, and then through the dirt."""

import torch
from door import Squeezer, digits, dirty, learn, off, side_by_side


@torch.no_grad()
def main() -> None:
    torch.set_num_threads(1)
    x, y, tx, ty = digits()
    print("A map of all digits")
    flat = Squeezer(2)
    with torch.enable_grad():
        learn(flat, x)
    code = flat.pack(tx)
    for d in range(10):
        m = code[ty == d].median(0).values
        print(f"  {d} lives at {m[0]:>6.1f}, {m[1]:>6.1f}")
    home = torch.stack([flat.pack(x)[y == d].median(0).values for d in range(10)])
    print(f"  with only two numbers, {(torch.cdist(code, home).argmin(1) == ty).float().mean():.0%} live closest to the right home")

    print("\nWhat lies between two digits")
    a, b = (tx[(ty == d).nonzero()[0, 0]] for d in (1, 0))
    net = Squeezer()
    with torch.enable_grad():
        learn(net, x)
    p, q = net.pack(a), net.pack(b)
    print(side_by_side(net.unpack(p), net.unpack((p + q) / 2), net.unpack(q)))

    print("\nDirty in, clean out")
    clean = Squeezer(24)
    with torch.enable_grad():
        learn(clean, x, noise=0.35)
    g = torch.Generator().manual_seed(5)
    z = dirty(tx, 0.35, g)
    print(side_by_side(tx[4], z[4], clean(z[4])))
    print(f"  off by {off(z, tx):.2f} with the dirt, and by {off(clean(z), tx):.2f} after cleaning; the one that never saw dirt: {off(net(z), tx):.2f}")

    print("\nClean it twice")
    once = clean(z)
    print(f"  once {off(once, tx):.3f}, twice {off(clean(once), tx):.3f}, five times {off(clean(clean(clean(clean(once)))), tx):.3f}")

    print("\nInvent something new")
    new = net.unpack(torch.randn(3, 12, generator=g) * net.pack(x).std(0) + net.pack(x).mean(0))
    print(side_by_side(*new))


if __name__ == "__main__":
    main()
