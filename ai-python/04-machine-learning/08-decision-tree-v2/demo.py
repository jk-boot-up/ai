"""Follows the tennis players again, now with a thermometer, a wind gauge and a rain gauge."""

from sklearn.tree import DecisionTreeClassifier
from tree import COLUMNS, as_text, best_cut, cut_back, days


def main() -> None:
    X, y = days(600, 1)
    X_new, y_new = days(3000, 2)
    print("Days as numbers")
    for row, answer in zip(X[:3], y[:3], strict=True):
        print(f"  {row[0]:>4} degrees, wind {row[1]:>4}, rain {row[2]:>3}: {'played' if answer else 'stayed at home'}")

    print("\nWhere to cut")
    for i, name in enumerate(COLUMNS):
        place, mixed = best_cut(X[:, i], y)
        print(f"  {name:<11} best cut at {place:>4.1f}, still mixed {mixed:.3f}")
    stump = DecisionTreeClassifier(max_depth=1).fit(X, y)
    print(f"  the library begins with {COLUMNS[stump.tree_.feature[0]]} at {stump.tree_.threshold[0]:.1f}")

    full = DecisionTreeClassifier(random_state=0).fit(X, y)
    search = cut_back(X, y)
    small = search.best_estimator_
    print("\nFull tree and cut tree")
    for name, tree in (("full", full), ("cut back", small)):
        print(f"  {name:<9} {tree.get_n_leaves():>3} leaves, known days {tree.score(X, y):.0%}, new days {tree.score(X_new, y_new):.0%}")

    print("\nRead the tree")
    for line in as_text(small):
        print(f"  {line}")

    print("\nWhat mattered")
    for name, share in zip(COLUMNS, small.feature_importances_, strict=True):
        print(f"  {name:<11} {share:.0%}")

    print("\nA nervous model")
    roots = [DecisionTreeClassifier(random_state=0).fit(*days(60, s)) for s in range(8)]
    for t in roots[:4]:
        print(f"  other sixty days: first question about {COLUMNS[t.tree_.feature[0]]} at {t.tree_.threshold[0]:.1f}, {t.get_n_leaves()} leaves, new days {t.score(X_new, y_new):.0%}")


if __name__ == "__main__":
    main()
