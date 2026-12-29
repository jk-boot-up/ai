"""Follows a bicycle rental that wants to know how many bicycles it will need tomorrow."""

import numpy as np
from boost import Boosting, mistake

COLUMNS = ["temperature", "rain", "weekend"]


def rentals(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Bicycles rented on a day: more when it is warm but not hot, fewer in the rain, more at the weekend."""
    rng = np.random.default_rng(seed)
    X = np.column_stack([rng.uniform(0, 35, n), rng.exponential(2, n), rng.random(n) < 2 / 7]).round(1)
    return X, (120 - 0.35 * (X[:, 0] - 24) ** 2 - 12 * np.minimum(X[:, 1], 5) + 30 * X[:, 2] + rng.normal(0, 10, n)).clip(0).round()


def main() -> None:
    X, y = rentals(400, 1)
    X_new, y_new = rentals(1000, 2)
    print("Bicycles on a day")
    for row, bikes in zip(X[:3], y[:3], strict=True):
        print(f"  {row[0]:>4} degrees, rain {row[1]}, {'weekend' if row[2] else 'weekday'}: {bikes:.0f} bicycles")

    model = Boosting(300, 0.1).fit(X, y)
    print("\nThe beginning: the average")
    print(f"  {model.start:.0f} bicycles for every day: wrong by {mistake(np.full(1000, model.start), y_new):.0f}")

    print("\nThe helpers")
    for helper in model.team[:3]:
        print(f"  {COLUMNS[helper.column]} up to {helper.place:.1f}: {helper.left:+.0f}, otherwise {helper.right:+.0f}")

    print("\nOne day, step by step")
    day = np.array([[24.0, 0.0, 1.0]])
    for k in (0, 1, 2, 10, 50, 300):
        print(f"  after {k:>3} helpers: {model.predict(day, k)[0]:.0f} bicycles")

    print("\nA team of small helpers")
    for k in (1, 10, 50, 300):
        print(f"  {k:>3} helpers: wrong by {mistake(model.predict(X_new, k), y_new):.1f} on new days")

    print("\nHow much to trust each helper")
    for rate in (1.0, 0.1, 0.01):
        m = Boosting(300, rate).fit(X, y)
        print(f"  a rate of {rate:<4}: known days {mistake(m.predict(X), y):.1f}, new days {mistake(m.predict(X_new), y_new):.1f}")

    print("\nToo many helpers on few days")
    few = rentals(40, 3)
    m = Boosting(3000, 0.3).fit(*few)
    marks = {k: mistake(m.predict(X_new, k), y_new) for k in (5, 20, 100, 3000)}
    for k, v in marks.items():
        print(f"  {k:>4} helpers, 40 days: known {mistake(m.predict(few[0], k), few[1]):>4.1f}, new {v:.1f}")


if __name__ == "__main__":
    main()
