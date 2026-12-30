"""Tests that nothing comes from the future."""

import numpy as np
from sales import columns, exam, ice_cream, last_week, line, trees


def test_the_columns_only_know_the_past():
    data = ice_cream(200)
    changed = data.copy()
    changed.iloc[150:, 0] = 9999
    a, b = columns(data, 7), columns(changed, 7)
    until = data.index[156]
    assert a.drop(columns="sold").loc[:until].equals(b.drop(columns="sold").loc[:until])


def test_a_week_before_is_right():
    data = ice_cream(100)
    table = columns(data, 7)
    day = table.index[30]
    assert table.loc[day, "week_before"] == data["sold"].shift(7)[day] == table.loc[day, "last_known"]
    assert np.isclose(table.loc[day, "average_week"], data["sold"].loc[: day - np.timedelta64(7, "D")].tail(7).mean())


def test_a_model_beats_last_week():
    table = columns(ice_cream(seed=1))
    assert exam(line(), table) < last_week(table) * 0.95


def test_shuffling_flatters():
    table = columns(ice_cream(seed=1))
    assert exam(trees(), table, honest=False) < exam(trees(), table)
