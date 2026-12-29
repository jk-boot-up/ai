"""Tests of the patterns, the turned words and the choice of an answer."""

import pytest
from listener import GO_ON, Listener, Pattern, turn


def test_turn():
    assert turn("my dog bites me") == "your dog bites you"
    assert turn("You are like my mother") == "I am like your mother"
    assert turn("") == ""


@pytest.mark.parametrize(("text", "words", "rest"), [
    ("I am *", "I am sad", "sad"), ("I am *", "well i am very sad", "very sad"), ("I am *", "I amuse you", None), ("mother", "my mother sings", ""), ("mother", "a motherboard", None)])
def test_match(text, words, rest):
    assert Pattern(text, ["x"]).match(words) == rest


def test_the_heaviest_pattern_wins():
    assert Listener().reply("I am tired of my computer.") == "Do machines worry you?"


def test_answers_take_turns():
    listener = Listener()
    assert listener.reply("I am sad") == "How long have you been sad?"
    assert listener.reply("I am sad") == "Do you like being sad?"
    assert listener.reply("I am sad") == "How long have you been sad?"


def test_there_is_always_an_answer():
    listener = Listener()
    assert [listener.reply(s) for s in ("", "Hm.", "Rain, rain, rain")] == GO_ON


def test_two_listeners_do_not_share_their_turns():
    Listener().reply("I am sad")
    assert Listener().reply("I am sad") == "How long have you been sad?"
