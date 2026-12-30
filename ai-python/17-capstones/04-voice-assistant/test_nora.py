"""Tests of Nora. Her ear is trained only once for all of them."""

import numpy as np
import pytest
from nora import Kitchen, Nora, aloud, by_rule, spoken, train


@pytest.fixture(scope="module")
def ear():
    return train()


def test_rules():
    assert by_rule("timer for ten minutes please".split()) == ("timer", "ten") and by_rule("lamp off".split()) == ("lamp", "off")
    assert by_rule("name a tree".split()) is None and by_rule([]) is None


def test_the_kitchen_says_what_has_really_happened():
    k = Kitchen()
    assert k.use("list", "") == "the list is empty" and k.use("timer", "500") == "for how many minutes?" and k.timer is None
    k.use("note", "milk"), k.use("lamp", "on"), k.use("timer", "ten")
    assert k.notes == ["milk"] and k.lamp and k.timer == k.now + 10 and k.use("bomb", "x") == "please say that again"


def test_she_only_listens_to_her_name(ear):
    n = Nora(ear)
    assert n.obey("lamp on") == "" and not n.kitchen.lamp and n.obey("nora lamp on") == "the lamp is on" and n.obey("") == ""


def test_from_the_sound_to_the_deed(ear):
    n = Nora(ear)
    right = sum(n.hear(spoken("nora note tea", 500 + i)) == "nora note tea" for i in range(10))
    assert right >= 7


def test_her_voice_can_say_everything():
    s = aloud("Yes, quickly: 10 boxes for Joy?")
    assert len(s) > 1000 and np.isfinite(s).all()
