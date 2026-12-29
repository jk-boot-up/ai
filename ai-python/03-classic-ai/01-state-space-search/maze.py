"""Finding the way out of a maze: wide search and deep search, which differ in one single line."""

from collections import deque
from dataclasses import dataclass

Place = tuple[int, int]


@dataclass(frozen=True)
class Result:
    """The way from start to goal (empty if there is none), and every place in the order in which it was looked at."""

    way: list[Place]
    looked_at: list[Place]


def neighbours(maze: list[str], place: Place) -> list[Place]:
    """The free places above, to the right, below and to the left."""
    row, col = place
    around = [(row - 1, col), (row, col + 1), (row + 1, col), (row, col - 1)]
    return [(r, c) for r, c in around if 0 <= r < len(maze) and 0 <= c < len(maze[0]) and maze[r][c] != "#"]


def find(maze: list[str], letter: str) -> Place:
    for r, row in enumerate(maze):
        if letter in row:
            return r, row.index(letter)
    raise ValueError(f"no {letter} in the maze")


def search(maze: list[str], wide: bool = True) -> Result:
    """Explores the maze from S until it stands on G. O(places) time and space.

    Wide search takes the oldest open place, so it finds a shortest way. Deep search takes the newest one.
    """
    start, goal = find(maze, "S"), find(maze, "G")
    waiting, came_from, looked_at = deque([start]), {start: None}, []
    while waiting:
        place = waiting.popleft() if wide else waiting.pop()
        looked_at.append(place)
        if place == goal:
            return Result(way_back(came_from, goal), looked_at)
        for following in neighbours(maze, place):
            if following not in came_from:
                came_from[following] = place
                waiting.append(following)
    return Result([], looked_at)


def way_back(came_from: dict[Place, Place | None], place: Place | None) -> list[Place]:
    """Follows the notes "I came from there" back to the start, and turns them round."""
    way = []
    while place is not None:
        way.append(place)
        place = came_from[place]
    return way[::-1]
