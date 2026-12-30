"""Follows a reader of digits that gets shaken pictures, and asks it what it looks at."""

import torch
from network import important, learn, moved_digits, reader, right, shake


def main() -> None:
    torch.set_num_threads(1)
    X, y, X_new, y_new = moved_digits()
    net = reader()
    print("The network")
    print(f"  {sum(p.numel() for p in net.parameters()):,} weights in {sum(isinstance(m, torch.nn.Conv2d) for m in net)} layers of windows")

    print("\nIt learns to read")
    h = learn(net, X, y)
    print(f"  surprise {h[0]:.2f} -> {h[-1]:.3f}; new digits: {right(net, X_new, y_new):.1%} right")

    print("\nMore examples for free")
    turned = shake(X_new, torch.Generator().manual_seed(5), turn=0.6)
    shaken = reader()
    learn(shaken, X, y, shaken=True)
    for name, n in (("only as they are", net), ("shaken as well", shaken)):
        print(f"  learned {name:<17} new digits {right(n, X_new, y_new):.1%}, turned ones {right(n, turned, y_new):.1%}")

    print("\nOnly a few examples")
    for name, s in (("as they are", False), ("shaken", True)):
        few = reader()
        learn(few, X[:150], y[:150], rounds=40, shaken=s)
        print(f"  150 digits, {name:<12} {right(few, X_new, y_new):.1%}")

    print("\nWhat does it look at")
    i = int((y_new == 7).nonzero()[0])
    where = important(shaken, X_new[i], 7)
    for r in range(14):
        photo = "".join(" .:oO@"[int(v * 5)] * 2 for v in X_new[i, 0, r])
        look = "".join("##" if v > 0.3 * where.max() else ". " for v in where[min(r, 11)])
        print(f"  {photo}   {look}".rstrip())


if __name__ == "__main__":
    main()
