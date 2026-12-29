"""Follows the bicycle rental again, now with a broken rain gauge and a boss who wants to be on the safe side."""

import numpy as np
from boost import between, boosting, filled, rentals, rivals


def main() -> None:
    X, y = rentals(2000, 1)
    X_new, y_new = rentals(1000, 2)
    print("Days with holes")
    for row, bikes in zip(X[8:11], y[8:11], strict=True):
        print(f"  {row[0]:>4} degrees, rain {'unknown' if np.isnan(row[1]) else row[1]}, {'weekend' if row[2] else 'weekday'}, month {row[3]:.0f}: {bikes:.0f} bicycles")
    print(f"  the rain is unknown on {np.isnan(X[:, 1]).mean():.0%} of all days")

    print("\nThree models")
    for name, model in rivals().items():
        a, b = (filled(X), filled(X_new)) if name == "a straight line" else (X, X_new)
        print(f"  {name:<22} wrong by {np.abs(model.fit(a, y).predict(b) - y_new).mean():.1f} bicycles")

    model = boosting().fit(X, y)
    print("\nIt stops by itself")
    print(f"  up to 1,000 trees were allowed, and it stopped after {model.n_iter_}")

    print("\nA hole is a value too")
    for name, rain in (("no rain", 0.0), ("heavy rain", 6.0), ("unknown", np.nan)):
        print(f"  22 degrees, weekend, June, {name}: {model.predict([[22, rain, 1, 6]])[0]:.0f} bicycles")

    print("\nHow many to have ready")
    low, high = between(X, y)
    a, b = low.predict(X_new), high.predict(X_new)
    for row in ([22, 0.0, 1, 6], [5, 3.0, 0, 1]):
        print(f"  {row[0]} degrees, rain {row[1]:g}: between {low.predict([row])[0]:.0f} and {high.predict([row])[0]:.0f} bicycles")
    print(f"  {np.mean((y_new >= a) & (y_new <= b)):.0%} of the new days lie in between; 80% was the plan")


if __name__ == "__main__":
    main()
