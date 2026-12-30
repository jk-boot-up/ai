"""From a messy table to a model that can be trusted: one recipe that prepares, learns and guesses."""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

NUMBERS, WORDS, DATES = ["age", "income"], ["city", "pet"], ["since"]
CITIES = ["Bern", "Basel", "Zurich"]


def members(n: int = 1500, seed: int = 0) -> tuple[pd.DataFrame, pd.Series]:
    """Members of a sports club, as they really look in a notebook: holes, different spellings, dates as text. Who stays for another year?"""
    rng = np.random.default_rng(seed)
    age, months = rng.uniform(16, 75, n), rng.integers(0, 120, n)
    income = np.exp(rng.normal(8.4, 0.6, n))
    city, pet = rng.integers(0, 3, n), rng.choice(["dog", "cat", "none"], n)
    wish = 0.9 * np.log1p(months / 12) + 0.7 * (city == 0) - 0.6 * (city == 2) + 0.8 * (pet == "dog") + 0.8 * (np.log(income) - 8.4) - 0.012 * (age - 40) - 1.0
    stays = rng.random(n) < 1 / (1 + np.exp(-1.6 * wish))
    spelled = [rng.choice([CITIES[c], CITIES[c].upper(), " " + CITIES[c].lower() + " "], p=[0.7, 0.15, 0.15]) for c in city]
    since = pd.Timestamp("2024-01-01") - pd.to_timedelta(months * 30, unit="D")
    table = pd.DataFrame({"age": age.round(), "income": income.round(-1), "city": spelled, "pet": pet, "since": since.strftime("%Y-%m-%d")})
    table.loc[rng.random(n) < 0.12, "age"] = np.nan
    table.loc[rng.random(n) < 0.2, "income"] = np.nan
    table["pet"] = table["pet"].mask(rng.random(n) < 0.1)
    return table, pd.Series(stays, name="stays")


def tidy_words(table: pd.DataFrame) -> pd.DataFrame:
    """The same city always gets the same spelling."""
    return table.apply(lambda column: column.astype("str").str.strip().str.lower().where(column.notna()))


def years_since(table: pd.DataFrame) -> pd.DataFrame:
    """A date as text says nothing to a model. The years since then do."""
    return table.apply(lambda column: (pd.Timestamp("2024-01-01") - pd.to_datetime(column)).dt.days / 365.25)


def recipe() -> Pipeline:
    """All steps in one object. Everything that must be learned, such as averages, is learned from the training data only."""
    even = FunctionTransformer(np.log1p, feature_names_out="one-to-one")
    tidy = FunctionTransformer(tidy_words, feature_names_out="one-to-one")
    years = FunctionTransformer(years_since, feature_names_out="one-to-one")
    unknown = SimpleImputer(strategy="constant", fill_value="unknown", missing_values=np.nan)
    numbers = make_pipeline(SimpleImputer(strategy="median", add_indicator=True), even, StandardScaler())
    words = make_pipeline(tidy, unknown, OneHotEncoder(handle_unknown="ignore"))
    dates = make_pipeline(years, even, StandardScaler())
    parts = [("numbers", numbers, NUMBERS), ("words", words, WORDS), ("dates", dates, DATES)]
    prepare = ColumnTransformer(parts, verbose_feature_names_out=False)
    return Pipeline([("prepare", prepare), ("model", LogisticRegression(max_iter=500))])


def careless(table: pd.DataFrame, stays: pd.Series) -> tuple[float, int]:
    """What many people do first: throw away every row with a hole, and use only the numbers. Returns the mark and how many rows are left."""
    whole = table.dropna()
    model = make_pipeline(StandardScaler(), LogisticRegression())
    return float(cross_val_score(model, whole[NUMBERS], stays[whole.index], cv=5).mean()), len(whole)


def mark(model: Pipeline, table: pd.DataFrame, stays: pd.Series) -> float:
    return float(cross_val_score(model, table, stays, cv=5).mean())
