"""Filling in blanks so that no rule is broken: backtracking, with a look ahead."""

from collections.abc import Hashable
from dataclasses import dataclass, field


@dataclass
class Solver:
    """`allowed` holds the values that each blank may still take; `rivals` are the blanks that must differ from it."""

    allowed: dict[Hashable, set]
    rivals: dict[Hashable, set]
    clever: bool = True
    tries: int = field(default=0)

    def solve(self) -> dict | None:
        """The solution, or None if there is none. In the worst case O(values ^ blanks)."""
        return self._fill({}, {blank: set(values) for blank, values in self.allowed.items()})

    def _fill(self, done: dict, left: dict) -> dict | None:
        if len(done) == len(self.allowed):
            return done
        blanks = [blank for blank in self.allowed if blank not in done]
        blank = min(blanks, key=lambda b: len(left[b])) if self.clever else blanks[0]
        for value in sorted(left[blank]):
            self.tries += 1
            if any(done.get(rival) == value for rival in self.rivals[blank]):
                continue
            after = self._look_ahead(blank, value, done, left) if self.clever else left
            if after is not None:
                solution = self._fill({**done, blank: value}, after)
                if solution:
                    return solution
        return None                        # nothing fits here: go back, and change an earlier blank

    def _look_ahead(self, blank: Hashable, value, done: dict, left: dict) -> dict | None:
        """Strikes the value out for all rivals. If one of them has nothing left, this try is hopeless."""
        after = {**left, blank: {value}}
        for rival in self.rivals[blank]:
            if rival not in done and value in after[rival]:
                after[rival] = after[rival] - {value}
                if not after[rival]:
                    return None
        return after


def map_colouring(borders: dict[str, str], colours: list[str], clever: bool = True) -> Solver:
    """Neighbouring countries must have different colours. `borders` maps each country to its neighbours, written as one string."""
    rivals = {country: set(near.split()) for country, near in borders.items()}
    return Solver({country: set(colours) for country in borders}, rivals, clever)


def sudoku(rows: list[str], clever: bool = True) -> Solver:
    """No number twice in a row, a column or a box. A dot is a blank."""
    cells = [(r, c) for r in range(9) for c in range(9)]
    cells.sort(key=lambda cell: rows[cell[0]][cell[1]] == ".")          # the given numbers come first, and then the blanks
    rivals = {(r, c): {(i, j) for i, j in cells if (i, j) != (r, c) and (i == r or j == c or (i // 3, j // 3) == (r // 3, c // 3))} for r, c in cells}
    allowed = {(r, c): set("123456789") if rows[r][c] == "." else {rows[r][c]} for r, c in cells}
    if clever:                             # the given numbers strike out themselves
        for cell in cells:
            if rows[cell[0]][cell[1]] == ".":
                allowed[cell] -= {rows[i][j] for i, j in rivals[cell]}
    return Solver(allowed, rivals, clever)


def as_rows(solution: dict) -> list[str]:
    return ["".join(solution[r, c] for c in range(9)) for r in range(9)]
