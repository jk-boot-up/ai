"""Follows the telephone company again, now with three possible answers for each customer."""

import numpy as np
from leaving import ANSWERS, customers, honesty, model, softmax


def main() -> None:
    X, y = customers(1000, 1)
    X_new, y_new = customers(2000, 2)
    print("Three things can happen")
    for i, name in enumerate(ANSWERS):
        print(f"  {name:<17} {np.mean(y == i):.0%} of the customers")

    m = model().fit(X, y)
    print("\nOne chance for each answer")
    for row in ([6, 1, 40], [1, 8, 65], [0, 9, 30]):
        p = m.predict_proba([row])[0]
        print(f"  {row[0]} complaints, {row[1]} years, bill {row[2]}: " + ", ".join(f"{n} {v:.0%}" for n, v in zip(ANSWERS, p, strict=True)))

    print("\nThe chances add up to one")
    z = m.decision_function(X_new[:1])
    print(f"  three numbers {[round(float(v), 1) for v in z[0]]} become {[round(float(v), 2) for v in softmax(z)[0]]}")
    print(f"  the library says the same: {np.allclose(softmax(m.decision_function(X_new)), m.predict_proba(X_new))}")

    print("\nHow good is it")
    print(f"  right for {m.score(X_new, y_new):.0%} of 2,000 new customers; always \"{ANSWERS[np.bincount(y).argmax()]}\": {np.mean(y_new == np.bincount(y).argmax()):.0%}")

    print("\nAre the chances honest")
    for said, happened, n in honesty(m.predict_proba(X_new)[:, 2], y_new == 2):
        print(f"  {n:>4} customers with about {said:.0%}: {happened:.0%} have left")


if __name__ == "__main__":
    main()
