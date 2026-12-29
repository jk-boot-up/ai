"""Follows the search for a flat again, now with the floor and the way to the station."""

import numpy as np
from flats import COLUMNS, by_numpy, fit, flats, usual_mistake


def main() -> None:
    old, new = flats(150, 1), flats(500, 2)
    print("Three columns and a price")
    print("  size  floor  minutes  price")
    for row in old.head(3).itertuples(index=False):
        print(f"  {row[0]:>4}{row[1]:>7}{row[2]:>9}{row[3]:>7.0f}")

    print("\nFrom one column to three")
    for columns in (["size"], ["size", "floor"], COLUMNS):
        model = fit(old, columns)
        print(f"  {' + '.join(columns):<39} wrong by {usual_mistake(model, new, columns):.0f} thousand, explains {model.score(new[columns], new['price']):.0%}")

    model = fit(old, COLUMNS)
    print("\nWhat the model has learned")
    for name, weight in zip(COLUMNS, model.coef_, strict=True):
        print(f"  {name:<23} {weight:+.1f} thousand for each one more")
    print(f"  {'start':<23} {model.intercept_:+.1f}")

    print("\nThe same without the library")
    print(f"  NumPy finds the same numbers: {np.allclose(by_numpy(old[COLUMNS].to_numpy(), old['price'].to_numpy()), [*model.coef_, model.intercept_])}")

    print("\nThe largest number is not the most important one")
    for name, weight in zip(COLUMNS, model.coef_, strict=True):
        print(f"  {name:<23} moves the price by about {abs(weight) * old[name].std():.0f} thousand from flat to flat")

    print("\nTwo columns that say the same")
    twin = old.assign(feet=old["size"] * 10.76 + np.random.default_rng(0).normal(0, 5, len(old)))
    both = fit(twin, ["size", "feet"])
    print(f"  size {both.coef_[0]:+.1f}, the same size in square feet {both.coef_[1]:+.2f}; the size alone was {fit(old, ['size']).coef_[0]:+.1f}")


if __name__ == "__main__":
    main()
