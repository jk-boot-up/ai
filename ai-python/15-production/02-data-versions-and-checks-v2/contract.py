"""The day the data changed, with a finished library: the rules for the data can be read like a contract, and every state can be fetched back."""

import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
import pandera.pandas as pa
from pandera.typing import Series

PRICE = {"bread": 3.5, "cake": 2.8, "roll": 0.6}


def day(n: int, orders: int = 400) -> pd.DataFrame:
    """The sales of a bakery on one day. From day five on, one till sends its prices in cents, and forgets the kind now and then."""
    rng = np.random.default_rng(n)
    kind = rng.choice(list(PRICE), orders)
    t = pd.DataFrame(
        {
            "id": n * 1000 + np.arange(orders),
            "till": rng.integers(1, 5, orders),
            "kind": kind,
            "price": np.round([PRICE[k] for k in kind] * rng.uniform(0.9, 1.1, orders), 2),
            "pieces": rng.integers(1, 6, orders),
        }
    )
    if n >= 5:
        bad = t["till"] == 3
        t.loc[bad, "price"] *= 100
        t.loc[bad & (rng.random(orders) < 0.2), "kind"] = None
    return t


class Sales(pa.DataFrameModel):
    """The contract. Whoever sends us sales has to keep to it."""

    id: Series[int] = pa.Field(unique=True)
    till: Series[int] = pa.Field(isin=[1, 2, 3, 4])
    kind: Series[str] = pa.Field(isin=list(PRICE))
    price: Series[float] = pa.Field(gt=0, lt=10)
    pieces: Series[int] = pa.Field(ge=1, le=50)

    @pa.dataframe_check
    def price_fits_the_kind(cls, t: pd.DataFrame) -> pd.Series:
        """A rule about two columns at the same time: nobody pays the price of a cake for a roll."""
        usual = t["kind"].map(PRICE)
        return usual.isna() | t["price"].between(usual * 0.5, usual * 2)

    class Config:
        strict = True  # no column may be missing, and none may be added in secret


def check(t: pd.DataFrame) -> pd.DataFrame:
    """Looks at everything, and collects all the breaches, and not only the first one. An empty table means that all is well."""
    try:
        Sales.validate(t, lazy=True)
    except pa.errors.SchemaErrors as e:
        return e.failure_cases
    return pd.DataFrame(columns=["column", "check", "index"])


def in_words(breaches: pd.DataFrame) -> dict[str, int]:
    """How many rows break which rule?"""
    names = {
        "not_nullable": "is missing",
        "isin": "is not allowed",
        "less_than": "is too large",
        "greater_than": "is too small",
        "greater_than_or_equal_to": "is too small",
        "less_than_or_equal_to": "is too large",
        "field_uniqueness": "occurs twice",
        "price_fits_the_kind": "does not fit the kind",
    }
    out: dict[str, set] = {}
    for column, rule, row in breaches[["column", "check", "index"]].itertuples(index=False):
        rule = str(rule).split("(")[0]
        column = "price" if rule == "price_fits_the_kind" else column if column in Sales.to_schema().columns else "columns"
        out.setdefault(f"{column} {names.get(rule, 'are not the agreed ones')}", set()).add(row)
    return {k: len(v) for k, v in sorted(out.items())}


def clauses() -> dict[str, str]:
    """The contract in ordinary words, read off the rules themselves."""
    out = {}
    for name, c in Sales.to_schema().columns.items():
        k = {x.name: x.statistics for x in c.checks}
        low = k.get("greater_than", {}).get("min_value", k.get("greater_than_or_equal_to", {}).get("min_value"))
        high = k.get("less_than", {}).get("max_value", k.get("less_than_or_equal_to", {}).get("max_value"))
        out[name] = (
            "each only once"
            if c.unique
            else f"one of {', '.join(map(str, k['isin']['allowed_values']))}"
            if "isin" in k
            else f"between {low} and {high}"
        )
    return out


def mend(t: pd.DataFrame) -> pd.DataFrame:
    """Turns cents back into euros, and leaves out what cannot be saved."""
    t = t.copy()
    wrong = t["price"] > t["kind"].map(PRICE).fillna(1) * 10
    t.loc[wrong, "price"] = (t.loc[wrong, "price"] / 100).round(2)
    return t.dropna(subset=["kind"])


class Archive:
    """Keeps every state in a compact file. The name follows from the content, so nothing can be exchanged in secret."""

    def __init__(self, folder: Path) -> None:
        self.folder, self.notes = folder, []

    @staticmethod
    def name(t: pd.DataFrame) -> str:
        return hashlib.sha256(pd.util.hash_pandas_object(t, index=False).to_numpy().tobytes()).hexdigest()[:8]

    def keep(self, t: pd.DataFrame, note: str) -> str:
        n = self.name(t)
        t.to_csv(self.folder / f"{n}.csv.gz", index=False)
        self.notes.append((n, note))
        return n

    def fetch(self, n: str) -> pd.DataFrame:
        t = pd.read_csv(self.folder / f"{n}.csv.gz")
        if self.name(t) != n:
            raise ValueError("somebody has changed this file")
        return t


def takings(t: pd.DataFrame) -> float:
    return float((t["price"] * t["pieces"]).sum())
