# Constraint Satisfaction

**Colouring a map and solving a sudoku are the same puzzle: fill in the blanks, and break no rule.**

![blue, green, red, and no neighbours alike](docs/images/try-and-go-back-when-you-are-stuck.svg)

Many problems look different and are the same inside. There are blanks to fill in, a few values for each blank, and rules that say what must not happen. Colouring a map, a sudoku, a seating plan and a shift plan are all of this kind.

One small program solves them all: try a value, go on, and go back when you are stuck. Two pieces of common sense make it thousands of times faster: take the hardest blank first, and look ahead.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **variable** | a blank that has to be filled in |
| **domain** | the values that a blank may still take |
| **constraint** | a rule that must not be broken, such as: neighbours differ |
| **backtracking** | going back to an earlier choice, and trying another value |
| **forward checking** | looking ahead: after each choice, strike out what has become impossible |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n blanks with v values each | O(n · v): never a step back | far less than the worst, with looking ahead | O(vⁿ) |
| Space | O(n · v) | O(n² · v) | O(n² · v): one copy of the open values for each level |
| This sudoku | 51 tries would be perfect | with looking ahead: 81 | without: 37,682 |

The 81 tries include the 30 numbers that were given, so not one blank had to be filled in more than once.

## The code

From [puzzle.py](puzzle.py):

```python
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
```

```python
def map_colouring(borders: dict[str, str], colours: list[str], clever: bool = True) -> Solver:
    """Neighbouring countries must have different colours. `borders` maps each country to its neighbours, written as one string."""
    rivals = {country: set(near.split()) for country, near in borders.items()}
    return Solver({country: set(colours) for country in borders}, rivals, clever)
```

```python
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
```

| File | What is in it |
| --- | --- |
| [puzzle.py](puzzle.py) | Filling in blanks so that no rule is broken: backtracking, with a look ahead. |
| [demo.py](demo.py) | Follows somebody who colours a map, and then solves a sudoku with the same program. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_puzzle.py](test_puzzle.py) | Tests of the solver on maps, sudokus and puzzles without a solution. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Changing the list of open values and forgetting to undo it | Work with copies, as this program does, or undo each change with care |
| Filling in the blanks from left to right | Take the one with the fewest values left |
| Writing a special program for each puzzle | Describe the puzzle by blanks, values and rules, and use one solver |

## When to use it, and when not

- **Yes:** Puzzles, timetables, shift plans and seating plans with hard rules
- **No:** Wishes that may be broken: use local search, and count the broken ones

## Try it yourself

1. Tasmania is an island. How many ways are there to colour it, once the others are done?

   <details><summary>Answer</summary>

   All three colours work, because it has no neighbours.

   </details>

2. Why is South Australia the best state to begin with?

   <details><summary>Answer</summary>

   It has the most neighbours, five of six. Whatever it takes, all others must avoid.

   </details>

3. How do you describe a seating plan in which Ann must not sit next to Ben?

   <details><summary>Answer</summary>

   The chairs are blanks, the guests are values, and one rule is about neighbouring chairs.

   </details>

## Sources

- The sudoku is the well-known example of the Wikipedia article about sudokus.
- Haralick and Elliott, *Increasing Tree Search Efficiency for Constraint Satisfaction Problems*, 1980.

---

Classic AI. [All projects](../../index.md)
