"""Tests of every step of the recipe."""

import numpy as np
import pandas as pd
import pytest
from recipe import careless, mark, members, recipe, tidy_words, years_since


def test_spellings_become_one():
    assert tidy_words(pd.DataFrame({"city": [" Bern", "BERN ", "bern"]}))["city"].nunique() == 1


def test_a_date_becomes_years():
    assert years_since(pd.DataFrame({"since": ["2023-01-01", "2024-01-01"]}))["since"].tolist() == pytest.approx([365 / 365.25, 0])


def test_nothing_is_missing_after_the_recipe():
    table, stays = members(300)
    clean = recipe().fit(table, stays)[0].transform(table)
    clean = clean.toarray() if hasattr(clean, "toarray") else clean
    assert not np.isnan(clean).any() and len(clean) == 300


def test_the_fill_value_comes_from_the_training_data_only():
    table, stays = members(300)
    model = recipe().fit(table[:200], stays[:200])
    filler = model[0].named_transformers_["numbers"][0]
    assert filler.statistics_[0] == table["age"][:200].median()


def test_an_unknown_city_does_not_stop_it():
    table, stays = members(300)
    new = pd.DataFrame([{"age": np.nan, "income": np.nan, "city": "Atlantis", "pet": np.nan, "since": "2020-01-01"}])
    assert 0 < recipe().fit(table, stays).predict_proba(new)[0, 1] < 1


def test_the_recipe_beats_the_careless_way():
    table, stays = members(seed=1)
    assert mark(recipe(), table, stays) > careless(table, stays)[0] + 0.03
