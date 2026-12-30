"""Tests of the contract."""

import pytest
from contract import Archive, check, clauses, day, in_words, mend, takings


def test_good_days_keep_the_contract():
    assert all(len(check(day(n))) == 0 for n in range(1, 5))


def test_every_kind_of_breach_is_found():
    t = day(1)
    t.loc[0, "pieces"], t.loc[1, "kind"], t.loc[3, "till"], t.loc[4, "id"] = 0, "pizza", 9, t.loc[5, "id"]
    assert set(in_words(check(t))) == {"id occurs twice", "kind is not allowed", "pieces is too small", "till is not allowed"}


def test_the_contract_can_be_read():
    assert clauses()["price"] == "between 0 and 10" and clauses()["kind"] == "one of bread, cake, roll"


def test_strange_columns_are_refused():
    assert len(check(day(1).assign(secret=1))) and len(check(day(1).drop(columns="till")))


def test_mending():
    t = day(5)
    assert len(check(t)) and not len(check(mend(t))) and takings(mend(t)) < takings(t) / 5 and takings(day(5)) == takings(t)


def test_archive(tmp_path):
    a = Archive(tmp_path)
    n = a.keep(day(2), "x")
    assert takings(a.fetch(n)) == pytest.approx(takings(day(2))) and a.name(day(2)) == n != a.name(day(3))
    (tmp_path / f"{n}.csv.gz").write_bytes((tmp_path / f"{a.keep(day(3), 'y')}.csv.gz").read_bytes())
    with pytest.raises(ValueError):
        a.fetch(n)
