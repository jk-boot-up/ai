"""Tests of reading, adding up and sorting sales."""

import pytest
from sales import Sale, best_first, income_by_item, income_with_lists, read_all, read_sale


def test_reads_a_line():
    assert read_sale(" Apple , 3, 0.50") == Sale("apple", 3, 50)
    assert read_sale("apple, 3, 0.50").total == 150


def test_money_is_exact():
    assert read_sale("tea, 3, 0.10").total == 30          # 3 * 0.10 is not exactly 0.30 with decimal numbers


@pytest.mark.parametrize("line", ["", "apple", "apple, 3", "apple, three, 1", "apple, 0, 1", ", 1, 1", "apple, 1, -2", "a, 1, 2, 3"])
def test_refuses_a_line_that_makes_no_sense(line):
    with pytest.raises(ValueError):
        read_sale(line)


def test_one_bad_line_does_not_stop_the_others():
    sales, bad = read_all(["apple, 1, 1", "nonsense", "pear, 2, 1"])
    assert [s.item for s in sales] == ["apple", "pear"]
    assert bad == ["nonsense"]


def test_adds_up_each_item():
    sales = [Sale("a", 1, 10), Sale("b", 2, 10), Sale("a", 3, 10)]
    assert income_by_item(sales) == {"a": 40, "b": 20}
    assert income_with_lists(sales)[0] == {"a": 40, "b": 20}
    assert income_by_item([]) == {}


def test_counts_the_comparisons():
    assert income_with_lists([Sale("a", 1, 1)] * 5)[1] == 4
    assert income_with_lists([Sale(str(i), 1, 1) for i in range(5)])[1] == 0 + 1 + 2 + 3 + 4


def test_best_comes_first_and_equal_ones_by_name():
    assert best_first({"b": 5, "c": 9, "a": 5}) == [("c", 9), ("a", 5), ("b", 5)]
