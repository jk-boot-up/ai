"""Follows an alarm that can tell a fire from burnt toast, and is tested as it should be."""

import numpy as np
from alarm import KINDS, limit_for, model, nights, summary, table
from sklearn.metrics import precision_score, recall_score


def main() -> None:
    X, y = nights(10_000, 1)
    X_choose, y_choose = nights(10_000, 2)
    X_new, y_new = nights(10_000, 3)
    m = model().fit(X, y)
    said = m.predict(X_new)
    print("Three answers in one table")
    print("  it was      said quiet  said toast  said fire")
    for name, row in zip(KINDS, table(y_new, said), strict=True):
        print(f"  {name:<8}{row[0]:>14,}{row[1]:>12,}{row[2]:>11,}")
    print(f"  right in {np.mean(said == y_new):.0%} of all nights")

    print("\nOne look at each row")
    for i, name in enumerate(KINDS):
        print(f"  {name:<6} found {recall_score(y_new == i, said == i):.0%}, right when it says so {precision_score(y_new == i, said == i):.0%}")

    print("\nA limit that finds 95 of 100 fires")
    limit = limit_for(m.predict_proba(X_choose)[:, 2], y_choose == 2, 0.95)
    rings = m.predict_proba(X_new)[:, 2] >= limit
    print(f"  chosen on other nights: ring when the chance of a fire is above {limit:.0%}")
    print(f"  on new nights: {recall_score(y_new == 2, rings):.0%} of the fires found, {np.sum(rings & (y_new != 2))} false alarms in 10,000 nights")

    print("\nRare things need the right curve")
    for share in (0.02, 0.002):
        X_rare, y_rare = nights(100_000, 4, share)
        both = summary(m.predict_proba(X_rare)[:, 2], y_rare == 2)
        print(f"  {share * 1000:>3.0f} fires in 1,000 nights: area under the ROC curve {both[0]:.2f}, under precision and recall {both[1]:.2f}")

    print("\nMake the rare ones count more")
    for balanced in (False, True):
        s = model(balanced).fit(X, y).predict(X_new)
        print(f"  {'balanced' if balanced else 'as it is':<9} fires found {recall_score(y_new == 2, s == 2):.0%}, false fire alarms {np.sum((s == 2) & (y_new != 2))}")


if __name__ == "__main__":
    main()
