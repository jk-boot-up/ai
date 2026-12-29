"""Follows the post office again, which wants to store its handwritten digits in less space."""

import numpy as np
from shadow import cleaned, digits, needed, reading, rebuilt
from sklearn.decomposition import PCA


def main() -> None:
    X, y = digits()
    print("Digits with 64 numbers")
    print(f"  {len(X)} digits with {X.shape[1]} points; {np.sum(X.var(axis=0) == 0)} points are always white")

    print("\nHow many numbers are enough")
    for share in (0.5, 0.8, 0.9, 0.95):
        print(f"  {share:.0%} of the differences: {needed(X, share)} numbers")

    print("\nA digit from a few numbers")
    for keep in (2, 10, 20, 40):
        print(f"  {keep:>2} numbers: each point is wrong by {np.abs(rebuilt(X, keep) - X).mean():.1f} of 16")

    print("\nReading digits from their shadow")
    for keep in (2, 10, 20, None):
        print(f"  {'all 64' if keep is None else keep:>6} numbers: {reading(X, y, keep):.0%} right")

    flat = PCA(2, random_state=0).fit_transform(X)
    print("\nA map of the digits")
    for d in (0, 1, 4, 6):
        a, b = flat[y == d].mean(axis=0)
        print(f"  the {d}s are around ({a:+.0f}, {b:+.0f})")

    print("\nWashing off the noise")
    before, after = cleaned(X, 4, 15)
    print(f"  wrong by {before:.1f} with noise, by {after:.1f} after passing through 15 numbers")


if __name__ == "__main__":
    main()
