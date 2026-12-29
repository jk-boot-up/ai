"""Tests of the solver on maps, sudokus and puzzles without a solution."""

import random
from itertools import product

import pytest
from demo import AUSTRALIA, SUDOKU
from puzzle import as_rows, map_colouring, sudoku


@pytest.mark.parametrize("clever", [True, False])
def test_the_map(clever):
    solution = map_colouring(AUSTRALIA, ["r", "g", "b"], clever).solve()
    assert all(solution[a] != solution[b] for a, near in AUSTRALIA.items() for b in near.split())
    assert map_colouring(AUSTRALIA, ["r", "g"], clever).solve() is None


def test_random_maps_against_trying_everything():
    rng = random.Random(2)
    for _ in range(60):
        names = "abcdef"
        near = {n: set() for n in names}
        for a, b in product(names, names):
            if a < b and rng.random() < 0.6:
                near[a].add(b)
                near[b].add(a)
        borders = {n: " ".join(v) for n, v in near.items()}
        possible = any(all(c[names.index(a)] != c[names.index(b)] for a in names for b in near[a]) for c in product("rgb", repeat=6))
        for clever in (True, False):
            assert (map_colouring(borders, ["r", "g", "b"], clever).solve() is not None) == possible


def test_the_sudoku():
    rows = as_rows(sudoku(SUDOKU).solve())
    digits = set("123456789")
    assert all(set(row) == digits for row in rows)
    assert all({row[c] for row in rows} == digits for c in range(9))
    assert all({rows[3 * b + r][3 * d + c] for r in range(3) for c in range(3)} == digits for b in range(3) for d in range(3))
    assert all(g in (".", s) for given, row in zip(SUDOKU, rows, strict=True) for g, s in zip(given, row, strict=True))


def test_looking_ahead_saves_tries():
    clever, simple = sudoku(SUDOKU), sudoku(SUDOKU, clever=False)
    assert clever.solve() == simple.solve()
    assert clever.tries * 10 < simple.tries


def test_a_wrong_sudoku_has_no_solution():
    assert sudoku(["55......."] + ["........."] * 8).solve() is None
