# Mixture Models

**Two kinds of feet are hidden in one long list. Two bell curves find each other, by going back and forth.**

![children on the left, adults on the right](docs/images/the-bells-have-found-their-places.svg)

k-means says: this foot belongs to a child, full stop. A mixture model says: 87% child, 13% adult. That is more honest, above all in the middle, where both are possible.

The way it learns is famous. To know the bells, you must know who belongs where. To know who belongs where, you must know the bells. So you guess one, improve the other, and go back and forth. This is called EM, and it is used wherever something important is hidden.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **mixture** | several bell curves, each with its own share |
| **hidden, or latent** | something that nobody has written down, such as child or adult |
| **E step** | for each value: how much does it belong to each bell? |
| **M step** | for each bell: a new middle, width and share |
| **soft grouping** | belonging a little to several groups |
| **log-likelihood** | how well the bells explain the values |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n values, k bells, r rounds | O(n · k): clearly apart | O(n · k · r) | hundreds of rounds, if the bells overlap a lot |
| Space | O(n · k) | O(n · k) | O(n · k) |
| Quality | clearly separate bells | overlapping bells | a bell shrinks onto one single value, or the start was bad |

## The code

From [mixture.py](mixture.py):

```python
@dataclass(frozen=True)
class Mixture:
    """Several bells on a line: the share of each, its middle, and its width."""

    share: np.ndarray
    middle: np.ndarray
    width: np.ndarray

    def heights(self, x: np.ndarray) -> np.ndarray:
        """How high each bell is at each place, one column for each bell."""
        z = (np.asarray(x, dtype=float)[:, None] - self.middle) / self.width
        return self.share * np.exp(-(z**2) / 2) / (self.width * np.sqrt(2 * np.pi))

    def belongs(self, x: np.ndarray) -> np.ndarray:
        """How likely each value comes from each bell. Every row adds up to 1."""
        h = self.heights(x)
        return h / h.sum(axis=1, keepdims=True)

    def fit_of(self, x: np.ndarray) -> float:
        """How well the bells explain the values, on average (log-likelihood). Higher is better."""
        return float(np.log(self.heights(x).sum(axis=1)).mean())
```

```python
def improve(x: np.ndarray, belongs: np.ndarray, narrowest: float = 1e-3) -> Mixture:
    """New bells: each value counts for each bell as much as it belongs to it. O(values * bells)."""
    weight = belongs.sum(axis=0)
    middle = belongs.T @ x / weight
    width = np.sqrt((belongs * (x[:, None] - middle) ** 2).sum(axis=0) / weight)
    return Mixture(weight / len(x), middle, np.maximum(width, narrowest))
```

```python
def history(x: np.ndarray, start: Mixture, rounds: int = 200, enough: float = 1e-7) -> list[Mixture]:
    """Goes back and forth until the fit does not get better any more."""
    steps = [start]
    for _ in range(rounds):
        steps.append(improve(x, steps[-1].belongs(x)))
        if steps[-1].fit_of(x) - steps[-2].fit_of(x) < enough:
            break
    return steps
```

```python
def begin(x: np.ndarray, bells: int) -> Mixture:
    """Equal shares, middles spread over the values, and the same width for all."""
    return Mixture(np.full(bells, 1 / bells), np.quantile(x, (np.arange(bells) + 0.5) / bells), np.full(bells, x.std()))
```

| File | What is in it |
| --- | --- |
| [mixture.py](mixture.py) | A mixture of bell curves, learned by going back and forth: who belongs where, and where is each bell (EM). |
| [demo.py](demo.py) | Follows a shoe seller who has a pile of foot lengths, and nobody has written down which belong to children. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_mixture.py](test_mixture.py) | Tests of the bells and of going back and forth. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A bell collapses onto a single value | Do not let the width become smaller than some limit |
| One start only | It climbs the nearest hill, and not always the highest |
| Turning 51% into a plain yes | Keep the doubt. That is what this model is for. |

## When to use it, and when not

- **Yes:** When kinds overlap, and doubt is worth something
- **Yes:** When you want to make up new, similar values
- **No:** Values that are not shaped like bells at all

## Try it yourself

1. A foot is 23 cm long. Child or adult?

   <details><summary>Answer</summary>

   Probably an adult, with 68%.

   </details>

2. Why is the width of both bells the same at the beginning?

   <details><summary>Answer</summary>

   Because we know nothing yet. The first round changes it.

   </details>

3. What does k-means have to do with this?

   <details><summary>Answer</summary>

   It is the hard version: each value belongs completely to one group, and all widths are equal.

   </details>

## Sources

- Dempster, Laird and Rubin, *Maximum Likelihood from Incomplete Data via the EM Algorithm*, 1977.
- The feet are made up.

## The same, written in another way

- [14-mixture-models-v2](../14-mixture-models-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
