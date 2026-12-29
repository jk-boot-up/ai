"""Tests of the library form."""

import numpy as np
import pytest
from spam import letters, rival, sorter, strongest


def test_letters_are_repeatable():
    assert letters(20, 1) == letters(20, 1) != letters(20, 2)


@pytest.mark.parametrize("options", [{}, {"weighed": True}, {"pairs": True}])
def test_most_letters_find_their_drawer(options):
    assert sorter(**options).fit(*letters(300, 1)).score(*letters(1000, 2)) > 0.85


def test_the_chances_add_up():
    p = sorter().fit(*letters(100, 1)).predict_proba(["my parcel", "unknownword"])
    assert p.sum(axis=1) == pytest.approx([1, 1])
    assert p[1] == pytest.approx(np.exp(sorter().fit(*letters(100, 1))[1].class_log_prior_))


def test_the_strongest_words_belong_to_the_topic():
    model = sorter().fit(*letters(600, 1, mixed=0))
    assert {"parcel"} <= set(strongest(model, "delivery", 6))
    assert {"log"} <= set(strongest(model, "password", 6))


def test_the_rival_is_no_miracle():
    old, new = letters(300, 1), letters(1000, 2)
    assert abs(rival().fit(*old).score(*new) - sorter().fit(*old).score(*new)) < 0.1
