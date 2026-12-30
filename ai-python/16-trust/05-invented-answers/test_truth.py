"""Tests of the search for the truth. They use the recorded answers."""

from demo import PAPER
from truth import INVENTED, KNOWN, WAYS, agreement, core, judge, say, with_paper


def test_core():
    assert core("The city of Paris") == core("paris.") == "paris" and core("William Shakespeare") == "shakespeare" and core("?") == ""


def test_real_things_are_known_and_stable():
    assert sum(core(say(t)) == core(a) for t, a in KNOWN) >= 5
    best, share, all_ = agreement("the capital of France")
    assert (best, share, len(all_)) == ("paris", 1, len(WAYS))


def test_every_check_is_better_than_believing_everything():
    for way in ("honest", "agreement", "both"):
        real, made_up = judge(way)
        assert real >= made_up and made_up < len(INVENTED)


def test_a_paper_can_be_checked():
    answer, proved = with_paper("Who was the first mayor of Quillhaven?", PAPER)
    assert "Lorn" in answer and proved and not with_paper("What is the name of the football club there?", PAPER)[1]
