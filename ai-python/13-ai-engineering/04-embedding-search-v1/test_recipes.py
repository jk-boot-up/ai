"""Tests of the kitchen."""

import numpy as np
import pytest
from recipes import KIND, QUESTIONS, RECIPES, Places, Shelf, right_kind, same_words, talk


@pytest.fixture(scope="module")
def shelf():
    return Shelf(Places(talk(3000)), RECIPES)


def test_no_question_shares_a_word_with_a_recipe():
    assert not any(same_words(q, t) for q, _ in QUESTIONS for _, t in RECIPES) and same_words("Leek soup", "leek pot") == 1


def test_places_are_directions(shelf):
    assert np.allclose(np.linalg.norm(shelf.table, axis=1), 1) and not shelf.places.of("xyz").any() and not shelf.places.of("").any()


def test_company_makes_the_meaning(shelf):
    assert shelf.places.alike("warm", "broth") > 0.6 > 0.3 > shelf.places.alike("warm", "ice")


def test_the_right_kind_comes_first(shelf):
    assert sum(right_kind(shelf.search(q)[0][0], k) for q, k in QUESTIONS) >= 16 and len(KIND) == len(RECIPES)


def test_order_of_the_words_does_not_matter(shelf):
    assert shelf.places.alike("cold winter evening", "evening winter cold") == pytest.approx(1)
