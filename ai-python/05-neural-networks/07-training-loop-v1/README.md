# Training Loop

**A network goes to school. After a few seconds, it can read handwritten digits, and knows when to stop.**

![each digit has eight times eight points](docs/images/the-first-day-at-school.svg)

All the parts are there: neurons, blame that walks back, and small steps. Now they are put together into a whole training, from the first random guess to the exam.

The loop is short, and it is the same for a tiny network as for the largest models in the world. Only the numbers are different.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **epoch, or round** | every example was seen once |
| **batch, or handful** | the examples that share one step |
| **softmax** | turns marks into shares that add up to 1 |
| **cross-entropy** | the surprise about the right answer |
| **validation set** | examples that are only watched, never learned |
| **early stopping** | stop when the watched examples no longer get better |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n examples, w weights | O(n · w) | O(n · w) | O(n · w) |
| Time in all, r rounds | stops early | O(r · n · w) | O(r · n · w) |
| Space | O(w) | O(w + handful) | O(w + handful) |

## The code

From [training.py](training.py):

```python
@dataclass
class Net:
    """One hidden layer with relu, and one share for each digit."""

    hidden: int = 32
    seed: int = 0
    params: list[np.ndarray] = field(default_factory=list)

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        first, last = rng.normal(0, np.sqrt(2 / 64), (64, self.hidden)), rng.normal(0, np.sqrt(1 / self.hidden), (self.hidden, 10))
        self.params = [first, np.zeros(self.hidden), last, np.zeros(10)]

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        W1, b1, W2, b2 = self.params
        H = np.maximum(X @ W1 + b1, 0)
        return H, shares(H @ W2 + b2)

    def loss(self, X: np.ndarray, y: np.ndarray) -> float:
        """The surprise about the right digit, on average."""
        return float(-np.log(self.forward(X)[1][np.arange(len(y)), y] + 1e-12).mean())

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean(self.forward(X)[1].argmax(axis=1) == y))

    def backward(self, X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
        """All slopes. For the shares, the blame is simply: what it said minus what is true."""
        H, p = self.forward(X)
        blame = p.copy()
        blame[np.arange(len(y)), y] -= 1
        blame /= len(y)
        back = (blame @ self.params[2].T) * (H > 0)
        return [X.T @ back, back.sum(axis=0), H.T @ blame, blame.sum(axis=0)]
```

```python
def shares(z: np.ndarray) -> np.ndarray:
    """Softmax: turns ten marks into ten shares that add up to 1."""
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)
```

```python
def handfuls(n: int, size: int, rng: np.random.Generator) -> Iterator[np.ndarray]:
    """Mixes the examples like cards, and deals them in handfuls."""
    order = rng.permutation(n)
    for i in range(0, n, size):
        yield order[i : i + size]
```

```python
def train(net: Net, X: np.ndarray, y: np.ndarray, X_watch: np.ndarray, y_watch: np.ndarray, rounds: int = 60,
          size: int = 32, rate: float = 0.1, patience: int = 10) -> Report:
    """Forwards, back, a small step, for every handful. After each round it looks at the watched digits.
    It keeps the best weights, and stops when nothing gets better."""
    rng = np.random.default_rng(net.seed)
    report, best = Report(), [p.copy() for p in net.params]
    for i in range(rounds):
        for part in handfuls(len(y), size, rng):
            for p, s in zip(net.params, net.backward(X[part], y[part]), strict=True):
                p -= rate * s
        report.known.append(net.loss(X, y))
        report.watched.append(net.loss(X_watch, y_watch))
        if report.watched[-1] <= min(report.watched):
            report.best_round, best = i, [p.copy() for p in net.params]
        elif i - report.best_round >= patience:
            break
    net.params = best
    return report
```

| File | What is in it |
| --- | --- |
| [training.py](training.py) | A whole training by hand: a network for ten digits, handfuls, rounds, and stopping in time. |
| [demo.py](demo.py) | Follows a network through its school days, until it can read handwritten digits. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_training.py](test_training.py) | Tests of every part of the training. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using the exam to decide when to stop | Then it is no exam any more. Keep a third pile for watching. |
| Not mixing the examples | If all the zeros come first, the network forgets them while it sees the nines |
| Keeping the last weights | Keep the best ones. The last ones may already know too much by heart. |

## When to use it, and when not

- **Yes:** Whenever a network is trained, small or huge
- **No:** Training for a fixed number of rounds without watching

## Try it yourself

1. There are 1,197 digits in handfuls of 32. How many steps does one round have?

   <details><summary>Answer</summary>

   38; the last handful has 13 digits.

   </details>

2. Before school, the surprise is about 2.3. Why just that?

   <details><summary>Answer</summary>

   With ten equally likely digits it is -ln(1/10) = 2.303.

   </details>

3. Why is the blame at the end simply "said minus true"?

   <details><summary>Answer</summary>

   The slopes of softmax and of cross-entropy cancel each other out.

   </details>

## Sources

- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [07-training-loop-v2](../07-training-loop-v2): with the usual library

---

Neural networks. [All projects](../../index.md)
