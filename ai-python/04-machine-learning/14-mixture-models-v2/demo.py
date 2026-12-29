"""Follows a ranger who watches a geyser, and wants to tell visitors how long they have to wait."""

import numpy as np
from mixture import best_number, compare, geyser, mixture, strange, stripes


def main() -> None:
    X, long = geyser()
    print("The geyser")
    for lasts, wait in X[:4]:
        print(f"  lasts {lasts} minutes, then {wait:.0f} minutes until the next")
    print(f"  {len(X)} eruptions in the notebook")

    print("\nHow many kinds of eruption")
    marks = best_number(X)
    for k, mark in marks.items():
        print(f"  {k} {'cloud ' if k == 1 else 'clouds'}: {mark:,.0f}{'  <- the lowest' if mark == min(marks.values()) else ''}")

    model = mixture(X, 2)
    order = np.argsort(model.means_[:, 0])
    print("\nThe two kinds")
    for name, k in zip(("short", "long"), order, strict=True):
        print(f"  {name:<5} {model.weights_[k]:.0%}: lasts {model.means_[k, 0]:.1f} minutes, wait {model.means_[k, 1]:.0f} minutes")

    print("\nSlanted clouds")
    S, kind = stripes()
    hard, soft = compare(S, kind, 3)
    print(f"  three long clouds side by side: k-means {hard:.2f}, mixture {soft:.2f}; 1 is perfect")

    print("\nSomething is strange")
    new = np.array([[4.4, 82.0], [2.0, 90.0], [3.1, 67.0]])
    for (lasts, wait), odd in zip(new, strange(model, X, new), strict=True):
        print(f"  lasts {lasts} minutes, wait {wait:.0f}: {'strange, look at it' if odd else 'normal'}")


if __name__ == "__main__":
    main()
