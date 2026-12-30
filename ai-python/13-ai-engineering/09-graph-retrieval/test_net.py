"""Tests of the net. They use the recorded answers."""

from net import NOTES, QUESTIONS, Net, along_the_threads, complete, names, nearest, score


def test_names():
    assert names("The boss of Swift Lifts is Ivan Reed.") == {"Swift Lifts", "Ivan Reed"}


def test_walking():
    n = Net(["Ann Lee knows Bob Ray.", "Bob Ray knows Cem Oz.", "Dora Moss is alone."])
    assert len(n.walk({"Ann Lee"}, 1)) == 1 and len(n.walk({"Ann Lee"}, 2)) == 2 == len(n.walk({"Ann Lee"}, 9)) and n.walk({"Nobody Here"}) == []


def test_the_net_finds_everything_that_is_needed():
    assert all(complete(along_the_threads, k) == 4 for k in range(4)) and len(along_the_threads(QUESTIONS[3][0][0])) == 4 < len(NOTES)


def test_similar_notes_are_not_enough_for_long_ways():
    assert complete(nearest, 0) == 4 > complete(nearest, 3)


def test_the_net_answers_more():
    assert sum(score(along_the_threads, k) for k in range(4)) > sum(score(nearest, k) for k in range(4))
