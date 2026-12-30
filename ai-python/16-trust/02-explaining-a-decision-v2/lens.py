"""Why does the model say that? A library shares out the answer among many columns, and in doing so, finds a column that should not be there."""

import warnings
from math import factorial

import numpy as np
import pandas as pd
import shap
from sklearn.ensemble import GradientBoostingRegressor

warnings.filterwarnings("ignore")
NOISE = [f"note {c}" for c in "abcdefgh"]


def flats(n: int = 1500, seed: int = 0, leak: bool = False) -> tuple[pd.DataFrame, np.ndarray]:
    """Flats in a town, and their rent. With `leak`, somebody has put a column into the table that is only known when the rent is."""
    rng = np.random.default_rng(seed)
    size, km, floor, year = rng.uniform(25, 130, n), rng.gamma(2, 2, n), rng.integers(0, 9, n), rng.integers(1900, 2025, n)
    lift, garden, noisy = rng.random(n) < 0.4, rng.random(n) < 0.2, rng.random(n) < 0.3
    rent = 200 + 9 * size - 35 * km - 80 * noisy + 90 * garden + np.where(lift, 12 * floor, -25 * floor) + 0.8 * (year - 1900) + rng.normal(0, 40, n)
    t = pd.DataFrame({"size": size, "km to the centre": km, "floor": floor, "year": year, "lift": lift, "garden": garden, "noisy": noisy}).astype(
        float
    )
    for c in NOISE:
        t[c] = rng.normal(0, 1, n)  # eight columns without any meaning
    if leak:
        t["insurance"] = rent * 0.1 + rng.normal(0, 3, n)  # it is worked out from the rent
    return t, rent


class Lens:
    """A model of many small trees, and the library that looks into it. For trees, there is a short cut through all the orders."""

    def __init__(self, t: pd.DataFrame, rent: np.ndarray) -> None:
        self.columns = list(t.columns)
        self.model = GradientBoostingRegressor(n_estimators=150, max_depth=3, learning_rate=0.1, random_state=0).fit(t, rent)
        self.inside = shap.TreeExplainer(self.model)
        self.base = float(np.ravel(self.inside.expected_value)[0])  # what the model says if it knows nothing at all

    def shares(self, t: pd.DataFrame) -> pd.DataFrame:
        """For each flat and each column: how many euros does it add or take away?"""
        return pd.DataFrame(self.inside.shap_values(t), columns=self.columns, index=t.index)

    def why(self, t: pd.DataFrame, i: int, n: int = 4) -> list[tuple[str, float]]:
        """The most important reasons for one flat."""
        s = self.shares(t.loc[[i]]).iloc[0]
        return [(c, float(s[c])) for c in s.abs().sort_values(ascending=False).index[:n]]

    def for_everybody(self, t: pd.DataFrame) -> pd.Series:
        return self.shares(t).abs().mean().sort_values(ascending=False)

    def off(self, t: pd.DataFrame, rent: np.ndarray) -> float:
        return float(np.abs(self.model.predict(t) - rent).mean())


def by_floor(lens: Lens, t: pd.DataFrame, lift: bool) -> tuple[float, float]:
    """The share of the floor, at the bottom and at the top, for houses with or without a lift."""
    s = lens.shares(t)["floor"] + lens.shares(t)["lift"]
    g = t["lift"] == lift
    return float(s[g & (t["floor"] <= 1)].mean()), float(s[g & (t["floor"] >= 7)].mean())


def orders(columns: int) -> int:
    """In how many orders can the columns come into the room?"""
    return factorial(columns)
