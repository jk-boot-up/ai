# Low-Rank Adaptation

**If you need a coat for the winter, you do not grow new skin. You put something on. A finished model can do that, too.**

![less room, and fewer mistakes](docs/images/who-learns-best.svg)

A finished model is to learn something new. You could change all of its weights. But that is expensive, and with only a few examples, it even goes wrong easily.

Low-rank adaptation leaves the model exactly as it is. It only adds two narrow tables next to each large one. Here, you build that by hand, with all the slopes.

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
| **low-rank adaptation** | LoRA: a small add-on instead of new weights |
| **rank** | how narrow the two tables are |
| **frozen weights** | weights that are no longer changed |
| **merging** | melting the add-on into the large table |
| **catastrophic forgetting** | learning the new, and losing the old |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Weights that learn, table of a by b, width r | O(r · (a + b)) | O(r · (a + b)) | O(a · b), if r is as wide as the table |
| Extra time in use | none, after melting | O(r · (a + b)) | O(r · (a + b)) |
| Error with few examples | small, if the change is simple | smaller than with all weights | large, if the new task has nothing to do with the old one |

## The code

From [addon.py](addon.py):

```python
class Net:
    """40 -> 60 -> 10, with a bend in between. Each of the two tables may get an add-on: A (narrow) times B (narrow)."""

    def __init__(self, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.W = [r.normal(0, 40**-0.5, (40, 60)), r.normal(0, 60**-0.5, (60, 10))]
        self.addon: list[tuple[np.ndarray, np.ndarray]] | None = None

    def tables(self) -> list[np.ndarray]:
        return self.W if self.addon is None else [W + A @ B for W, (A, B) in zip(self.W, self.addon, strict=True)]

    def forward(self, x: np.ndarray) -> np.ndarray:
        U, V = self.tables()
        return np.tanh(x @ U) @ V

    def attach(self, rank: int, seed: int = 0) -> None:
        """B begins with zeros. So at first, the add-on changes nothing at all."""
        r = np.random.default_rng(seed)
        self.addon = [(r.normal(0, W.shape[0] ** -0.5, (W.shape[0], rank)), np.zeros((rank, W.shape[1]))) for W in self.W]

    def melt(self) -> None:
        """Adds the add-on to the large tables for good. After that, it costs no extra time."""
        self.W, self.addon = self.tables(), None

    def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, list[np.ndarray]]:
        """How would the large tables have to change?"""
        U, V = self.tables()
        h = np.tanh(x @ U)
        off = h @ V - y
        d = 2 * off / off.size
        return float((off**2).mean()), [x.T @ (d @ V.T * (1 - h**2)), h.T @ d]
```

```python
def attach(self, rank: int, seed: int = 0) -> None:
    """B begins with zeros. So at first, the add-on changes nothing at all."""
    r = np.random.default_rng(seed)
    self.addon = [(r.normal(0, W.shape[0] ** -0.5, (W.shape[0], rank)), np.zeros((rank, W.shape[1]))) for W in self.W]
```

```python
def melt(self) -> None:
    """Adds the add-on to the large tables for good. After that, it costs no extra time."""
    self.W, self.addon = self.tables(), None
```

```python
def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, list[np.ndarray]]:
    """How would the large tables have to change?"""
    U, V = self.tables()
    h = np.tanh(x @ U)
    off = h @ V - y
    d = 2 * off / off.size
    return float((off**2).mean()), [x.T @ (d @ V.T * (1 - h**2)), h.T @ d]
```

```python
def learn(net: Net, x: np.ndarray, y: np.ndarray, rounds: int = 150, rate: float = 0.01, seed: int = 0) -> list[float]:
    """Without an add-on, the large tables learn. With one, they are frozen, and only A and B learn: the blame is handed on to them."""
    p = net.W if net.addon is None else [t for pair in net.addon for t in pair]
    r, fast, slow, n, history = np.random.default_rng(seed), [np.zeros_like(a) for a in p], [np.zeros_like(a) for a in p], 0, []
    for _ in range(rounds):
        for part in np.array_split(r.permutation(len(x)), max(len(x) // 32, 1)):
            loss, g = net.slopes(x[part], y[part])
            if net.addon is not None:
                g = [s for G, (A, B) in zip(g, net.addon, strict=True) for s in (G @ B.T, A.T @ G)]
            n += 1
            for a, m, v, d in zip(p, fast, slow, g, strict=True):
                m += 0.1 * (d - m)
                v += 0.001 * (d * d - v)
                a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
        history.append(loss)
    return history
```

```python
def changed_teacher(teacher: Net, rank: int, much: float = 0.5, seed: int = 3) -> Net:
    """A new task that is related to the old one: the same tables, plus a change in only a few directions."""
    r, new = np.random.default_rng(seed), Net()
    new.W = [W + much * r.normal(0, W.shape[0] ** -0.5, (W.shape[0], rank)) @ r.normal(0, rank**-0.5, (rank, W.shape[1])) for W in teacher.W]
    return new
```

```python
def error(net: Net, teacher: Net, seed: int = 99) -> float:
    x = rows(1000, seed)
    return float(((net.forward(x) - teacher.forward(x)) ** 2).mean())
```

| File | What is in it |
| --- | --- |
| [addon.py](addon.py) | A small add-on instead of a new model, by hand: the large table stays as it is, and two narrow ones are added. |
| [demo.py](demo.py) | Follows a finished network that is to learn something new, without being rebuilt. |
| [test_addon.py](test_addon.py) | Tests of the add-on. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Starting both narrow tables with chance | Then the finished model is disturbed from the first moment. One of them starts with zeros. |
| Starting both with zeros | Then neither gets a slope, and nothing ever happens |
| Making the add-on as wide as possible | Then it learns every accident again |

## When to use it, and when not

- **Yes:** A finished model, a related task, and few examples
- **No:** If the new task has nothing to do with the old one

## Try it yourself

1. A table is 1,000 by 1,000, and the add-on has width 8. How many numbers does each have?

   <details><summary>Answer</summary>

   1,000,000 and 16,000.

   </details>

2. Why does the add-on change nothing at the beginning?

   <details><summary>Answer</summary>

   One of the two tables is all zeros, and something times zero is zero.

   </details>

3. How do you get the old model back?

   <details><summary>Answer</summary>

   Take the add-on off again.

   </details>

## Sources

- Hu and others, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021.

## The same, written in another way

- [10-low-rank-adaptation-v2](../10-low-rank-adaptation-v2): with the usual library

---

Large language models. [All projects](../../index.md)
