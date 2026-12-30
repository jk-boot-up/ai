"""Tests of the searches."""

from choose import around, candidates, guests, marks, searches, work


def test_the_guests_are_only_shuffled():
    a, b = guests(200, 0), guests(200, 1)
    assert sorted(a[0][:, 0]) == sorted(b[0][:, 0]) and a[1].sum() == b[1].sum()


def test_marks_are_between_chance_and_perfect():
    X, y = guests(300)
    for model in candidates().values():
        average, varies = marks(model, X, y)
        assert 0.5 < average < 1 and 0 < varies < 0.2


def test_the_cup_needs_less_work_than_the_grid():
    X, y = guests(300)
    s = searches()
    for name in ("every corner", "a knockout cup"):
        s[name].fit(X, y)
    assert work(s["every corner"], 300) == 64 and work(s["a knockout cup"], 300) < 20


def test_an_exam_around_the_search():
    X, y = guests(300)
    assert 0.6 < around(searches()["random darts"], X, y) < 1
