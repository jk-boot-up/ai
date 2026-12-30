"""Follows a burnt cake back through the kitchen, and lets a network learn from its mistakes in the same way."""

import numpy as np
from network import backward, by_trying, forward, learn, loss, start


def switches() -> tuple[np.ndarray, np.ndarray]:
    X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
    return X, (X[:, :1] != X[:, 1:]).astype(float)


def two_moons(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    y, t = np.arange(n) % 2, rng.uniform(0, np.pi, n)
    X = np.where(y[:, None] == 0, np.column_stack([np.cos(t), np.sin(t)]), np.column_stack([1 - np.cos(t), 0.4 - np.sin(t)]))
    return X + rng.normal(0, 0.15, (n, 2)), y[:, None].astype(float)


def main() -> None:
    print("A cake with three cooks")
    flour, heat = 2.0, 3.0
    dough = flour * 2
    dark = dough * heat
    print(f"  forwards: flour {flour:.0f}, dough {dough:.0f}, with heat {heat:.0f} the cake is {dark:.0f} dark; wanted 10, so {dark - 10:.0f} too much")
    print(f"  backwards: one more heat makes it {dough:.0f} darker, one more dough {heat:.0f}, one more flour 2 times {heat:.0f} = {2 * heat:.0f}")

    X, y = switches()
    params = start(2, 3, seed=1)
    print("\nBlame for every weight")
    slopes, tried = backward(params, X, y), by_trying(params, X, y)
    print(f"  the first weights: {', '.join(f'{v:+.4f}' for v in slopes[0].ravel()[:3])}")
    print(f"  by trying each:    {', '.join(f'{v:+.4f}' for v in tried[0].ravel()[:3])}")
    print(f"  the largest difference anywhere: {'less than one in a million' if max(np.abs(a - b).max() for a, b in zip(slopes, tried, strict=True)) < 1e-6 else 'too large'}")

    print("\nOne walk back is enough")
    for n in (13, 10_000, 1_000_000):
        print(f"  {n:>9,} weights: by trying {2 * n:>9,} walks, with blame 1 forwards and 1 back")

    print("\nThe light with two switches")
    before = loss(params, X, y)
    history = learn(params, X, y, 2000)
    print(f"  surprise: {before:.2f} at the start, {history[99]:.2f} after 100 rounds, {history[-1]:.3f} after 2,000")
    print(f"  answers: {', '.join(f'{p:.2f}' for p in forward(params, X)[1].ravel())}; right would be 0, 1, 1, 0")

    X, y = two_moons(200, 0)
    X_new, y_new = two_moons(1000, 1)
    print("\nTwo villages along a river")
    for hidden in (1, 3, 16):
        params = start(2, hidden)
        learn(params, X, y, 3000)
        print(f"  {hidden:>2} hidden neurons: {np.mean((forward(params, X_new)[1] > 0.5) == y_new):.0%} right on new houses")


if __name__ == "__main__":
    main()
