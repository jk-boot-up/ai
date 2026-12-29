"""A year of weather records with pandas: made, cleaned, and grouped by month."""

import io

import numpy as np
import pandas as pd

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def year_as_text(seed: int = 7) -> str:
    """A year of made-up records as a file would have them, with twelve gaps, five double rows and three broken values."""
    rng = np.random.default_rng(seed)
    days = pd.date_range("2025-01-01", "2025-12-31")
    degrees = (10 - 12 * np.cos(2 * np.pi * (days.day_of_year.to_numpy() - 20) / 365) + rng.normal(0, 2.5, 365)).round(1)
    table = pd.DataFrame({"date": days.strftime("%Y-%m-%d"), "degrees": degrees})
    chosen = rng.choice(365, 15, replace=False)
    table.loc[chosen[:12], "degrees"] = np.nan
    table.loc[chosen[12:], "degrees"] = 999.0
    table = pd.concat([table, table.iloc[rng.choice(365, 5, replace=False)]]).sort_values("date", kind="stable")
    return table.to_csv(index=False)


def read(text: str) -> pd.DataFrame:
    return pd.read_csv(io.StringIO(text), parse_dates=["date"])


def troubles(table: pd.DataFrame) -> dict[str, int]:
    """What to look at before anything else."""
    return {"rows": len(table), "double rows": int(table.duplicated().sum()), "gaps": int(table["degrees"].isna().sum()),
            "impossible": int((table["degrees"].abs() > 60).sum())}


def clean(table: pd.DataFrame) -> pd.DataFrame:
    """Drops double rows, turns impossible values into gaps, and adds the name of the month."""
    table = table.drop_duplicates().reset_index(drop=True)
    table["degrees"] = table["degrees"].where(table["degrees"].abs() <= 60)
    table["month"] = pd.Categorical(table["date"].dt.month_name().str[:3], categories=MONTHS, ordered=True)
    return table


def by_month(table: pd.DataFrame) -> pd.DataFrame:
    """Split by month, calculate four things, put them together. Gaps are left out by pandas itself."""
    return table.groupby("month", observed=True)["degrees"].agg(["count", "mean", "min", "max"])
