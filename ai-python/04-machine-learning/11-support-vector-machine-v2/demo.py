"""Follows the road builder to a bent river, where no straight street will do."""

import numpy as np
from sklearn.svm import SVC
from street import by_hand, moons, nearness, search


def main() -> None:
    X, y = moons(200, 1)
    X_new, y_new = moons(2000, 2)
    print("Two villages along a bent river")
    for kernel, name in (("linear", "a straight street"), ("rbf", "a bent street")):
        model = SVC(kernel=kernel).fit(X, y)
        print(f"  {name:<18} {model.score(X_new, y_new):.0%} right for new houses")

    print("\nHow near is near")
    place = np.array([[0.0, 0.0]])
    for distance in (0.0, 0.5, 1.0, 2.0):
        print(f"  {distance:g} apart: nearness " + ", ".join(f"{nearness(place, place + [distance, 0], g)[0, 0]:.2f}" for g in (0.1, 1, 10)))
    print("  for a gamma of 0.1, 1 and 10")

    model = SVC(gamma=1.0).fit(X, y)
    print("\nWhat the model remembers")
    print(f"  {len(model.support_vectors_)} of {len(X)} houses, and a weight for each")
    print(f"  adding up the nearness by hand gives the same answer: {np.allclose(by_hand(model, X_new), model.decision_function(X_new))}")

    print("\nToo stiff, too nervous")
    for gamma in (0.01, 1, 1000):
        m = SVC(gamma=gamma).fit(X, y)
        print(f"  gamma {gamma:>5}: known houses {m.score(X, y):.0%}, new houses {m.score(X_new, y_new):.0%}, remembers {len(m.support_)}")

    found = search(X, y)
    print("\nLet the library search")
    print(f"  20 settings with five exams each: C {found.best_params_['svc__C']}, gamma {found.best_params_['svc__gamma']}, new houses {found.score(X_new, y_new):.0%}")


if __name__ == "__main__":
    main()
