"""Follows a wine merchant who wants to know from which grower a bottle comes."""

import numpy as np
from forest import forest, importance, spread, tree, wines, with_noise
from sklearn.model_selection import train_test_split


def main() -> None:
    X, y, names = wines()
    print("Wines from three growers")
    print(f"  {len(X)} bottles, {len(names)} measurements each, such as {', '.join(names[:3])}")
    print(f"  bottles from each grower: {', '.join(str(n) for n in np.bincount(y))}")

    print("\nOne tree and a forest")
    for name, model in (("one tree", tree), ("100 trees", lambda s: forest(100, s))):
        average, worst, best = spread(model, X, y)
        print(f"  {name:<10} {average:.0%} right, between {worst:.0%} and {best:.0%} when only the luck changes")

    X_old, X_new, y_old, y_new = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    print("\nHow many trees")
    for trees in (1, 5, 25, 100):
        marks = [forest(trees, s).fit(X_old, y_old).score(X_new, y_new) for s in range(5)]
        print(f"  {trees:>3} trees: {np.mean(marks):.0%}")

    print("\nThe exam for free")
    model = forest(200, oob_score=True).fit(X_old, y_old)
    print(f"  from inside: {model.oob_score_:.0%}, on new bottles: {model.score(X_new, y_new):.0%}")

    print("\nWhat tells the growers apart")
    for name, loss in importance(model, X_new, y_new, names):
        print(f"  {name:<28} {loss * 100:>4.1f} points worse when mixed up")

    print("\nTwo columns of pure chance")
    noisy = with_noise(X_old)
    m = forest(200).fit(noisy, y_old)
    print(f"  a column of random numbers gets {m.feature_importances_[-2]:.1%} importance, a random yes or no {m.feature_importances_[-1]:.1%}")
    test = with_noise(X_new, 1)
    honest = dict(importance(m, test, y_new, [*names, "random", "yes or no"], 15))
    print(f"  mixed up on new bottles: {honest['random'] * 100:+.1f} and {honest['yes or no'] * 100:+.1f} points")


if __name__ == "__main__":
    main()
