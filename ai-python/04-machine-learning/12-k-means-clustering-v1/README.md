# k-means Clustering

**Where should a baker put three stalls in a town? Send everybody to the nearest one, move the stalls, and repeat.**

![nobody moves any more, and still it is bad](docs/images/bad-luck.svg)

Until now, every example came with the right answer. Here there is none. Nobody has written down which house belongs to which group. The computer finds the groups by itself, and that is called unsupervised learning.

k-means does it with two simple moves, over and over: everybody goes to the nearest centre, and each centre goes to the middle of its people.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **unsupervised learning** | learning from examples without right answers |
| **cluster** | a group of points that lie close together |
| **centre, or centroid** | the middle of a group |
| **k** | how many groups there should be; we choose it |
| **k-means++** | a clever start: each further centre most likely far away from the others |
| **elbow** | the place in the curve where more groups stop helping much |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n points, k centres, r rounds | O(n · k): a lucky start | O(n · k · r) with a few dozen rounds | the number of rounds can explode, but that hardly ever happens |
| Space | O(n + k) | O(n · k) here | O(n · k) here |
| Quality | round groups of similar size | good, after several tries | an unlucky start, or groups that are long and bent |

## The code

From [kmeans.py](kmeans.py):

```python
def nearest(X: np.ndarray, centres: np.ndarray) -> np.ndarray:
    """The number of the nearest centre for each point. O(points * centres)."""
    return ((X[:, None, :] - centres[None]) ** 2).sum(axis=2).argmin(axis=1)
```

```python
def middles(X: np.ndarray, group: np.ndarray, centres: np.ndarray) -> np.ndarray:
    """Moves each centre into the middle of its points. A centre without points stays where it is."""
    return np.array([X[group == k].mean(axis=0) if np.any(group == k) else c for k, c in enumerate(centres)])
```

```python
def history(X: np.ndarray, start: np.ndarray, most: int = 100) -> list[tuple[np.ndarray, np.ndarray]]:
    """All rounds until nothing changes any more: the centres and the groups of each round."""
    centres = np.asarray(start, dtype=float)
    rounds = [(centres, nearest(X, centres))]
    for _ in range(most):
        moved = middles(X, rounds[-1][1], rounds[-1][0])
        group = nearest(X, moved)
        done = np.allclose(moved, rounds[-1][0])
        if done:
            break
        rounds.append((moved, group))
    return rounds
```

```python
def spread_start(X: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """k-means++: the first centre is any point, and each further one is most likely far away from all that are there already."""
    centres = [X[rng.integers(len(X))]]
    while len(centres) < k:
        far = ((X[:, None] - np.array(centres)[None]) ** 2).sum(axis=2).min(axis=1)
        centres.append(X[rng.choice(len(X), p=far / far.sum())])
    return np.array(centres)
```

```python
def kmeans(X: np.ndarray, k: int, seed: int = 0, tries: int = 10) -> tuple[np.ndarray, np.ndarray, float]:
    """The best of several tries, each from another start: centres, groups and the sum of all squared ways."""
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(tries):
        centres, group = history(X, spread_start(X, k, rng))[-1]
        total = walk(X, group, centres)
        if best is None or total < best[2]:
            best = centres, group, total
    return best
```

| File | What is in it |
| --- | --- |
| [kmeans.py](kmeans.py) | k-means: put every point to its nearest centre, move each centre into the middle of its points, and repeat. |
| [demo.py](demo.py) | Follows a baker who wants to place three stalls in a town, so that nobody has to walk far. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_kmeans.py](test_kmeans.py) | Tests of both halves of a round, and of the whole. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only one try | Start several times, and take the smallest total |
| Choosing the number of groups with the smallest total | The total always gets smaller. Look for the bend. |
| Columns with different units | Bring all to one range first |
| Believing that the groups must exist | k-means always finds as many as you ask for, even in pure chance |

## When to use it, and when not

- **Yes:** Round groups, and an idea of how many there may be
- **Yes:** Placing things in the middle of people
- **No:** Long, bent or very different groups
- **No:** Many points far outside: they pull the centres away

## Try it yourself

1. Why can the total never grow?

   <details><summary>Answer</summary>

   Going to the nearest centre makes no way longer, and the middle is the place with the smallest sum of squared ways.

   </details>

2. What happens with as many stalls as houses?

   <details><summary>Answer</summary>

   The total is zero, and it is useless.

   </details>

3. One house lies 100 kilometres outside. What happens?

   <details><summary>Answer</summary>

   It pulls a stall far away, or gets one for itself.

   </details>

## Sources

- Lloyd, 1957, published in 1982; Arthur and Vassilvitskii, *k-means++*, 2007.
- The town is made up.

## The same, written in another way

- [12-k-means-clustering-v2](../12-k-means-clustering-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
