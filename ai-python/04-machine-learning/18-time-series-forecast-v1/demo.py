"""Follows an ice cream seller who has to order milk on Sunday for the whole next week."""

import numpy as np
from sales import WEEK, Forecaster, rolling_exam, same_as_last_week, smooth

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def ice_cream(weeks: int = 16, seed: int = 0) -> np.ndarray:
    """Ice creams sold on each day in spring: more every week, most at the weekend, and some luck."""
    rng = np.random.default_rng(seed)
    t = np.arange(weeks * WEEK)
    return (100 + 1.2 * t + np.array([-25, -20, -10, -5, 10, 35, 15])[t % WEEK] + rng.normal(0, 8, len(t))).round()


def main() -> None:
    sales = ice_cream()
    past, future = sales[:-WEEK], sales[-WEEK:]
    print("Ice cream in spring")
    for name, week in (("the first week", sales[:WEEK]), ("the last known week", past[-WEEK:])):
        print(f"  {name:<20} " + ", ".join(f"{d} {v:.0f}" for d, v in zip(DAYS, week, strict=True)))

    print("\nA level that follows")
    bumpy = past[-14:]
    for trust in (0.1, 0.5, 0.9):
        print(f"  trust {trust}: the level jumps by {np.abs(np.diff(smooth(past, trust)))[-14:].mean():.0f} a day; the sales jump by {np.abs(np.diff(bumpy)).mean():.0f}")

    model = Forecaster().fit(past)
    print("\nWhat it has learned")
    print(f"  level {model.level:.0f}, {model.trend:+.1f} a day")
    print("  the week: " + ", ".join(f"{d} {v:+.0f}" for d, v in zip(DAYS, model.week, strict=True)))

    print("\nThe next week")
    said = [model.ahead(d) for d in range(1, WEEK + 1)]
    for d, a, b in zip(DAYS, said, future, strict=True):
        print(f"  {d}: forecast {a:.0f}, really {b:.0f}")

    print("\nA fair exam")
    ways = {
        "like the last day": lambda s, n: np.full(n, s[-1]),
        "the average so far": lambda s, n: np.full(n, s.mean()),
        "like last week": same_as_last_week,
        "level, trend and week": lambda s, n: np.array([m.ahead(d) for m in [Forecaster().fit(s)] for d in range(1, n + 1)]),
    }
    for name, way in ways.items():
        print(f"  {name:<22} wrong by {rolling_exam(sales, way, 6 * WEEK):.0f} a day")

    print("\nFar ahead")
    far = Forecaster().fit(sales)
    print(f"  in half a year it expects {far.ahead(182):.0f} a day, in the middle of autumn")


if __name__ == "__main__":
    main()
