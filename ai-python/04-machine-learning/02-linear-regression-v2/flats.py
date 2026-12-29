"""Prices from several columns at once, with scikit-learn and with plain NumPy."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

COLUMNS = ["size", "floor", "minutes to the station"]


def flats(n: int, seed: int) -> pd.DataFrame:
    """Prices in thousands: 3 for each square metre, 4 for each floor, and 2 less for each minute to the station."""
    rng = np.random.default_rng(seed)
    table = pd.DataFrame({"size": rng.integers(30, 121, n), "floor": rng.integers(0, 6, n), "minutes to the station": rng.integers(1, 31, n)})
    table["price"] = (3 * table["size"] + 4 * table["floor"] - 2 * table["minutes to the station"] + 80 + rng.normal(0, 20, n)).round()
    return table


def fit(table: pd.DataFrame, columns: list[str]) -> LinearRegression:
    return LinearRegression().fit(table[columns], table["price"])


def by_numpy(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """The same numbers from the least-squares solver; the last one is the start value."""
    return np.linalg.lstsq(np.column_stack([X, np.ones(len(X))]), y, rcond=None)[0]


def usual_mistake(model: LinearRegression, table: pd.DataFrame, columns: list[str]) -> float:
    """The mean absolute error: by how many thousands the model is usually wrong."""
    return float(np.abs(model.predict(table[columns]) - table["price"]).mean())
