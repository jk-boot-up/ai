# Dropout and Normalisation

**In every training, half of the players stay at home. And everybody must speak equally loudly.**

![in every training, others stay at home](docs/images/the-star-player.svg)

Two small tricks have made deep networks practical. The first one sends random neurons home while learning, so that nobody relies on a single one. The second one makes all neurons equally loud, so that nobody is drowned out.

Both behave differently in training and in the match, and exactly this difference is the source of many mistakes.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 90 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **dropout** | while learning, some neurons are switched off at random |
| **batch norm** | average 0 and spread 1 for each neuron, within a handful |
| **layer norm** | the same within each single example |
| **running average** | what was remembered while learning, for the time when there is no handful |
| **regularisation** | everything that makes learning by heart harder |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a handful of b, width w | O(b · w) | O(b · w) | O(b · w) |
| Extra space | dropout: O(b · w) while learning | batch norm: O(w) | the same |
| Rounds until it has learned | with a norm: fewer | with dropout: more | without a norm in deep networks: never |

## The code

From [team.py](team.py):

```python
@dataclass
class Dropout:
    """While learning, each neuron stays at home with a chance of `share`. The others speak louder, so that the sum stays the same."""

    share: float
    rng: np.random.Generator
    mask: np.ndarray | None = None

    def forward(self, x: np.ndarray, learning: bool) -> np.ndarray:
        if not learning or self.share == 0:
            self.mask = None
            return x
        self.mask = (self.rng.random(x.shape) >= self.share) / (1 - self.share)
        return x * self.mask

    def backward(self, blame: np.ndarray) -> np.ndarray:
        """Whoever stayed at home gets no blame."""
        return blame if self.mask is None else blame * self.mask
```

```python
@dataclass
class BatchNorm:
    """Gives every neuron the average 0 and the spread 1 within a handful, and then two learned numbers: how loud, and how far shifted."""

    size: int
    keep: float = 0.9
    params: list[np.ndarray] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.params = [np.ones(self.size), np.zeros(self.size)]
        self.mean, self.var = np.zeros(self.size), np.ones(self.size)

    def forward(self, x: np.ndarray, learning: bool) -> np.ndarray:
        """In the exam there is perhaps only one example. Then the averages that were remembered while learning are used."""
        loud, shift = self.params
        if learning:
            m, v = x.mean(axis=0), x.var(axis=0)
            self.mean = self.keep * self.mean + (1 - self.keep) * m
            self.var = self.keep * self.var + (1 - self.keep) * v
        else:
            m, v = self.mean, self.var
        self.wide = np.sqrt(v + 1e-5)
        self.z = (x - m) / self.wide
        return loud * self.z + shift

    def backward(self, blame: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        """The blame for the inputs, and the slopes of the two learned numbers. Every example also moved the average of the others."""
        n, own = len(blame), blame * self.params[0]
        back = (own - own.mean(axis=0) - self.z * (own * self.z).sum(axis=0) / n) / self.wide
        return back, [(blame * self.z).sum(axis=0), blame.sum(axis=0)]
```

```python
def layer_norm(x: np.ndarray) -> np.ndarray:
    """The same idea, but within each single example. It does not need a handful, so language models use it."""
    return (x - x.mean(axis=1, keepdims=True)) / np.sqrt(x.var(axis=1, keepdims=True) + 1e-5)
```

```python
class Net:
    """Two hidden layers for yes or no, each with an optional norm before the bend and dropout after it."""

    def __init__(self, inputs: int, hidden: int, share: float = 0.0, norm: bool = False, start: float | None = None, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        sizes = [inputs, hidden, hidden, 1]
        self.W = [rng.normal(0, np.sqrt(2 / a) if start is None else start, (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
        self.b = [np.zeros(s) for s in sizes[1:]]
        self.norms = [BatchNorm(hidden) if norm else None for _ in range(2)]
        self.drops = [Dropout(share, rng) for _ in range(2)]

    def forward(self, X: np.ndarray, learning: bool = False) -> np.ndarray:
        self.seen, self.z = [X], []
        for i in range(2):
            z = self.seen[-1] @ self.W[i] + self.b[i]
            z = self.norms[i].forward(z, learning) if self.norms[i] else z
            self.z.append(z)
            self.seen.append(self.drops[i].forward(np.maximum(z, 0), learning))
        return 1 / (1 + np.exp(-np.clip(self.seen[-1] @ self.W[2] + self.b[2], -50, 50)))

    def step(self, X: np.ndarray, y: np.ndarray, rate: float) -> None:
        """Forwards while learning, back, and one small step."""
        blame = (self.forward(X, learning=True) - y) / len(y)
        for i in (2, 1, 0):
            down, side = self.seen[i].T @ blame, blame.sum(axis=0)
            if i:
                blame = self.drops[i - 1].backward(blame @ self.W[i].T) * (self.z[i - 1] > 0)
            self.W[i] -= rate * down
            self.b[i] -= rate * side
            if i and self.norms[i - 1]:
                blame, slopes = self.norms[i - 1].backward(blame)
                for p, s in zip(self.norms[i - 1].params, slopes, strict=True):
                    p -= rate * s

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean((self.forward(X) > 0.5) == y))

    def loss(self, X: np.ndarray, y: np.ndarray) -> float:
        p = self.forward(X)
        return float(-np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12)))
```

| File | What is in it |
| --- | --- |
| [team.py](team.py) | Dropout and normalisation by hand: no player is indispensable, and everybody speaks equally loudly. |
| [demo.py](demo.py) | Follows a football team that must not depend on one single player, and in which everybody speaks equally loudly. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_team.py](test_team.py) | Tests of both parts, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting the switch in the match | Then players stay at home, and the answer is different each time |
| Batch norm with a handful of one or two | An average of two is worth nothing. Take layer norm. |
| Dropout and still learning only briefly | It needs more rounds, because each time only a part is learning |

## When to use it, and when not

- **Yes:** Dropout, if there are many weights and few examples
- **Yes:** A norm in every deep network
- **No:** Strong dropout in tiny networks: then there is nobody left to play

## Try it yourself

1. Half stay at home. Why do the others count double?

   <details><summary>Answer</summary>

   So that the sum stays the same on average, and the next layer notices nothing.

   </details>

2. What does batch norm do with 100, 102 and 104?

   <details><summary>Answer</summary>

   -1.2, 0 and 1.2: average 102, spread 1.63.

   </details>

3. Why do language models use layer norm?

   <details><summary>Answer</summary>

   Sentences have different lengths, and in use there is often only one of them.

   </details>

## Sources

- Srivastava and others, *Dropout*, 2014; Ioffe and Szegedy, *Batch Normalization*, 2015; Ba, Kiros and Hinton, *Layer Normalization*, 2016.

## The same, written in another way

- [08-dropout-and-normalisation-v2](../08-dropout-and-normalisation-v2): with the usual library

---

Neural networks. [All projects](../../index.md)
