# Long Short-Term Memory

**One important day, and sixty days of chatter. A plain memory forgets it, and a diary with doors does not.**

![three doors, and the network turns the handles](docs/images/a-diary-with-three-doors.svg)

A simple memory is rewritten at every step, and so it soon forgets. The LSTM adds a second memory, a kind of diary, which is only changed if a door is open.

One door decides what is kept, one what is written, and one what is said. For almost twenty years, this was the best way to work with language and speech.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 9 seconds and about 60 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **cell state** | the diary: a memory that is only changed carefully |
| **forget gate** | the keep door: how much of the diary stays |
| **input gate** | the write door: how much of the new is written down |
| **output gate** | the say door: how much of it is said aloud |
| **gate** | a number between 0, closed, and 1, open |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n days, memory m | O(n · m²) | O(n · m²) | O(n · m²): four times as much as the plain one |
| Space for reading | O(m) | O(m) | O(m) |
| What is left after n days, keep door at k | k = 1: everything | k to the power of n | k = 0.5: nothing after a few days |

## The code

From [diary.py](diary.py):

```python
class Diary:
    """An LSTM. The diary c is only changed by the doors: forget something, and add something."""

    def __init__(self, inputs: int = 2, size: int = 8, open_at_first: float = 3.0, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.size = size
        self.W = rng.normal(0, 1 / np.sqrt(inputs + size), (inputs + size, 4 * size))
        self.b = np.concatenate([np.full(size, open_at_first), np.zeros(3 * size)])     # at first, the diary keeps everything
        self.V, self.c = rng.normal(0, 0.3, size), np.zeros(1)

    def read(self, X: np.ndarray) -> np.ndarray:
        """X: examples, days, inputs. Keeps everything that is needed for the way back."""
        n, days, _ = X.shape
        h, c, self.kept = np.zeros((n, self.size)), np.zeros((n, self.size)), []
        for t in range(days):
            x = np.concatenate([X[:, t], h], axis=1)
            keep, write, say, new = np.split(x @ self.W + self.b, 4, axis=1)
            keep, write, say, new = squash(keep), squash(write), squash(say), np.tanh(new)
            old, c = c, keep * c + write * new
            h = say * np.tanh(c)
            self.kept.append((x, keep, write, say, new, old, c))
        self.h = h
        return squash(h @ self.V + self.c)

    def slopes(self, X: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], list[float]]:
        """The blame for the diary walks back through the keep door only. If that is open, nothing gets lost."""
        wrong = (self.read(X) - y) / len(y)
        dW, db = np.zeros_like(self.W), np.zeros_like(self.b)
        dV, dc = self.h.T @ wrong, np.array([wrong.sum()])
        blame_h, blame_c, arrived = wrong[:, None] * self.V, np.zeros_like(self.h), []
        for x, keep, write, say, new, old, c in reversed(self.kept):
            t = np.tanh(c)
            blame_c = blame_c + blame_h * say * (1 - t * t)
            z = np.concatenate([blame_c * old * keep * (1 - keep), blame_c * new * write * (1 - write),
                                blame_h * t * say * (1 - say), blame_c * write * (1 - new * new)], axis=1)
            dW += x.T @ z
            db += z.sum(axis=0)
            arrived.append(float(np.abs(blame_c).sum()))
            blame_h, blame_c = (z @ self.W.T)[:, -self.size :], blame_c * keep
        return [dW, db, dV, dc], arrived[::-1]

    def params(self) -> list[np.ndarray]:
        return [self.W, self.b, self.V, self.c]
```

