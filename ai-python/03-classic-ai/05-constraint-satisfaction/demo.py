"""Follows somebody who colours a map, and then solves a sudoku with the same program."""

from puzzle import as_rows, map_colouring, sudoku

# the states of Australia, and their neighbours
AUSTRALIA = {"WA": "NT SA", "NT": "WA SA Q", "SA": "WA NT Q NSW V", "Q": "NT SA NSW", "NSW": "Q SA V", "V": "SA NSW", "T": ""}
SUDOKU = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6", ".6....28.", "...419..5", "....8..79"]


def main() -> None:
    print("A map and three colours")
    print("  seven states: Western Australia, Northern Territory, South Australia, Queensland, New South Wales, Victoria, Tasmania")
    print(f"  ways to colour them, right or wrong: {3 ** 7:,}")

    print("\nTry, and go back")
    simple = map_colouring(AUSTRALIA, ["blue", "green", "red"], clever=False)
    print("  " + ", ".join(f"{state} {colour}" for state, colour in simple.solve().items()))
    print(f"  {simple.tries} tries")

    print("\nThe hardest blank first")
    clever = map_colouring(AUSTRALIA, ["blue", "green", "red"])
    solution = clever.solve()
    print("  " + ", ".join(f"{state} {colour}" for state, colour in solution.items()))
    print(f"  {clever.tries} tries, not one of them in vain")

    print("\nTwo colours are not enough")
    print(f"  the answer is {map_colouring(AUSTRALIA, ['blue', 'red']).solve()}")

    print("\nThe same program solves a sudoku")
    puzzle = sudoku(SUDOKU)
    for given, row in zip(SUDOKU, as_rows(puzzle.solve()), strict=True):
        print(f"  {' '.join(given)}   {' '.join(row)}")
    slow = sudoku(SUDOKU, clever=False)
    slow.solve()
    print(f"  {sum(row.count('.') for row in SUDOKU)} blanks: {slow.tries:,} tries without looking ahead, {puzzle.tries} with it")


if __name__ == "__main__":
    main()
