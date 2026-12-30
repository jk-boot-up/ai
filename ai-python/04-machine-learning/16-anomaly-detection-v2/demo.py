"""Follows a bank clerk who can check fifty payments a day, out of five thousand."""

import numpy as np
from odd import COLUMNS, card, forest, found, lonely, only_amount, quality


def main() -> None:
    X, theft = card()
    print("Five thousand payments")
    print(f"  {len(X):,} payments, and {theft.sum()} of them are thefts: {theft.mean():.1%}")
    print(f"  a model that never says theft is right in {1 - theft.mean():.1%}")

    ways = {"only the amount": only_amount, "neighbours": lonely, "forest": forest}
    scores = {name: way(X) for name, way in ways.items()}
    print("\nThe clerk checks fifty")
    for name, score in scores.items():
        print(f"  {name:<16} finds {found(score, theft, 50):>2} of {theft.sum()} thefts")
    print(f"  pure chance      finds {50 * theft.mean():.1f}")

    print("\nCheck more, find more")
    for look in (10, 25, 50, 100, 250):
        hits = found(scores["forest"], theft, look)
        print(f"  {look:>3} checked: {hits:>2} thefts, {hits / look:.0%} of the checks were worth it")

    print("\nWhy this one?")
    oddest = int(np.argmax(scores["forest"]))
    print("  the oddest payment: " + ", ".join(f"{name} {v:g}" for name, v in zip(COLUMNS, X[oddest], strict=True)))
    for i, name in enumerate(COLUMNS):
        print(f"  {name:<26} more than usual payments: {np.mean(X[:, i] < X[oddest, i]):.0%}")

    print("\nThe whole list")
    for name, score in scores.items():
        print(f"  {name:<16} quality {quality(score, theft):.2f}")


if __name__ == "__main__":
    main()
