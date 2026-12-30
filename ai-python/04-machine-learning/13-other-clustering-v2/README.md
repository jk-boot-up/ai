# Clustering by Crowds and Family Trees with scikit-learn

**Four ways to find villages compete in three landscapes. Which one wins? It depends on the land.**

![four methods, three landscapes](docs/images/a-competition.svg)

There is no best method for grouping. This project lets four of them compete on landscapes where we know the truth: rings, dense and thin villages, and round clouds that touch.

Each way has its own idea of what a group is. If you know these ideas, you know in advance who will win.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **HDBSCAN** | tries out all reaches at once and keeps the groups that last longest |
| **Ward's rule** | join the two groups for which the spread grows least |
| **single linkage** | join by the nearest points |
| **complete linkage** | join by the farthest points |
| **adjusted Rand index** | how well two groupings agree: 1 is perfect, 0 is chance |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, k-means, n points | O(n) | O(n · rounds) | O(n · rounds) |
| Time, DBSCAN and HDBSCAN | O(n log n) | O(n log n) | O(n²) |
| Time, family tree | O(n²) | O(n²) | O(n²) |
| Space | O(n) | O(n) | O(n²) for the family tree |

## The code

From [islands.py](islands.py):

```python
def rings(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    kind = np.arange(n) % 2
    angle, radius = rng.uniform(0, 2 * np.pi, n), np.where(kind == 0, 1.0, 2.6) + rng.normal(0, 0.1, n)
    return np.column_stack([radius * np.cos(angle), radius * np.sin(angle)]), kind
```

```python
def dense_and_thin(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    kind = np.arange(n) % 3
    centre = np.array([[0.0, 0], [2.2, 0], [9, 0]])[kind]
    return centre + rng.normal(0, 1, (n, 2)) * np.array([0.25, 0.25, 1.6])[kind][:, None], kind
```

```python
def ways(k: int) -> dict:
    """Four ways. Only k-means and the family tree are told how many groups there are."""
    return {
        "k-means": lambda X: KMeans(k, n_init=10, random_state=0).fit_predict(X),
        "family tree": lambda X: fcluster(linkage(X, "ward"), k, "maxclust"),
        "DBSCAN": lambda X: DBSCAN(eps=0.5, min_samples=5).fit_predict(X),
        "HDBSCAN": lambda X: HDBSCAN(min_cluster_size=15, copy=True).fit_predict(X),
    }
```

```python
def agreement(found: np.ndarray, truth: np.ndarray) -> float:
    """The adjusted Rand index: 1 if both groupings are the same, whatever the names, and about 0 for pure chance."""
    return float(adjusted_rand_score(truth, found))
```

| File | What is in it |
| --- | --- |
| [islands.py](islands.py) | Other ways to group with scikit-learn and SciPy: HDBSCAN, family trees with different rules, and an honest comparison. |
| [demo.py](demo.py) | Lets four ways of grouping compete on three landscapes, and shows that none of them always wins. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_islands.py](test_islands.py) | Tests of the comparison. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking for the best method | Ask what a group should be: round, connected, or dense |
| Comparing names of groups | Group A of one method may be group B of another. The adjusted Rand index does not care. |
| Reading such a mark without knowing the truth | In real life there is no truth to compare with. Then look at members, and use the silhouette. |

## When to use it, and when not

- **Yes:** HDBSCAN as a first try on a map with noise
- **Yes:** k-means for round groups, and for very many points
- **No:** The family tree with more than some ten thousand points: it needs all distances

## Try it yourself

1. Why does k-means get 0 for the rings?

   <details><summary>Answer</summary>

   Both rings have the same middle. It cuts them in half like a cake.

   </details>

2. Why does joining by the nearest points find the rings?

   <details><summary>Answer</summary>

   Within a ring, there is always a neighbour close by, and between the rings there is a gap.

   </details>

3. When does this rule fail?

   <details><summary>Answer</summary>

   When a few points form a bridge between two groups.

   </details>

## Sources

- Campello, Moulavi and Sander, *HDBSCAN*, 2013.
- The landscapes are made up.

## The same, written in another way

- [13-other-clustering-v1](../13-other-clustering-v1): by hand

---

Machine learning. [All projects](../../index.md)