```python
class Plain:
    """The simple memory for comparison: everything is written anew each day."""

    def __init__(self, inputs: int = 2, size: int = 8, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.size = size
        self.W, self.b = rng.normal(0, 1 / np.sqrt(inputs + size), (inputs + size, size)), np.zeros(size)
        self.V, self.c = rng.normal(0, 0.3, size), np.zeros(1)

    def read(self, X: np.ndarray) -> np.ndarray:
        h, self.kept = np.zeros((len(X), self.size)), []
        for t in range(X.shape[1]):
            x = np.concatenate([X[:, t], h], axis=1)
            h = np.tanh(x @ self.W + self.b)
            self.kept.append((x, h))
        self.h = h
        return squash(h @ self.V + self.c)

    def slopes(self, X: np.ndarray, y: np.ndarray) -> tuple[list[np.ndarray], list[float]]:
        wrong = (self.read(X) - y) / len(y)
        dW, db, blame, arrived = np.zeros_like(self.W), np.zeros_like(self.b), wrong[:, None] * self.V, []
        for x, h in reversed(self.kept):
            arrived.append(float(np.abs(blame).sum()))
            z = blame * (1 - h * h)
            dW += x.T @ z
            db += z.sum(axis=0)
            blame = (z @ self.W.T)[:, -self.size :]
        return [dW, db, self.h.T @ wrong, np.array([wrong.sum()])], arrived[::-1]

    def params(self) -> list[np.ndarray]:
        return [self.W, self.b, self.V, self.c]
```

```python
def learn(net: Diary | Plain, gap: int, steps: int = 400, rate: float = 0.02, seed: int = 0) -> float:
    """Trains with fresh notes in every step (with Adam), and returns the share of right answers on new ones."""
    speed, steep = [np.zeros_like(p) for p in net.params()], [np.zeros_like(p) for p in net.params()]
    for i in range(1, steps + 1):
        g, _ = net.slopes(*notes(32, gap, seed * 100_000 + i))
        size = np.sqrt(sum((v**2).sum() for v in g))
        for p, v, m, s in zip(net.params(), g, speed, steep, strict=True):
            v = v * min(1, 1 / (size + 1e-12))
            m += 0.1 * (v - m)
            s += 0.001 * (v * v - s)
            p -= rate * (m / (1 - 0.9**i)) / (np.sqrt(s / (1 - 0.999**i)) + 1e-8)
    X, y = notes(500, gap, 10**9)
    return float(np.mean((net.read(X) > 0.5) == y))
```

```python
def notes(n: int, gap: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """The first day is important: +1 or -1. Then `gap` days of chatter follow. In the end, somebody asks about the first day.
    Two numbers for each day: what was said, and whether it was important."""
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    X = np.zeros((n, gap + 1, 2))
    X[:, 1:, 0] = rng.choice([-1.0, 1.0], (n, gap))
    X[:, 0, 0], X[:, 0, 1] = 2 * y - 1, 1
    return X, y
```

| File | What is in it |
| --- | --- |
| [diary.py](diary.py) | A memory with doors, by hand: it decides what to forget, what to write down, and what to say. |
| [demo.py](demo.py) | Follows a diary keeper who has to remember one important day through many days of chatter. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_diary.py](test_diary.py) | Tests of the diary, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The keep door starts half open | Then the diary fades from the start, and it never learns. Give it a bias of 1 or more. |
| Mixing up the two memories | The diary is private, and only what passes the say door is seen by others |
| Testing with short gaps only | There, the plain memory is just as good |

## When to use it, and when not

- **Yes:** Long rows of numbers or words, on small machines
- **No:** Very long texts: there, looking back is better

## Try it yourself

1. The keep door is open 90%. How much is left after 7 days?

   <details><summary>Answer</summary>

   0.9⁷ = 48%.

   </details>

2. How many weights has it, with 2 inputs and 8 numbers of memory?

   <details><summary>Answer</summary>

   4 · (10 · 8 + 8) = 352, and 9 more for the answer.

   </details>

3. Why is the new thing pressed with tanh, and the doors with sigmoid?

   <details><summary>Answer</summary>

   A door is between closed and open. A new entry may also be negative.

   </details>

## Sources

- Hochreiter and Schmidhuber, *Long Short-Term Memory*, 1997; Gers, Schmidhuber and Cummins, 2000, for the keep door.

## The same, written in another way

- [05-long-short-term-memory-v2](../05-long-short-term-memory-v2): with the usual library

---

Words and sequences. [All projects](../../index.md)
