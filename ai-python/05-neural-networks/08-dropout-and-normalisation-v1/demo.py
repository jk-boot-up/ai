"""Follows a football team that must not depend on one single player, and in which everybody speaks equally loudly."""

import numpy as np
from team import BatchNorm, Dropout, Net, layer_norm


def matches(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Twenty facts about a match, of which five matter, and some luck. Is it won?"""
    rng = np.random.default_rng(seed)
    X = rng.normal(0, 1, (n, 20))
    good = X[:, 0] + X[:, 1] * X[:, 2] + 0.7 * X[:, 3] - 0.7 * X[:, 4] + rng.normal(0, 0.7, n)
    return X, (good > 0).astype(float)[:, None]


def season(net: Net, X: np.ndarray, y: np.ndarray, steps: int, rate: float = 0.1, seed: int = 0) -> Net:
    rng = np.random.default_rng(seed)
    for _ in range(steps):
        part = rng.integers(0, len(y), 32)
        net.step(X[part], y[part], rate)
    return net


def main() -> None:
    rng = np.random.default_rng(1)
    print("Some stay at home")
    drop = Dropout(0.5, rng)
    x = np.ones((1, 8))
    print(f"  in training:  {', '.join(f'{v:g}' for v in drop.forward(x, True)[0])}")
    print(f"  in the match: {', '.join(f'{v:g}' for v in drop.forward(x, False)[0])}")
    print(f"  the sum on average over 10,000 trainings: {np.mean([drop.forward(x, True).sum() for _ in range(10_000)]):.1f}")

    X, y = matches(300, 0)
    X_new, y_new = matches(4000, 1)
    print("\nA team that does not depend on one player")
    for share in (0.0, 0.5):
        nets = [season(Net(20, 64, share, seed=s), X, y, 3000, seed=s) for s in range(3)]
        print(f"  {share:.0%} at home: known matches {np.mean([n.right(X, y) for n in nets]):.0%}, new ones {np.mean([n.right(X_new, y_new) for n in nets]):.0%}, surprise {np.mean([n.loss(X_new, y_new) for n in nets]):.2f}")

    print("\nEverybody equally loud")
    loud = np.array([[100.0, 0.01], [102.0, 0.03], [104.0, 0.02]])
    even = BatchNorm(2).forward(loud, True)
    print(f"  before: {loud[:, 0].tolist()} and {loud[:, 1].tolist()}")
    print(f"  after:  {np.round(even[:, 0], 1).tolist()} and {np.round(even[:, 1], 1).tolist()}")

    print("\nA bad start is forgiven")
    for start, name in ((None, "good start"), (0.01, "far too small"), (1.0, "far too large")):
        plain, norm = (season(Net(20, 64, norm=n, start=start), *matches(3000, 2), 300) for n in (False, True))
        print(f"  {name:<14} plain {plain.right(X_new, y_new):.0%}, with norm {norm.right(X_new, y_new):.0%}")

    print("\nWithin each example")
    print(f"  a single example [1, 2, 3, 6] becomes {np.round(layer_norm(np.array([[1.0, 2, 3, 6]]))[0], 1).tolist()}")


if __name__ == "__main__":
    main()
