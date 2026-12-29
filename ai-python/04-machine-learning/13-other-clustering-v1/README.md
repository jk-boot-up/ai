# Clustering by Crowds and Family Trees

**Look down on a lake at night. Each chain of lights is a village, and a lonely light is just a farm.**

![two villages, and five that stay alone](docs/images/follow-the-crowd.svg)

k-means loves round groups, wants to know their number, and puts even the loneliest point into one of them. Real groups can be long and bent, and some points belong to nobody.

DBSCAN follows the crowd: from light to light, as long as enough of them are near. A family tree joins the two nearest groups again and again, and you cut it wherever it suits you.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **DBSCAN** | a method that follows places with many points |
| **reach, or eps** | how far one looks around |
| **core point** | a point with enough others within its reach |
| **noise** | points that belong to no group |
| **hierarchical clustering** | joining the nearest groups, step by step |
| **dendrogram** | the drawing of such a family tree |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, crowds, n points | O(n log n) with a tree for the map | O(n log n) | O(n²), as in the simple code here |
| Time, family tree | O(n²) | O(n²) | O(n³), as in the simple code here |
| Space | O(n) | O(n) crowds, O(n²) tree | O(n²) |
| Quality | groups with clear gaps | one good reach for all | one dense and one thin group: no reach fits both |

## The code

From [islands.py](islands.py):

```python
def dbscan(X: np.ndarray, reach: float, crowd: int) -> np.ndarray:
    """Whoever has at least `crowd` points (itself included) within reach is in a crowd. Crowds that touch are one group. Whoever is near none is alone.

    O(n²) here; with a k-d tree O(n log n) on a map.
    """
    near = [np.flatnonzero(((X - p) ** 2).sum(axis=1) <= reach**2) for p in X]
    group = np.full(len(X), ALONE)
    found = 0
    for start in range(len(X)):
        if group[start] != ALONE or len(near[start]) < crowd:
            continue
        group[start] = found
        waiting = deque([start])
        while waiting:
            for other in near[waiting.popleft()]:
                if group[other] == ALONE:
                    group[other] = found
                    if len(near[other]) >= crowd:
                        waiting.append(other)
        found += 1
    return group
```

```python
def family_tree(X: np.ndarray) -> list[tuple[int, int, float]]:
    """Joins the two nearest groups, again and again, until only one is left. The way between two groups is that of their nearest points.

    New groups get the numbers n, n+1, ... O(n³) in this simple form.
    """
    ways = np.sqrt(((X[:, None] - X[None]) ** 2).sum(axis=2))
    np.fill_diagonal(ways, np.inf)
    name = list(range(len(X)))
    joined = []
    for step in range(len(X) - 1):
        a, b = sorted(divmod(int(ways.argmin()), len(X)))
        joined.append((*sorted((name[a], name[b])), float(ways[a, b])))
        ways[a] = np.minimum(ways[a], ways[b])
        ways[:, a] = ways[a]
        ways[a, a] = np.inf
        ways[b], ways[:, b] = np.inf, np.inf
        name[a] = len(X) + step
    return joined
```

```python
def cut(joined: list[tuple[int, int, float]], n: int, height: float) -> np.ndarray:
    """Cuts the family tree at a height: all joins above it are undone."""
    members = {i: [i] for i in range(n)}
    for step, (a, b, way) in enumerate(joined):
        if way <= height:
            members[n + step] = members.pop(a) + members.pop(b)
    group = np.empty(n, dtype=int)
    for k, m in enumerate(sorted(members.values(), key=min)):
        group[m] = k
    return group
```

| File | What is in it |
| --- | --- |
| [islands.py](islands.py) | Clustering without a given number of groups: DBSCAN follows crowds, and a family tree joins the nearest groups step by step. |
| [demo.py](demo.py) | Follows somebody who looks down on a lake at night and counts the villages by their lights. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_islands.py](test_islands.py) | Tests, also against the library. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Guessing the reach | Measure how far away the fourth nearest neighbour usually is |
| Forcing lonely points into a group | Being alone is an answer, too. Often these are the interesting ones. |
| Joining by the nearest points when a thin bridge lies between two groups | Then both become one. Another rule for joining helps. |

## When to use it, and when not

- **Yes:** Places on a map, and groups of any shape
- **Yes:** When it must be allowed to belong to nobody
- **No:** Groups that are very differently dense
- **No:** Very many columns: there, nothing is near

## Try it yourself

1. On a line there are lights at 0, 1, 2, 10, 11, 12 and 30. Reach 1, a crowd is 3. What comes out?

   <details><summary>Answer</summary>

   Two groups, and the light at 30 is alone.

   </details>

2. At which height must you cut so that all cities but Lugano belong together?

   <details><summary>Answer</summary>

   Between 79 and 126 kilometres.

   </details>

3. What happens with an endless reach?

   <details><summary>Answer</summary>

   Everything becomes one group.

   </details>

## Sources

- Ester, Kriegel, Sander and Xu, *DBSCAN*, 1996.
- The lights are made up; the places of the Swiss cities are rounded.

## The same, written in another way

- [13-other-clustering-v2](../13-other-clustering-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
