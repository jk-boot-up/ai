"""Follows a shop that knows thirty facts about each customer, of which only three matter."""

import numpy as np
from curves import curve, line, mistake, shopping, train


def day(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    x = np.sort(rng.uniform(-1, 1, n))
    return x[:, None], 18 + 6 * np.sin(2.5 * x) + rng.normal(0, 1.2, n)


def main() -> None:
    known, new = day(30, 1), day(300, 2)
    print("The temperature of a day, with three kinds of price")
    for kind in ("none", "ridge", "lasso"):
        model = train(curve(kind), *known)
        weights = model[-1].coef_
        print(f"  {kind:<6} known points {mistake(model, *known):.2f}, new points {mistake(model, *new):.2f}, numbers in use {np.sum(np.abs(weights) > 1e-6):>2} of {len(weights)}")

    X, y, names = shopping(50, 1)
    X_new, y_new, _ = shopping(1000, 2)
    print("\nThirty facts about fifty customers")
    print(f"  {', '.join(names[:3])}, and {len(names) - 3} facts that have nothing to do with it")

    print("\nWho falls for the useless facts")
    models = {kind: train(line(kind), X, y) for kind in ("none", "ridge", "lasso")}
    for kind, model in models.items():
        print(f"  {kind:<6} known customers {mistake(model, X, y):>4.1f}, new customers {mistake(model, X_new, y_new):>4.1f}")

    print("\nThe lasso throws facts away")
    for kind, model in models.items():
        used = [n for n, w in zip(names, model[-1].coef_, strict=True) if abs(w) > 1e-6]
        print(f"  {kind:<6} uses {len(used):>2} facts, {sum(n.startswith('useless') for n in used):>2} of them useless")

    print("\nThe strongest facts of the lasso")
    weights = models["lasso"][-1].coef_
    for i in np.argsort(-np.abs(weights))[:4]:
        print(f"  {names[i]:<11} {weights[i]:+.1f}")


if __name__ == "__main__":
    main()
