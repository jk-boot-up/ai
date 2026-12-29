"""Boosting with scikit-learn's quick histogram trees: early stopping, missing values, and an answer with a range."""

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression

COLUMNS = ["temperature", "rain", "weekend", "month"]


def rentals(n: int, seed: int, broken: float = 0.1) -> tuple[np.ndarray, np.ndarray]:
    """Bicycles rented on a day. The rain gauge is broken on some days, and then there is no value (NaN)."""
    rng = np.random.default_rng(seed)
    month = rng.integers(1, 13, n)
    temperature = 12 - 11 * np.cos((month - 1) / 12 * 2 * np.pi) + rng.normal(0, 4, n)
    rain, weekend = rng.exponential(2, n), rng.random(n) < 2 / 7
    warm = 130 * np.exp(-(((temperature - 24) / 12) ** 2))
    y = warm * (1 - 0.16 * np.minimum(rain, 5)) * (1 + 0.5 * weekend) + rng.normal(0, 8, n)
    rain = np.where(rng.random(n) < broken, np.nan, rain)
    return np.column_stack([temperature, rain, weekend, month]).round(1), y.clip(0).round()


def boosting(**options) -> HistGradientBoostingRegressor:
    """Stops by itself when a part of the data, kept aside, no longer gets better."""
    return HistGradientBoostingRegressor(**{"max_iter": 1000, "learning_rate": 0.05, "early_stopping": True, "random_state": 0, **options})


def rivals() -> dict:
    forest = RandomForestRegressor(100, min_samples_leaf=3, random_state=0)
    return {"a straight line": LinearRegression(), "a forest of 100 trees": forest, "boosting": boosting()}


def filled(X: np.ndarray) -> np.ndarray:
    """The straight line cannot stand holes: put the usual rain into them."""
    return np.where(np.isnan(X), np.nanmean(X, axis=0), X)


def between(X: np.ndarray, y: np.ndarray, low: float = 0.1, high: float = 0.9) -> tuple:
    """Two models that answer with a low and a high number, so that most days lie in between. Small trees keep them from being too sure."""
    return tuple(boosting(loss="quantile", quantile=q, max_leaf_nodes=4, min_samples_leaf=40).fit(X, y) for q in (low, high))
