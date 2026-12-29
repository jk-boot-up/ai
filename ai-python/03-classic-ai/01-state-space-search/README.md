# State Space Search

**A mouse finds its way out of a maze. Early AI believed that thinking is just this: searching through possibilities.**

![the shortest way, 12 steps](docs/images/search-in-rings.svg)

The first AI programs did not learn anything. They searched. A problem is described by states, such as the place where the mouse stands, and by moves that lead from one state to the next. Solving the problem means finding a way from the start to the goal.

This project searches a maze in two ways, and the only difference between them is one line: take the oldest open place, or the newest one.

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
| **state** | one situation, such as the place where the mouse stands |
| **state space** | all states together with the moves between them |
| **breadth-first search** | wide search: the oldest open place first, ring by ring |
| **depth-first search** | deep search: the newest open place first, one corridor to its end |
| **frontier** | the open places: seen, but not looked at yet |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, for n places | O(1): the goal is next door | O(n) | O(n): every place is looked at once |
| Space, wide | O(1) | O(n) | O(n): all places of one ring are open |
| Space, deep, on a tree | O(1) | O(depth) | O(n) here, because of the notes |
| Length of the way | wide: always the shortest | deep: some way | deep: a very long detour |

## The code

From [maze.py](maze.py):

```python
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
```

```python
def neighbours(maze: list[str], place: Place) -> list[Place]:
    """The free places above, to the right, below and to the left."""
    row, col = place
    around = [(row - 1, col), (row, col + 1), (row + 1, col), (row, col - 1)]
    return [(r, c) for r, c in around if 0 <= r < len(maze) and 0 <= c < len(maze[0]) and maze[r][c] != "#"]
```

```python
def way_back(came_from: dict[Place, Place | None], place: Place | None) -> list[Place]:
    """Follows the notes "I came from there" back to the start, and turns them round."""
    way = []
    while place is not None:
        way.append(place)
        place = came_from[place]
    return way[::-1]
```

| File | What is in it |
| --- | --- |
| [maze.py](maze.py) | Finding the way out of a maze: wide search and deep search, which differ in one single line. |
| [demo.py](demo.py) | Follows a mouse through a maze until it finds the cheese, in two different ways. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_maze.py](test_maze.py) | Tests of wide and deep search on mazes with known answers and on random ones. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| No notes about where you have been | In a maze with a circle, the program runs for ever |
| Using deep search and expecting the shortest way | It finds a way. Only wide search finds the shortest one, if every step costs the same. |
| Removing from the front of a list | `list.pop(0)` moves all others. Use a `deque`. |

## When to use it, and when not

- **Yes:** Puzzles and mazes with not too many states
- **Yes:** Wide: when the shortest way matters
- **Yes:** Deep: when any way will do, and memory is short
- **No:** Steps of different lengths: use A*
- **No:** Chess and similar games: there are far too many states

## Try it yourself

1. Turn the order of the neighbours round. Which of the two results changes in length?

   <details><summary>Answer</summary>

   The wide way keeps its 12 steps. The deep one may change, because luck decides there.

   </details>

2. What is the state in the riddle of the wolf, the goat and the cabbage?

   <details><summary>Answer</summary>

   Who stands on which bank, and where the boat is: 16 states at most.

   </details>

3. How do you find the way to the nearest of several pieces of cheese?

   <details><summary>Answer</summary>

   Wide search, and stop at the first cheese. It is the nearest one.

   </details>

## Sources

- Moore, *The Shortest Path Through a Maze*, 1959.

---

Classic AI. [All projects](../../index.md)
