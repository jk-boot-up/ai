"""Follows a mouse through a maze until it finds the cheese, in two different ways."""

from maze import neighbours, search

MAZE = ["S......",
        ".##.##.",
        ".#...#.",
        ".#.#.#.",
        "...#...",
        ".###.#.",
        ".....#G"]


def show(maze: list[str], way: list) -> None:
    for r, row in enumerate(maze):
        print("  " + " ".join("o" if (r, c) in way and cell == "." else cell for c, cell in enumerate(row)))


def main() -> None:
    print("A maze with a mouse and some cheese")
    show(MAZE, [])
    print(f"  from the start, the mouse can go to {len(neighbours(MAZE, (0, 0)))} places")

    wide, deep = search(MAZE), search(MAZE, wide=False)
    print("\nWide search: the oldest open place first")
    show(MAZE, wide.way)
    print(f"  looked at {len(wide.looked_at)} places, the way has {len(wide.way) - 1} steps")

    print("\nDeep search: the newest open place first")
    show(MAZE, deep.way)
    print(f"  looked at {len(deep.looked_at)} places, the way has {len(deep.way) - 1} steps")

    print("\nWhy the mouse writes notes")
    print(f"  the maze has {sum(row.count('.') for row in MAZE) + 2} free places, and none is looked at more than once: {len(set(wide.looked_at)) == len(wide.looked_at)}")

    print("\nA maze without a way out")
    closed = search(["S.#.", "..#G"])
    print(f"  looked at {len(closed.looked_at)} places, then none was left: the way is {closed.way}")

    print("\nHow fast the choices grow")
    for steps in (5, 10, 20):
        print(f"  3 choices at each step, {steps:>2} steps: {3**steps:,} different ways")


if __name__ == "__main__":
    main()
