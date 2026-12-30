"""Forecasting with pandas and scikit-learn: the past becomes columns, and the exam always lies in the future."""

import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def ice_cream(days: int = 1096, seed: int = 0) -> pd.DataFrame:
    """Three years: a season, a weekend, more customers every year, and hot days that come in groups."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2022-01-01", periods=days, freq="D")
    t = np.arange(days)
    swing = np.zeros(days)
    for i in range(1, days):
        swing[i] = 0.75 * swing[i - 1] + rng.normal(0, 2.2)
    heat = 12 - 10 * np.cos(2 * np.pi * (dates.day_of_year.to_numpy() - 15) / 365.25) + swing
    sold = 60 + 0.05 * t + 5 * np.maximum(heat - 8, 0) + 40 * (dates.day_of_week >= 5) + rng.normal(0, 9, days)
    return pd.DataFrame({"sold": sold.round().clip(0), "heat": heat.round(1)}, index=dates)


def columns(data: pd.DataFrame, ahead: int = 7) -> pd.DataFrame:
    """Only what is known `ahead` days before: sales of the past, the weekday, and the place in the year."""
    s, year = data["sold"], 2 * np.pi * data.index.day_of_year.to_numpy() / 365.25
    known = s.shift(ahead)
    table = pd.DataFrame({
        "last_known": known, "week_before": s.shift(max(7, ahead)), "average_week": known.rolling(7).mean(), "average_month": known.rolling(28).mean(),
        "weekday": data.index.day_of_week, "year_sin": np.sin(year), "year_cos": np.cos(year), "sold": s,
    }, index=data.index)
    return table.dropna()


def line() -> object:
    prepare = make_column_transformer((OneHotEncoder(), ["weekday"]), remainder=StandardScaler())
    return make_pipeline(prepare, Ridge(1.0))


def trees() -> object:
    return HistGradientBoostingRegressor(max_iter=150, learning_rate=0.06, max_leaf_nodes=12, random_state=0)


def exam(model, table: pd.DataFrame, honest: bool = True) -> float:
    """How many ice creams it is wrong by. The honest exam always tests later days than it learned from, with a week in between."""
    X, y = table.drop(columns="sold"), table["sold"]
    split = TimeSeriesSplit(5, test_size=120, gap=7) if honest else KFold(5, shuffle=True, random_state=0)
    return float(-cross_val_score(model, X, y, cv=split, scoring="neg_mean_absolute_error").mean())


def last_week(table: pd.DataFrame) -> float:
    """The simple rival, on the same days as the honest exam."""
    days = np.concatenate([test for _, test in TimeSeriesSplit(5, test_size=120, gap=7).split(table)])
    part = table.iloc[days]
    return float((part["sold"] - part["week_before"]).abs().mean())
