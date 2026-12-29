# Anomaly Detection

**Which payment on this card was not yours? The odd one is quickly alone.**

![the combination makes it odd](docs/images/the-odd-combination.svg)

Nobody can show a computer all the ways in which a card can be stolen. But it can learn what is usual, and then notice what is not.

Two ideas lead there. Measure how far away something is from the usual, with a measure that is not fooled by the odd one itself. Or cut the data at random places, and count how quickly a point is alone.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **anomaly, or outlier** | something that does not fit with the rest |
| **median** | the value in the middle of a sorted row |
| **MAD** | the usual distance from the median |
| **masking** | a crazy value makes the average crazy as well, and so hides itself |
| **isolation forest** | many random cuts; whoever is alone after a few cuts is odd |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the usual, n values | O(n log n) | O(n log n) | O(n log n) |
| Time for one point, r rounds, samples of s | O(r): alone at once | O(r · s) | O(r · s · log s) |
| Space | O(s) | O(r · s) | O(r · s) |
| Quality | single points far outside | odd combinations | many odd ones close together: they look like a group of their own |

## The code

From [odd.py](odd.py):

```python
def usual(values: np.ndarray) -> tuple[float, float]:
    """The median, and the usual distance from it (MAD). A few crazy values cannot move them."""
    middle = float(np.median(values))
    return middle, float(np.median(np.abs(values - middle)))
```

```python
def how_odd(values: np.ndarray, new: np.ndarray) -> np.ndarray:
    """How many usual distances a value is away from the median. For a bell curve, 1.4826 usual distances are one standard deviation."""
    middle, distance = usual(values)
    return np.abs(np.asarray(new, dtype=float) - middle) / (1.4826 * distance)
```

```python
def cuts_until_alone(point: np.ndarray, others: np.ndarray, rng: np.random.Generator, limit: int) -> float:
    """Cuts the points at random places, always keeps the side of `point`, and counts until it is alone."""
    cuts = 0
    while len(others) > 1 and cuts < limit:
        low, high = others.min(axis=0), others.max(axis=0)
        open_columns = np.flatnonzero(high > low)
        if len(open_columns) == 0:
            break
        c = rng.choice(open_columns)
        place = rng.uniform(low[c], high[c])
        others = others[(others[:, c] < place) == (point[c] < place)]
        cuts += 1
    return cuts + expected_cuts(len(others))
```

```python
@dataclass
class Isolation:
    """Asks many times how quickly a point is alone. The answer lies between 0 and 1; clearly above 0.6 is odd."""

    rounds: int = 100
    sample: int = 64
    seed: int = 0

    def fit(self, X: np.ndarray) -> Isolation:
        self.X = X
        return self

    def score(self, points: np.ndarray) -> np.ndarray:
        """O(points * rounds * sample). The library builds the trees once and is much faster."""
        rng = np.random.default_rng(self.seed)
        size = min(self.sample, len(self.X))
        limit = int(np.ceil(np.log2(size)))
        samples = [self.X[rng.choice(len(self.X), size, replace=False)] for _ in range(self.rounds)]
        cuts = np.array([[cuts_until_alone(p, np.vstack([s, p]), rng, limit) for s in samples] for p in points])
        return 2.0 ** (-cuts.mean(axis=1) / expected_cuts(size))
```

| File | What is in it |
| --- | --- |
| [odd.py](odd.py) | Finding what does not fit: far from the usual, or quickly alone in a forest of random cuts. |
| [demo.py](demo.py) | Follows somebody who looks through the payments of a card, and finds one that does not fit. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_odd.py](test_odd.py) | Tests of both ways. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Average and standard deviation | The crazy value makes both of them larger. Median and usual distance stay calm. |
| Looking at each column by itself | Sometimes only the combination is odd |
| Taking every odd thing for a theft | Odd means: have a look. A holiday is odd as well. |

## When to use it, and when not

- **Yes:** When the bad cases are rare, and always different
- **Yes:** Checking sensors, payments or typing mistakes
- **No:** When you have many known bad cases: then learn from them directly

## Try it yourself

1. The values are 1, 2, 3, 4 and 100. What are the median and the usual distance?

   <details><summary>Answer</summary>

   3 and 1.

   </details>

2. Why is a cut more likely to separate a far point?

   <details><summary>Answer</summary>

   Between it and the others there is a lot of empty space, and a random cut mostly falls there.

   </details>

3. You stop everything above 0.5. How many honest payments are stopped?

   <details><summary>Answer</summary>

   65 of 200. Nobody would keep such a card.

   </details>

## Sources

- Liu, Ting and Zhou, *Isolation Forest*, 2008.
- The payments are made up.

## The same, written in another way

- [16-anomaly-detection-v2](../16-anomaly-detection-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
