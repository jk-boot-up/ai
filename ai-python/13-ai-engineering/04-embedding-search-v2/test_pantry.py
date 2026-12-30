"""Tests of the pantry. They use the recorded places."""

import numpy as np
from pantry import QUESTIONS, RECIPES, Shelf, alike, places, score

SHELF = Shelf(RECIPES)


def test_places_are_directions():
    assert SHELF.table.shape == (len(RECIPES), 384) and np.allclose(np.linalg.norm(SHELF.table, axis=1), 1)


def test_the_same_text_has_the_same_place():
    assert (places(["seafood", "seafood"])[0] == places(["seafood"])[0]).all()


def test_the_sentence_decides_and_not_the_word():
    a = "She sat on the bank of the river."
    assert alike(a, "They were fishing at the water's edge.") > alike(a, "The bank raised its interest rates.")


def test_most_questions_are_answered():
    assert score(SHELF, 1) >= 6 and score(SHELF, 3) >= score(SHELF, 1)


def test_every_expected_recipe_exists():
    assert all(fits <= set(RECIPES) for _, fits in QUESTIONS)
