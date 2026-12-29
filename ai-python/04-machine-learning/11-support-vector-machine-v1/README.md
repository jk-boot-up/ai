# Support Vector Machine

**Two villages do not like each other. Lay the widest possible street between them.**

![as far as possible from both sides](docs/images/the-widest-street.svg)

Many lines can separate two groups. Which one is the best? The one that keeps the largest distance to both sides, because a new house will then most likely still be on its proper side.

The beautiful part: only the few houses at the edge of the street decide where it runs. And if no straight street is possible, the houses are lifted up into another dimension, where it suddenly is.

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
| **margin** | the width of the street |
| **support vector** | a house at the edge of the street, or on it |
| **hinge loss** | what a house costs: nothing if it is far enough away, and more the further it stands on the wrong side |
| **soft margin** | a few houses may stand on the street, for a price |
| **C, or strictness** | how high this price is |
| **lifting** | adding new columns, so that a straight cut becomes possible |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n houses, k columns, s steps | O(s · k · n) | O(s · k · n) | O(s · k · n) |
| Time for one answer | O(k) | O(k) | O(k) |
| Space | O(k) | O(k) | O(n · k) while learning |
| Quality | a wide gap between the groups | a few houses on the street | groups that are mixed everywhere |

## The code

From [street.py](street.py):

```python
@dataclass
class Street:
    """The middle of the street is where w*x + b = 0, and its edges are where this is +1 and -1. `strict` is the price for a house on the street."""

    strict: float = 10.0
    w: np.ndarray = field(default_factory=lambda: np.zeros(2))
    b: float = 0.0

    def side(self, X: np.ndarray) -> np.ndarray:
        """Above 0: one village. Below 0: the other one. Between -1 and 1: on the street."""
        return X @ self.w + self.b

    def cost(self, X: np.ndarray, y: np.ndarray) -> float:
        """A narrow street costs, and every house that stands on the street or on the wrong side costs too (hinge loss)."""
        return float(self.w @ self.w / 2 + self.strict * np.maximum(0, 1 - y * self.side(X)).mean())

    def fit(self, X: np.ndarray, y: np.ndarray, steps: int = 40_000) -> Street:
        """y is +1 or -1. Only houses on the street push; all others are ignored. O(steps * n). The answer is the average of the later steps."""
        self.w, self.b = np.zeros(X.shape[1]), 0.0
        total_w, total_b, count = np.zeros(X.shape[1]), 0.0, 0
        middle = X.mean(axis=0)
        Z = X - middle
        for t in range(1, steps + 1):
            near = y * (Z @ self.w + self.b) < 1
            rate = 1 / (t + 10)
            self.w = self.w - rate * (self.w - self.strict * (y[near] @ Z[near]) / len(y))
            self.b += rate * self.strict * y[near].sum() / len(y)
            if t > steps // 2:
                total_w, total_b, count = total_w + self.w, total_b + self.b, count + 1
        self.w, self.b = total_w / count, total_b / count
        self.b -= float(self.w @ middle)
        return self

    @property
    def width(self) -> float:
        return float(2 / np.linalg.norm(self.w))

    def at_the_edge(self, X: np.ndarray, y: np.ndarray, slack: float = 0.05) -> np.ndarray:
        """The support vectors: the houses at the edge of the street or on it. Only they decide where it runs."""
        return np.flatnonzero(y * self.side(X) <= 1 + slack)
```

```python
def lift(X: np.ndarray) -> np.ndarray:
    """Adds a height to each point: the squared distance from the middle. A ring around a village becomes a high plateau."""
    return np.column_stack([X, (X**2).sum(axis=1)])
```

| File | What is in it |
| --- | --- |
| [street.py](street.py) | The widest street between two villages: a linear support vector machine, learned by walking downhill. |
| [demo.py](demo.py) | Follows a road builder who has to lay a street between two villages that do not like each other. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_street.py](test_street.py) | Tests of the street, also against the exact solver of the library. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Columns with different units | The street is wide in the unit with the large numbers. Bring all to one range first. |
| Being too strict | One odd house then makes the street very narrow |
| Reading the distance from the street as a chance | It is only a distance. Use logistic regression if you need chances. |

## When to use it, and when not

- **Yes:** Few examples and many columns, with groups that can be separated well
- **No:** Hundreds of thousands of examples with bent streets: it becomes slow
- **No:** When you need honest chances

## Try it yourself

1. A new house is built far away from the street. Does the street move?

   <details><summary>Answer</summary>

   No. Only houses at the edge count.

   </details>

2. Two houses stand at (0, 0) and (4, 0). How wide is the widest street, and where is its middle?

   <details><summary>Answer</summary>

   4 wide, and its middle is at 2.

   </details>

3. Which new column would separate a village from the farms around it?

   <details><summary>Answer</summary>

   The distance from the middle, or its square.

   </details>

## Sources

- Boser, Guyon and Vapnik, 1992; Cortes and Vapnik, *Support-Vector Networks*, 1995.
- The villages are made up.

## The same, written in another way

- [11-support-vector-machine-v2](../11-support-vector-machine-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
