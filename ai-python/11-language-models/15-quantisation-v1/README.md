# Quantisation

**Does a weight have to be stored with eight decimal places? If you round it, a model fits into a quarter of the memory.**

![an eighth of the memory, and just as good](docs/images/does-the-model-notice.svg)

Every weight in a model is a number with many decimal places, and takes up 32 bits. With billions of weights, this fills any memory.

But does it have to be so exact? If you round the numbers to a few fixed steps, the model becomes four or even eight times smaller, and hardly makes any more mistakes. Here, you build the ladder with its rungs by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **quantisation** | rounding to a few fixed steps |
| **bit** | the smallest piece of memory: yes or no |
| **scale** | how far apart the rungs are |
| **per-channel quantisation** | every row gets a ladder of its own |
| **integer arithmetic** | calculating with whole numbers only |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to round n weights | O(n) | O(n) | O(n) |
| Memory for n weights with b bits | O(n · b) | O(n · b) | O(n · b) |
| Error for each weight | none, if it is exactly on a rung | a quarter of a step | half a step |

## The code

From [small.py](small.py):

```python
def ladder(w: np.ndarray, bits: int, each_row: bool = True) -> tuple[np.ndarray, np.ndarray]:
    """Rounds each number to the nearest rung. With 8 bits, the rungs are -127 to 127. Returns the rungs, and how far apart they are."""
    top = 2 ** (bits - 1) - 1
    largest = np.abs(w).max(axis=1, keepdims=True) if each_row else np.abs(w).max().reshape(1, 1)
    step = np.maximum(largest, 1e-12) / top
    return np.clip(np.round(w / step), -top, top).astype(np.int8), step
```

```python
def back(rungs: np.ndarray, step: np.ndarray) -> np.ndarray:
    return rungs * step
```

```python
def pack(rungs: np.ndarray) -> np.ndarray:
    """Two numbers with 4 bits each fit into one byte."""
    flat = (rungs.ravel() + 8).astype(np.uint8)
    flat = np.append(flat, np.uint8(0)) if len(flat) % 2 else flat
    return flat[::2] << 4 | flat[1::2]
```

```python
def unpack(packed: np.ndarray, shape: tuple[int, ...]) -> np.ndarray:
    both = np.stack([packed >> 4, packed & 15], 1).ravel().astype(np.int8) - 8
    return both[: int(np.prod(shape))].reshape(shape)
```

```python
def multiply(x: np.ndarray, rungs: np.ndarray, step: np.ndarray) -> np.ndarray:
    """x @ w, but calculated with whole numbers only. Only at the very end, the size of the steps is taken into account.
    `rungs` belongs to the table lying on its side: each row is one of the results."""
    xi, xs = ladder(x, 8)
    return (xi.astype(np.int32) @ rungs.T.astype(np.int32)) * xs * step.T
```

```python
class Reader:
    """A network for handwritten digits: 64 -> 128 -> 10, already trained."""

    def __init__(self, seed: int = 0) -> None:
        d = load_digits()
        r = np.random.default_rng(seed)
        order = r.permutation(len(d.data))
        x, y = d.data[order] / 16, d.target[order]
        self.exam = x[1300:], y[1300:]
        self.U, self.V = r.normal(0, 0.12, (64, 128)), r.normal(0, 0.09, (128, 10))
        for n in range(1200):
            i = r.integers(0, 1300, 64)
            h = np.maximum(0, x[i] @ self.U)
            z = h @ self.V
            p = np.exp(z - z.max(1, keepdims=True))
            d_ = (p / p.sum(1, keepdims=True) - np.eye(10)[y[i]]) / 64
            self.U, self.V = self.U - 0.5 * (1 - n / 1300) * x[i].T @ (d_ @ self.V.T * (h > 0)), self.V - 0.5 * (1 - n / 1300) * h.T @ d_

    def right(self, U: np.ndarray | None = None, V: np.ndarray | None = None) -> float:
        x, y = self.exam
        said = (np.maximum(0, x @ (self.U if U is None else U)) @ (self.V if V is None else V)).argmax(1)
        return float((said == y).mean())

    def coarse(self, bits: int, each_row: bool = True) -> float:
        """The mark in the exam, if both tables have only so many bits."""
        return self.right(back(*ladder(self.U.T, bits, each_row)).T, back(*ladder(self.V.T, bits, each_row)).T)

    def whole_numbers(self) -> float:
        x, y = self.exam
        h = np.maximum(0, multiply(x, *ladder(self.U.T, 8)))
        return float((multiply(h, *ladder(self.V.T, 8)).argmax(1) == y).mean())
```

```python
def memory(numbers: int, bits: int) -> int:
    """In bytes."""
    return numbers * bits // 8
```

| File | What is in it |
| --- | --- |
| [small.py](small.py) | The same model in a quarter of the memory, by hand: exact numbers become a few steps on a ladder. |
| [demo.py](demo.py) | Follows exact numbers onto a ladder with fewer and fewer rungs. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_small.py](test_small.py) | Tests of the ladder. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| One ladder for everything | A single very large number pushes all the others down to zero |
| Too few rungs | From about three bits on, it becomes risky |
| Trusting without testing | Always let the smaller model take the exam again |

## When to use it, and when not

- **Yes:** If a finished model does not fit into memory, or is too slow
- **No:** During the training itself: the tiny steps there would be rounded away

## Try it yourself

1. How many rungs does a ladder with 4 bits have, from -7 to 7?

   <details><summary>Answer</summary>

   15.

   </details>

2. The largest number is 1.20, and there are 7 rungs on each side. How far apart are they?

   <details><summary>Answer</summary>

   1.20 / 7 = 0.171.

   </details>

3. A model has 7 billion weights. How much memory does it need with 4 bits?

   <details><summary>Answer</summary>

   3.5 GB.

   </details>

## Sources

- Jacob and others, *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*, 2018. The digits come with scikit-learn.

## The same, written in another way

- [15-quantisation-v2](../15-quantisation-v2): with the usual library

---

Large language models. [All projects](../../index.md)
