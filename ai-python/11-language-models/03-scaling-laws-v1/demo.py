"""Follows many small models that are given more weights, more examples, or both."""

import numpy as np
from scaling import average, best_split, rule


def main() -> None:
    print("Larger and larger models")
    sizes = np.array([8, 16, 32, 64, 128])
    err = np.array([average(k, 6000) for k in sizes])
    for k, e in zip(sizes, err, strict=True):
        print(f"  {k:>3} weights: error {e:.4f}")

    print("\nA straight line")
    a, b = rule(sizes[:4], err[:4])
    print(f"  from the first four: error = {a:.1f} / weights^{b:.2f}; twice as large means {1 - 0.5**b:.0%} less error")
    print(f"  the rule says {a / 128**b:.4f} for 128 weights, and it really is {err[4]:.4f}")

    print("\nMore and more examples")
    for n in (100, 400, 1600, 6400):
        print(f"  {n:>5,} examples: small model {average(16, n):.3f}, large model {average(128, n):.3f}")

    print("\nHow to spend the budget")
    best = {}
    for budget in (4_000, 40_000, 400_000):
        tried = best_split(budget, [8, 16, 32, 64, 128])
        best[budget] = min(tried, key=lambda t: t[2])
        print(f"  {budget:>7,}: " + ", ".join(f"{k} weights {e:.3f}" for k, _, e in tried))
    print("\nBoth have to grow")
    for budget, (k, n, e) in best.items():
        print(f"  {budget:>7,}: best with {k:>3} weights and {n:>5,} examples, error {e:.3f}")


if __name__ == "__main__":
    main()
