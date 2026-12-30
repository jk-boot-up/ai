"""Follows a reader of digits with few examples, and the switch between training and match."""

import torch
from team import digits, doubts, learn, reader, right


def main() -> None:
    torch.set_num_threads(1)
    X, y, X_new, y_new = digits()
    print("Few examples, many weights")
    net = reader(depth=2, width=256)
    print(f"  {len(y)} digits to learn from, {sum(p.numel() for p in net.parameters()):,} weights")

    print("\nFour teams")
    for name, norm, share in (("nothing", "none", 0.0), ("some at home", "none", 0.4), ("batch norm", "batch", 0.0), ("both", "batch", 0.4)):
        marks = []
        for seed in range(3):
            net = reader(norm, share, depth=2, width=256, seed=seed)
            learn(net, X, y, rounds=40, seed=seed)
            marks.append((right(net, X, y), right(net, X_new, y_new)))
        print(f"  {name:<13} known {sum(m[0] for m in marks) / 3:.1%}, new {sum(m[1] for m in marks) / 3:.1%}")

    print("\nA deep team")
    for norm in ("none", "batch", "layer"):
        net = reader(norm, depth=10, width=64)
        h = learn(net, X, y, rounds=15, rate=0.01)
        print(f"  10 layers, {norm + ' norm' if norm != 'none' else 'nothing':<10} surprise {h[-1]:.2f}, {right(net, X_new, y_new):.0%} right on new ones")

    print("\nThe forgotten switch")
    net = reader("batch", 0.4)
    learn(net, X, y)
    one_by_one = sum(right(net, X_new[i : i + 2], y_new[i : i + 2], exam=False) for i in range(0, 200, 2)) / 100
    print(f"  switched to the match: {right(net, X_new[:200], y_new[:200]):.0%} right; still in training, two at a time: {one_by_one:.0%}")

    print("\nAsk the team for its doubts")
    for name, x in (("a clear digit:", X_new[0]), ("pure noise:", torch.rand(64, generator=torch.Generator().manual_seed(1)))):
        share, wins = doubts(net, x)
        print(f"  {name:<14} {share:.0%} on average, the favourite wins {wins:.0%} of the votes")


if __name__ == "__main__":
    main()
