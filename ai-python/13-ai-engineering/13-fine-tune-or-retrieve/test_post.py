"""Tests of the post room. They use the recorded answers."""

from post import KNOWN, NEW, TRAYS, Trained, exam, look_up, with_examples, with_rules, without_help


def test_nothing_is_known_twice():
    assert not {t for t, _ in KNOWN} & {t for t, _ in NEW} and len(KNOWN) == 30 and len(NEW) == 20


def test_every_way_helps():
    nothing = exam(without_help)[0]
    assert all(exam(w)[0] > nothing + 4 for w in (with_rules, with_examples, Trained()))


def test_similar_letters_really_are_similar():
    assert look_up("How do I return the lamp?", 1) == [("How do I return the lamp?", "green")]


def test_the_layer_knows_only_what_it_has_learned():
    other = [(t, TRAYS[(TRAYS.index(c) + 1) % 5]) for t, c in KNOWN]
    assert exam(Trained(other))[0] < 6 and Trained(other)(KNOWN[0][0])[0] == other[0][1]


def test_the_trained_layer_reads_the_least():
    assert exam(Trained())[1] < exam(with_rules)[1] and exam(Trained())[1] < exam(with_examples)[1]
