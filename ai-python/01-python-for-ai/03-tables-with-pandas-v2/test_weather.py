"""Tests of the year of weather, also against the same sums done by hand."""

import pandas as pd
import pytest
from weather import MONTHS, by_month, clean, read, troubles, year_as_text


@pytest.fixture(scope="module")
def table():
    return clean(read(year_as_text()))


def test_the_file_has_the_promised_troubles():
    found = troubles(read(year_as_text()))
    assert found["rows"] == 370 and found["double rows"] == 5
    assert found["gaps"] >= 12 and found["impossible"] >= 3


def test_after_cleaning_there_is_one_row_for_each_day(table):
    assert troubles(table) == {"rows": 365, "double rows": 0, "gaps": 15, "impossible": 0}
    assert table["date"].is_unique


def test_months_are_in_the_order_of_the_year(table):
    assert list(by_month(table).index) == MONTHS


def test_the_averages_are_the_same_by_hand(table):
    answer = by_month(table)
    for month in MONTHS:
        values = [v for m, v in zip(table["month"], table["degrees"], strict=True) if m == month and v == v]
        assert answer.loc[month, "count"] == len(values)
        assert answer.loc[month, "mean"] == pytest.approx(sum(values) / len(values))


def test_gaps_do_not_count_as_zero():
    small = clean(pd.DataFrame({"date": pd.to_datetime(["2025-01-01", "2025-01-02"]), "degrees": [4.0, None]}))
    assert by_month(small).loc["Jan", "mean"] == 4
    assert by_month(small).loc["Jan", "count"] == 1


def test_a_month_with_only_gaps_has_no_average():
    small = clean(pd.DataFrame({"date": pd.to_datetime(["2025-03-01"]), "degrees": [999.0]}))
    assert pd.isna(by_month(small).loc["Mar", "mean"])
