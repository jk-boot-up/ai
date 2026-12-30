"""Follows a cooking contest: who is the best cook, and was the winner only lucky?"""

import numpy as np
from choose import by_chance, choose, dice, exams, folds, honest, neighbours


def dishes(n: int = 120, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """How salty and how spicy a dish is, and whether the guests like it. Taste is a circle around the middle, with some moods."""
    rng = np.random.default_rng(seed)
    X = rng.normal(0, 1, (n, 2))
    return X, ((X**2).sum(axis=1) < 1.4) ^ (rng.random(n) < 0.15)


def main() -> None:
    X, y = dishes()
    X_new, y_new = dishes(5000, 99)
    print("One exam is a lottery")
    model = neighbours(5)
    marks = [exams(model, X, y, folds(len(y), 5, np.random.default_rng(s))[:1])[0] for s in range(8)]
    print(f"  the same model in eight single exams: {', '.join(f'{m:.0%}' for m in marks)}")

    print("\nEverybody is examined once")
    each = exams(model, X, y, folds(len(y), 5, np.random.default_rng(0)))
    print(f"  five piles: {', '.join(f'{m:.0%}' for m in each)}; average {each.mean():.0%}")
    averages = [exams(model, X, y, folds(len(y), 5, np.random.default_rng(s))).mean() for s in range(8)]
    print(f"  the average of five, repeated: from {min(averages):.0%} to {max(averages):.0%}")

    print("\nChoose the best")
    cooks = {f"{k} neighbours": neighbours(k) for k in (1, 3, 5, 9, 15, 31, 61)}
    piles = folds(len(y), 5, np.random.default_rng(0))
    for name, cook in cooks.items():
        print(f"  {name:<14} {exams(cook, X, y, piles).mean():.0%}")
    name, mark = choose(cooks, X, y, 5, np.random.default_rng(0))
    print(f"  the winner: {name}; on 5,000 new dishes {np.mean(cooks[name](X, y, X_new) == y_new):.0%}")

    print("\nA hundred dice")
    gamblers = {f"die {s}": dice(s) for s in range(100)}
    _, lucky = choose(gamblers, X, y, 5, np.random.default_rng(0))
    print(f"  the best of a hundred dice: {lucky:.0%} right")
    print(f"  with an exam around the choice: {honest(gamblers, X, y, 5, np.random.default_rng(0)):.0%}")
    print(f"  the neighbours, chosen and then examined: {honest(cooks, X, y, 5, np.random.default_rng(0)):.0%}")

    print("\nReally better, or only lucky")
    rng = np.random.default_rng(0)
    right = {k: neighbours(k)(X, y, X_new[:200]) == y_new[:200] for k in (1, 5, 9)}
    for a, b in ((5, 9), (5, 1)):
        gap = right[a].mean() - right[b].mean()
        print(f"  {a} against {b} neighbours: {gap * 100:+.1f} points; pure luck would do this in {by_chance(right[a], right[b], rng):.0%} of the cases")


if __name__ == "__main__":
    main()
