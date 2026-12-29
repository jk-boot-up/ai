"""Tests of reading, cleaning and grouping the table."""

import pytest
from weather import Day, averages, drop_doubles, drop_impossible, group_by_month, read_table


def test_reads_numbers_and_gaps():
    assert read_table("month,day,degrees\nJan,1,-2.5\nJan,2,\n") == [Day("Jan", 1, -2.5), Day("Jan", 2, None)]


def test_a_broken_row_is_not_hidden():
    with pytest.raises(ValueError):
        read_table("month,day,degrees\nJan,one,2")


def test_only_rows_that_are_exactly_the_same_are_doubles():
    a, b = Day("Jan", 1, 2.0), Day("Jan", 1, 3.0)
    assert drop_doubles([a, b, a, a]) == [a, b]


def test_impossible_values_become_gaps():
    assert drop_impossible([Day("Jul", 3, 999)]) == [Day("Jul", 3, None)]
    assert drop_impossible([Day("Jul", 3, 60)]) == [Day("Jul", 3, 60)]


def test_groups_leave_gaps_out():
    rows = [Day("Jan", 1, 1.0), Day("Feb", 1, 5.0), Day("Jan", 2, None), Day("Jan", 3, 3.0)]
    assert group_by_month(rows) == {"Jan": [1.0, 3.0], "Feb": [5.0]}
    assert averages(group_by_month(rows)) == {"Jan": 2.0, "Feb": 5.0}


def test_a_month_with_only_gaps_has_no_average():
    assert averages(group_by_month([Day("Mar", 1, None)])) == {"Mar": None}
