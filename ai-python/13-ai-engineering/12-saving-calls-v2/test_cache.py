"""Tests of the memory. They use the recorded answers."""

from cache import ALL, Cache, Shop, crowd, day, really_the_same


def test_it_survives_a_restart(tmp_path):
    a, b = Shop(), Shop()
    assert Cache(tmp_path / "m.db", a).ask(ALL[3][0]) == Cache(tmp_path / "m.db", b).ask(ALL[3][0]) == "hours" and (a.calls, b.calls) == (1, 0)


def test_a_crowd_pays_once(tmp_path):
    assert crowd(tmp_path / "c.db", 30) == 1


def test_a_strict_memory_is_never_wrong():
    assert day(1.0) == (len(ALL), 0)


def test_generous_saves_more_and_is_wrong_more_often():
    (a, x), (b, y) = day(0.7), day(0.5)
    assert a > b and x <= y


def test_a_second_look_prevents_mistakes():
    assert day(0.5, really_the_same)[1] <= day(0.5)[1]
