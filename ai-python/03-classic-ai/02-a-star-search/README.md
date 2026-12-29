# A-Star Search

**The shortest drive between two towns. A good guess of the rest of the way saves most of the search.**

![only four towns were looked at](docs/images/straight-towards-the-goal.svg)

A navigation system cannot look at every road of a country. A* (say "A star") adds one small thing to the search: a guess of how far it still is. Going on from the town where "driven so far" plus "guessed rest" is smallest pulls the search towards the goal.

As long as the guess is never too high, the way that is found is still the shortest one. The straight line is such a guess, because no road is shorter than the crow flies.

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
| **cost so far** | the kilometres from the start to this town |
| **heuristic** | the guess of the rest of the way |
| **admissible** | a guess that is never too high |
| **Dijkstra's method** | the same search with a guess of zero: the nearest town first |
| **priority queue** | a waiting line where the smallest number is served first, not the oldest |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, for n towns and m roads | a perfect guess: only the towns on the way | far fewer than all towns | O(m log n): a guess of zero |
| Space | O(way) | O(n) | O(n) |
| Length of the way | a guess that is never too high: the shortest | a guess a little too high: nearly the shortest | a wild guess: a bad way |

## The code

From [drive.py](drive.py):

```python
def shortest(roads: Roads, start: str, goal: str, guess: Callable[[str], float] = lambda town: 0.0) -> Drive:
    """Always goes on from the town with the smallest "driven so far + guess of the rest". O(roads * log towns).

    With a guess of 0 this is Dijkstra's method. With a guess that is never too high, it is A*, and the way is still the shortest.
    """
    driven, came_from, looked_at = {start: 0.0}, {start: None}, []
    waiting = [(guess(start), start)]
    while waiting:
        _, town = heapq.heappop(waiting)
        if town in looked_at:
            continue                       # an old, longer entry
        looked_at.append(town)
        if town == goal:
            break
        for following, length in roads.get(town, {}).items():
            total = driven[town] + length
            if total < driven.get(following, math.inf):
                driven[following], came_from[following] = total, town
                if following in looked_at:
                    looked_at.remove(following)
                heapq.heappush(waiting, (total + guess(following), following))
    if goal not in came_from:
        return Drive([], math.inf, looked_at)
    towns, town = [], goal
    while town is not None:
        towns.append(town)
        town = came_from[town]
    return Drive(towns[::-1], driven[goal], looked_at)
```

```python
def straight(places: Map, goal: str) -> Callable[[str], float]:
    """The guess: as the crow flies. No road is ever shorter, so the guess is never too high."""
    return lambda town: math.dist(places[town], places[goal])
```

| File | What is in it |
| --- | --- |
| [drive.py](drive.py) | The shortest drive between two towns: Dijkstra's method, and A* with a guess of the rest of the way. |
| [demo.py](demo.py) | Follows a navigation system that looks for the shortest drive from Ash to Elm. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_drive.py](test_drive.py) | Tests: A* finds ways as short as Dijkstra's method, and looks at fewer towns. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A guess that is sometimes too high | Then the best way can be missed. Straight lines are safe. |
| Stopping when the goal is seen for the first time | Stop when it is taken out of the waiting line. Until then, a shorter way may turn up. |
| Mixing kilometres and minutes | The guess and the roads need the same unit. For minutes, divide by the highest speed. |

## When to use it, and when not

- **Yes:** Navigation, figures in computer games, robots that move
- **Yes:** Any search with a goal and an honest guess of the rest
- **No:** Ways from one town to all others: use Dijkstra's method
- **No:** No idea of the rest of the way: the guess is zero then, and nothing is saved

## Try it yourself

1. You want the fastest drive, not the shortest. What do you change?

   <details><summary>Answer</summary>

   Roads get minutes, and the guess is the straight line divided by the highest allowed speed.

   </details>

2. What happens with a guess that is always exactly right?

   <details><summary>Answer</summary>

   The search goes straight to the goal and looks at nothing else.

   </details>

3. Which guess suits a town with streets like a chessboard?

   <details><summary>Answer</summary>

   Blocks to the east plus blocks to the north. It is never too high, and better than the straight line.

   </details>

## Sources

- Dijkstra, *A Note on Two Problems in Connexion with Graphs*, 1959.
- Hart, Nilsson and Raphael, *A Formal Basis for the Heuristic Determination of Minimum Cost Paths*, 1968.
- The towns are made up.

---

Classic AI. [All projects](../../index.md)
