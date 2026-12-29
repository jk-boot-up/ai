# Principal Components

**Turn the lamp until the shadow shows as much as possible. Then a few numbers say almost everything.**

![each leaf falls onto the best line](docs/images/the-best-direction.svg)

A teapot throws a shadow on the wall. From one side you see only a round blob, from another the handle and the spout. The shadow is always flat, but some shadows show much more than others.

Data with many columns are like that teapot. Principal component analysis finds the directions in which the things differ most, and throws the rest away. Often five columns really say only two things.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **principal component** | a direction in which the things differ as much as possible |
| **variance** | how far the points are spread out |
| **projection** | the shadow of the points on a line or a plane |
| **covariance** | how two columns move together |
| **eigenvector** | a direction that a matrix only stretches and does not turn |
| **power iteration** | applying a matrix again and again until only its strongest direction is left |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n rows, k columns, d directions | O(n · k²) | O(n · k² + d · k² · rounds) | O(n · k² + d · k² · rounds): two directions equally strong need many rounds |
| Space | O(k²) | O(k²) | O(k²) |
| Quality | columns that move together | a few strong directions | all columns independent: every direction is equally important |

## The code

From [shadow.py](shadow.py):

```python
def spread_along(X: np.ndarray, direction: np.ndarray) -> float:
    """How far the points are spread out if we only look along one direction (variance)."""
    d = np.asarray(direction, dtype=float)
    return float(((X - X.mean(axis=0)) @ (d / np.linalg.norm(d))).var())
```

```python
def strongest(C: np.ndarray, rounds: int = 1000, tiny: float = 1e-13) -> tuple[np.ndarray, float]:
    """The direction that a matrix stretches most, by applying it again and again (power iteration)."""
    v = np.random.default_rng(0).normal(size=len(C))
    v /= np.linalg.norm(v)
    for _ in range(rounds):
        new = C @ v
        length = np.linalg.norm(new)
        if length < tiny:
            return v, 0.0
        new /= length
        done = np.linalg.norm(new - v) < tiny
        v = new
        if done:
            break
    return v if v[np.abs(v).argmax()] > 0 else -v, float(v @ C @ v)
```

```python
@dataclass
class Shadow:
    """The best few directions, the middle of the data, and the spread along each direction."""

    keep: int

    def fit(self, X: np.ndarray) -> Shadow:
        """O(rows * columns²) for the table of relations, then the strongest direction, then the next one without it."""
        self.middle = X.mean(axis=0)
        Z = X - self.middle
        C = Z.T @ Z / len(X)
        self.all_spread = float(np.trace(C))
        found = []
        for _ in range(self.keep):
            direction, spread = strongest(C)
            found.append((direction, spread))
            C = C - spread * np.outer(direction, direction)
        self.directions = np.array([d for d, _ in found])
        self.spread = np.array([s for _, s in found])
        return self

    @property
    def share(self) -> np.ndarray:
        """Which part of everything each direction shows."""
        return self.spread / self.all_spread

    def flatten(self, X: np.ndarray) -> np.ndarray:
        """The shadow: a few numbers in place of many."""
        return (X - self.middle) @ self.directions.T

    def rebuild(self, few: np.ndarray) -> np.ndarray:
        """Back from the shadow to the thing, as well as possible."""
        return few @ self.directions + self.middle
```

| File | What is in it |
| --- | --- |
| [shadow.py](shadow.py) | Principal components: turn the lamp until the shadow shows as much as possible. |
| [demo.py](demo.py) | Follows a teapot under a lamp, and pupils whose five marks say almost the same. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shadow.py](test_shadow.py) | Tests of the directions, also against the library. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Columns with different units | Grams with large numbers win over metres. Bring all to one scale first. |
| Forgetting to take away the average | Then the first direction just points to the middle of the data |
| Reading a meaning into every direction | Only the first few are worth a name. The last ones are chance. |

## When to use it, and when not

- **Yes:** Drawing data with many columns on a flat page
- **Yes:** Making tables smaller before learning
- **No:** Bent shapes: a straight lamp cannot unroll a rolled-up carpet
- **No:** When the small differences are the ones that matter

## Try it yourself

1. All leaves have the same shape and differ only in size. How many directions are needed?

   <details><summary>Answer</summary>

   One: the size.

   </details>

2. Two columns are exactly the same. What do you see?

   <details><summary>Answer</summary>

   One direction has a spread of zero.

   </details>

3. Why is the best direction not simply the length?

   <details><summary>Answer</summary>

   The width grows with it. A slanted direction catches both.

   </details>

## Sources

- Pearson, 1901; Hotelling, 1933.
- The leaves and the marks are made up.

## The same, written in another way

- [15-principal-components-v2](../15-principal-components-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
