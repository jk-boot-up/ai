"""Follows a post office that reads handwritten digits by comparing them with old ones."""

import numpy as np
from fruit import best_model, crowded, digits, distances_needed


def main() -> None:
    X, X_new, y, y_new = digits()
    print("Handwritten digits")
    print(f"  {len(X):,} known pictures, {len(X_new)} new ones, {X.shape[1]} points each")
    for row in X[0].reshape(8, 8):
        print("  " + "".join("#" if v > 10 else "+" if v > 4 else "." for v in row))
    print(f"  this is a {y[0]}")

    search = best_model(X, y)
    print("\nHow many neighbours")
    for params, score in zip(search.cv_results_["params"], search.cv_results_["mean_test_score"], strict=True):
        if params["kneighborsclassifier__weights"] == "uniform":
            print(f"  {params['kneighborsclassifier__n_neighbors']:>2} neighbours: {score:.1%}")
    print(f"  chosen: {search.best_params_['kneighborsclassifier__n_neighbors']} neighbours, votes: {search.best_params_['kneighborsclassifier__weights']}")

    print("\nThe exam")
    said = search.predict(X_new)
    print(f"  {search.score(X_new, y_new):.1%} right on new digits, {np.sum(said != y_new)} mistakes in {len(y_new)}")
    wrong = [(int(t), int(s)) for t, s in zip(y_new, said, strict=True) if t != s]
    print(f"  the first mistakes: {', '.join(f'a {t} taken for a {s}' for t, s in wrong[:3])}")

    print("\nFinding neighbours without looking at all of them")
    rng = np.random.default_rng(0)
    for n in (1000, 100_000):
        print(f"  {n:>7,} points on a map: about {distances_needed(rng.random((n, 2)), rng.random((200, 2))):.0f} distances for one question")

    print("\nWhen everything is far away")
    for d in (2, 10, 100, 1000):
        print(f"  {d:>4} numbers for each thing: the nearest is {crowded(d):.0%} as far as the farthest")


if __name__ == "__main__":
    main()
