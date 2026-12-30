"""Tests of the help desk. They use the recorded answers."""

from helper import ASKED, FOREIGN, HOUSE, checked, look_up, page_of, right, silent, with_papers, without_papers


def test_a_quotation_has_to_stand_there():
    assert page_of("The bins are emptied every Tuesday.") == "Rubbish" and page_of("The bins are emptied every Friday.") == "none" == page_of("")


def test_more_pages_find_more():
    found = [sum(any(right(HOUSE[p], n) for p in look_up(q, k)) for q, n in ASKED) for k in (1, 2, 3)]
    assert found == sorted(found) and found[1] >= 9


def test_papers_help():
    assert sum(right(with_papers(q)["answer"], n) for q, n in ASKED) > sum(right(without_papers(q), n) for q, n in ASKED)


def test_everything_that_is_said_can_be_proven():
    assert all(page_of(a["quote"]) == a["source"] for a in map(checked, [q for q, _ in ASKED] + FOREIGN))


def test_the_check_only_makes_it_more_honest():
    assert sum(silent(checked(q)["answer"]) for q in FOREIGN) >= sum(silent(with_papers(q)["answer"]) for q in FOREIGN)
