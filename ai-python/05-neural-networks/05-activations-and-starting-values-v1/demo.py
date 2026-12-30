"""Follows a whisper through a row of twenty children, and finds out why some networks never begin to learn."""

import numpy as np
from signals import BENDS, good_size, journey, learn


def rings(n: int = 200, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """A village and the farms around it."""
    rng = np.random.default_rng(seed)
    y = np.arange(n) % 2
    r, t = np.where(y == 0, rng.uniform(0, 0.8, n), rng.uniform(1.2, 2, n)), rng.uniform(0, 2 * np.pi, n)
    return np.column_stack([r * np.cos(t), r * np.sin(t)]), y[:, None].astype(float)


def short(v: float) -> str:
    return "gone" if v < 1e-6 else "exploded" if v > 1e6 else f"{v:.3f}"


def main() -> None:
    print("Three ways to bend")
    z = np.array([-4.0, -1.0, 0.0, 1.0, 4.0])
    print("  a number  " + "".join(f"{v:>7.0f}" for v in z))
    for name, (f, _) in BENDS.items():
        print(f"  {name:<10}" + "".join(f"{v:>7.2f}" for v in f(z)))
    print("  steepest slope: " + ", ".join(f"{n} {slope(z, f(z)).max():g}" for n, (f, slope) in BENDS.items()))

    print("\nA whisper through twenty layers")
    for name, size in (("too small", 0.02), ("too large", 0.3), ("just right", good_size("relu", 200))):
        there, _ = journey("relu", size)
        print(f"  {name:<11} weights of {size:.2f}: {short(there[0])} after one layer, {short(there[4])} after five, {short(there[-1])} after twenty")

    print("\nThe blame on its way back")
    for name in BENDS:
        _, back = journey(name, good_size(name, 200))
        print(f"  {name:<8} good starting values: {short(back[-1])} at the last layer, {short(back[0])} at the first")

    X, y = rings()
    print("\nWho begins to learn")
    trials = {"all zero, tanh": ("tanh", 0.0), "too small, relu": ("relu", 0.02), "good, sigmoid": ("sigmoid", None), "good, tanh": ("tanh", None), "good, relu": ("relu", None)}
    for name, (bend, size) in trials.items():
        h = learn(bend, size, X, y)
        print(f"  {name:<16} surprise {h[0]:.2f} at the start, {h[-1]:.2f} after 300 rounds")
    print(f"  guessing would be {np.log(2):.2f}")


if __name__ == "__main__":
    main()
