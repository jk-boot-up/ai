"""Noticing that the world has changed, with finished tests, a detective, and a report that you can show to others."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, ks_2samp
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_predict

COLOURS = ["black", "brown", "red"]


def orders(n: int, seed: int, what: str = "quiet") -> pd.DataFrame:
    """A shoe shop. Something can change: the people get younger, a colour comes into fashion, or something that no single column shows."""
    rng = np.random.default_rng(seed)
    age = rng.normal(45, 12, n)
    price = 40 + age * 0.8 + rng.normal(0, 8, n)  # older customers usually buy dearer shoes
    colour = rng.choice(COLOURS, n, p=[0.6, 0.3, 0.1])
    if what == "younger":
        age -= 10
    if what == "fashion":
        colour = rng.choice(COLOURS, n, p=[0.4, 0.3, 0.3])
    if what == "hidden":  # the same ages and the same prices, but they no longer belong together
        price = rng.permutation(price)
    return pd.DataFrame({"age": age.clip(16, 90), "price": price, "colour": colour})


def compare(before: pd.DataFrame, now: pd.DataFrame) -> pd.DataFrame:
    """One finished test for each column. p says how often pure chance would bring about such a difference."""
    rows = []
    for c in before.columns:
        if before[c].dtype.kind == "f":
            r = ks_2samp(before[c], now[c])  # for numbers: the largest distance between the two curves
            rows.append((c, r.statistic, r.pvalue))
        else:
            counts = pd.concat([before[c].value_counts(), now[c].value_counts()], axis=1).fillna(0)  # for words: count them
            share = counts / counts.sum()
            rows.append((c, float((share.iloc[:, 0] - share.iloc[:, 1]).abs().max()), chi2_contingency(counts).pvalue))
    return pd.DataFrame(rows, columns=["column", "distance", "p"])


def alarms(t: pd.DataFrame, limit: float = 0.01, enough: float = 0.1) -> list[str]:
    """Only shouts if it is no accident, and also large enough to matter. With several columns, the limit is shared among them."""
    return list(t.loc[(t["p"] < limit / len(t)) & (t["distance"] > enough), "column"])


def detective(before: pd.DataFrame, now: pd.DataFrame) -> float:
    """Can a model tell from an order whether it is an old one or a new one? 50 in 100 means that it is only guessing: nothing has changed."""
    x = pd.concat([before, now], ignore_index=True)
    x["colour"] = pd.Categorical(x["colour"], COLOURS).codes
    y = np.r_[np.zeros(len(before)), np.ones(len(now))]
    m = HistGradientBoostingClassifier(max_iter=60, max_depth=4, random_state=0)
    order = np.random.default_rng(0).permutation(len(x))
    got = cross_val_predict(m, x.iloc[order], y[order], cv=3)
    return float((got == y[order]).mean())


def report(before: pd.DataFrame, weeks: dict[str, pd.DataFrame], file: Path) -> pd.DataFrame:
    """A page that also makes sense to people who do not write programs."""
    rows = []
    for name, now in weeks.items():
        a, d = alarms(compare(before, now)), detective(before, now)
        rows.append(
            {"week": name, "columns": ", ".join(a) or "none", "detective": f"{d:.0%}", "verdict": "have a look" if a or d > 0.58 else "all quiet"}
        )
    t = pd.DataFrame(rows)
    file.write_text(f"<!DOCTYPE html><meta charset='utf-8'><title>Shoe shop</title><h1>Has anything changed?</h1>{t.to_html(index=False)}")
    return t
