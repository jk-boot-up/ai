"""Tests of the reading of labels."""

from label import KINDS, Part, Plan, card, check, duties, without


def test_no_label_means_no():
    v = check(Plan("x", [Part("a", "public"), Part("b", "no label")]))
    assert not v.go and len(v.stop) == 1 and "b" in v.stop[0]


def test_one_ingredient_can_stop_everything():
    good = [Part(str(i), "public") for i in range(9)]
    assert check(Plan("x", good)).go and not check(Plan("x", [*good, Part("z", "not for business")])).go
    assert check(Plan("x", [*good, Part("z", "not for business")], sold=False)).go


def test_free_stays_free():
    p = [Part("a", "free, and it stays free")]
    assert not check(Plan("x", p, closed=True)).go and check(Plan("x", p, closed=False)).go


def test_people_and_forbidden_things():
    assert not check(Plan("x", [Part("a", "public", people="without asking")])).go
    assert not check(Plan("x", [Part("a", "public")], about="secretly steering people")).go and duties("loans")[0] == "high" and len(duties("loans")[1]) == 4


def test_large_companies_and_replacing():
    p = Plan("x", [Part("m", "open model with conditions", "model")], large=True)
    assert not check(p).go and check(without(p, "m", Part("n", "public"))).go and len(card(p)) == 6 and len(KINDS) == 7
