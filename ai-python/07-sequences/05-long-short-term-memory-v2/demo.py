"""Follows the power station of a small town that must know how much electricity will be needed."""

import torch
from diary import Reader, dream, learn, town, windows, wrong_by


def main() -> None:
    torch.set_num_threads(1)
    use = town()
    split = 24 * 7 * 24
    print("A town and its electricity")
    print(f"  {len(use):,} hours; at four in the night {use[4::24].mean():.1f}, at seven in the evening {use[19::24].mean():.1f}")

    X, y = windows(use[:split], 48)
    X_new, y_new = windows(use[split:], 48)
    print("\nWithout learning")
    print(f"  the same as an hour ago: wrong by {(X_new[:, -1, 0] - y_new).abs().mean():.3f}")
    print(f"  the same as yesterday:   wrong by {(X_new[:, -24, 0] - y_new).abs().mean():.3f}")

    print("\nThree memories")
    best = None
    for kind in ("plain", "gru", "lstm"):
        net = Reader(kind)
        learn(net, X, y)
        best = net if kind == "lstm" else best
        print(f"  {kind:<6} {sum(p.numel() for p in net.parameters()):>5,} weights, wrong by {wrong_by(net, X_new, y_new):.3f}")
    print("  no one can do better than about 0.064, because that much is pure chance")

    print("\nDream of tomorrow")
    start = use[split : split + 48]
    guess, truth = dream(best, start, 24), use[split + 48 : split + 72]
    print("  hour     " + "".join(f"{h:>6}" for h in (3, 7, 12, 19, 23)))
    print("  dreamed  " + "".join(f"{guess[h]:>6.1f}" for h in (3, 7, 12, 19, 23)))
    print("  true     " + "".join(f"{truth[h]:>6.1f}" for h in (3, 7, 12, 19, 23)))

    print("\nMore than one memory")
    for name, kw in (("two layers", {"layers": 2}), ("from both sides", {"both": True})):
        net = Reader("lstm", **kw)
        out, (h, c) = net.memory(X_new[:3])
        print(f"  {name:<16} says {list(out.shape)}, keeps {list(h.shape)} and a diary of the same size: {h.shape == c.shape}")


if __name__ == "__main__":
    main()
