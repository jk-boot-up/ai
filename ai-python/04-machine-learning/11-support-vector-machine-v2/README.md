# Support Vector Machine with scikit-learn

**The river is bent, and so must be the street. Nearness to a few important houses does the trick.**

![a bent street between two bent villages](docs/images/the-river-is-bent.svg)

Lifting houses into a higher space is a lovely idea, but which new columns should you add? The kernel trick answers: none. You only need to know how near two houses are to each other. That is as if you had lifted them into a space with endlessly many dimensions, without ever going there.

Two settings decide everything: how far nearness reaches, and how much a wrong house costs. The library searches for both.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 26 seconds and about 100 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **kernel** | a function that says how near two things are |
| **RBF** | the most common one: 1 for the same place, and quickly towards 0 with the distance |
| **gamma** | how quickly nearness fades |
| **C** | the price for a house on the wrong side |
| **kernel trick** | working in a very high space without ever calculating a single place in it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n houses | O(n²) | between O(n²) and O(n³) | O(n³) |
| Time for one answer, v support vectors | O(1): very few of them | O(v) | O(n): all houses are remembered |
| Space | O(v) | O(v), and a cache while learning | O(n) |

## The code

From [street.py](street.py):

```python
def nearness(a: np.ndarray, b: np.ndarray, gamma: float) -> np.ndarray:
    """The RBF kernel: 1 for the same place, and quickly towards 0 with the distance. A large gamma only sees the closest houses."""
    return np.exp(-gamma * ((a[:, None, :] - b[None]) ** 2).sum(axis=2))
```

```python
def by_hand(model: SVC, X: np.ndarray) -> np.ndarray:
    """What the model computes: how near the new place is to each house at the edge, weighted and added up."""
    return nearness(X, model.support_vectors_, model._gamma) @ model.dual_coef_[0] + model.intercept_[0]
```

```python
def search(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Tries prices and gammas in steps of ten, with five exams each."""
    model = make_pipeline(StandardScaler(), SVC())
    return GridSearchCV(model, {"svc__C": [0.1, 1, 10, 100], "svc__gamma": [0.01, 0.1, 1, 10, 100]}, cv=5).fit(X, y)
```

```python
def moons(n: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Two villages along a bent river: two half moons that reach into each other."""
    rng = np.random.default_rng(seed)
    y = np.arange(n) % 2
    t = rng.uniform(0, np.pi, n)
    X = np.where(y[:, None] == 0, np.column_stack([np.cos(t), np.sin(t)]), np.column_stack([1 - np.cos(t), 0.4 - np.sin(t)]))
    return X + rng.normal(0, 0.2, (n, 2)), y
```

| File | What is in it |
| --- | --- |
| [street.py](street.py) | Support vector machines with scikit-learn: bent streets with the kernel trick, and the search for good settings. |
| [demo.py](demo.py) | Follows the road builder to a bent river, where no straight street will do. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_street.py](test_street.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving gamma to luck | Search in steps of ten: 0.01, 0.1, 1, 10, 100 |
| A hundred thousand rows | It takes for ever. Use `LinearSVC`, or boosting. |
| Forgetting to scale | Nearness is a distance, so all columns need the same range |

## When to use it, and when not

- **Yes:** A few hundred or thousand examples with bent borders
- **No:** Large tables
- **No:** When you want to explain the answer

## Try it yourself

1. Gamma is 1, and two houses are 1 apart. How near are they?

   <details><summary>Answer</summary>

   e⁻¹, which is about 0.37.

   </details>

2. The model remembers all 200 of 200 houses. What does that tell you?

   <details><summary>Answer</summary>

   It is learning by heart. Gamma is much too large.

   </details>

3. How is this related to nearest neighbours?

   <details><summary>Answer</summary>

   Here, too, near examples vote. But only the important ones, and each with its own weight.

   </details>

## Sources

- Aizerman, Braverman and Rozonoer, 1964, had the idea of the kernel trick; Boser, Guyon and Vapnik, 1992, used it for this.
- The villages are made up.

## The same, written in another way

- [11-support-vector-machine-v1](../11-support-vector-machine-v1): by hand

---

Machine learning. [All projects](../../index.md)
