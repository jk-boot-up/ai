# Convolutional Network

**A digit may stand anywhere on the sheet. One network gets confused, and another does not care.**

![a digit may be anywhere](docs/images/digits-that-wander.svg)

An ordinary network can read digits, as long as they are always in the same place. If they move, it has to learn each of them again at every place.

A network with windows does not have this problem, because the same window looks everywhere. Here it is built by hand, layer by layer, with the blame on its way back.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 250 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **convolutional network** | learned windows, then smaller, and a decision at the end |
| **feature** | something that a window has learned to find, such as an edge or a curve |
| **weight sharing** | the same weights are used at every place |
| **max pooling** | only the strongest answer of each small square goes on |
| **overfitting** | learning by heart |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a layer, n places, a to b windows of k | O(n · a · b · k) | the same | the same |
| Weights of a layer | O(a · b · k) | independent of the photo | the ordinary layer: O(n²) |
| Examples needed | few, if things move | more | without windows: every place has to be learned |

## The code

From [network.py](network.py):

```python
class Windows:
    """Many small windows. The same few weights are used at every place."""

    def __init__(self, inputs: int, windows: int, size: int, rng: np.random.Generator) -> None:
        self.W = rng.normal(0, np.sqrt(2 / (inputs * size * size)), (windows, inputs, size, size))
        self.b = np.zeros(windows)
        self.size = size

    def forward(self, x: np.ndarray) -> np.ndarray:
        """x: examples, inputs, rows, columns."""
        self.shape = x.shape
        self.places = sliding_window_view(x, (self.size, self.size), axis=(2, 3))
        return np.einsum("nirchw,kihw->nkrc", self.places, self.W, optimize=True) + self.b[:, None, None]

    def backward(self, blame: np.ndarray) -> np.ndarray:
        """Every place where a window was used adds to its slopes, and gets its share of the blame."""
        self.dW = np.einsum("nirchw,nkrc->kihw", self.places, blame, optimize=True)
        self.db = blame.sum(axis=(0, 2, 3))
        back = np.zeros(self.shape)
        rows, cols = blame.shape[2:]
        for h in range(self.size):
            for w in range(self.size):
                back[:, :, h : h + rows, w : w + cols] += np.einsum("nkrc,ki->nirc", blame, self.W[:, :, h, w], optimize=True)
        return back
```

```python
class Strongest:
    """Of each little square, only the largest number goes on, and only it gets the blame."""

    def forward(self, x: np.ndarray) -> np.ndarray:
        n, k, h, w = x.shape
        self.shape = x.shape
        squares = x[:, :, : h // 2 * 2, : w // 2 * 2].reshape(n, k, h // 2, 2, w // 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, k, h // 2, w // 2, 4)
        self.which = squares.argmax(axis=4)
        return squares.max(axis=4)

    def backward(self, blame: np.ndarray) -> np.ndarray:
        n, k, h, w = blame.shape
        squares = (np.arange(4) == self.which[..., None]) * blame[..., None]
        back = np.zeros(self.shape)
        back[:, :, : h * 2, : w * 2] = squares.reshape(n, k, h, w, 2, 2).transpose(0, 1, 2, 4, 3, 5).reshape(n, k, h * 2, w * 2)
        return back
```

```python
class Bend:
    def forward(self, x: np.ndarray) -> np.ndarray:
        self.on = x > 0
        return x * self.on

    def backward(self, blame: np.ndarray) -> np.ndarray:
        return blame * self.on
```

```python
class Full:
    """The ordinary layer: everything with everything."""

    def __init__(self, inputs: int, outputs: int, rng: np.random.Generator) -> None:
        self.W, self.b = rng.normal(0, np.sqrt(2 / inputs), (inputs, outputs)), np.zeros(outputs)

    def forward(self, x: np.ndarray) -> np.ndarray:
        self.shape, self.x = x.shape, x.reshape(len(x), -1)
        return self.x @ self.W + self.b

    def backward(self, blame: np.ndarray) -> np.ndarray:
        self.dW, self.db = self.x.T @ blame, blame.sum(axis=0)
        return (blame @ self.W.T).reshape(self.shape)
```

```python
class Net:
    def __init__(self, layers: list) -> None:
        self.layers = layers
        self.speed = {}

    def weights(self) -> int:
        return sum(la.W.size + la.b.size for la in self.layers if hasattr(la, "W"))

    def forward(self, x: np.ndarray) -> np.ndarray:
        x = x[:, None]
        for la in self.layers:
            x = la.forward(x)
        e = np.exp(x - x.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True)

    def backward(self, x: np.ndarray, y: np.ndarray) -> float:
        p = self.forward(x)
        blame = (p - np.eye(10)[y]) / len(y)
        for la in reversed(self.layers):
            blame = la.backward(blame)
        return float(-np.log(p[np.arange(len(y)), y] + 1e-12).mean())

    def fit(self, X: np.ndarray, y: np.ndarray, rounds: int = 20, rate: float = 0.05, seed: int = 0) -> list[float]:
        """Handfuls of 32, and steps like a rolling ball."""
        rng, history = np.random.default_rng(seed), []
        for _ in range(rounds):
            total = []
            for part in np.array_split(rng.permutation(len(y)), len(y) // 32):
                total.append(self.backward(X[part], y[part]))
                for i, la in enumerate(self.layers):
                    for name in ("W", "b") if hasattr(la, "W") else ():
                        self.speed[i, name] = 0.9 * self.speed.get((i, name), 0) + getattr(la, "d" + name)
                        setattr(la, name, getattr(la, name) - rate * self.speed[i, name])
            history.append(float(np.mean(total)))
        return history

    def right(self, X: np.ndarray, y: np.ndarray) -> float:
        return float(np.mean(self.forward(X).argmax(axis=1) == y))
```

| File | What is in it |
| --- | --- |
| [network.py](network.py) | A convolutional network by hand: windows that are learned, the strongest answers, and then a decision. |
| [demo.py](demo.py) | Follows two readers of digits. One learns windows, and the other looks at every point by itself. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_network.py](test_network.py) | Tests of each layer, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting on the way back that a window was used in many places | Add up the blame of all places |
| In the pooling, giving blame to all four | Only the strongest gets some, for only it was heard |
| Judging by the known digits | Both know those by heart. Look at the new ones. |

## When to use it, and when not

- **Yes:** Photos in which things may be anywhere
- **No:** Writing it by hand for real work: the library is a hundred times faster

## Try it yourself

1. A window layer has 16 windows of 3 by 3 on a grey photo. How many weights are there?

   <details><summary>Answer</summary>

   16·9 + 16 = 160.

   </details>

2. Why does the ordinary network know 99% of the old digits, but only 68% of the new ones?

   <details><summary>Answer</summary>

   It has learned which points are dark together, and not what a digit looks like.

   </details>

3. What is the size after a 14 by 14 sheet has passed a window of 3 and a pooling?

   <details><summary>Answer</summary>

   12 by 12, and then 6 by 6.

   </details>

## Sources

- LeCun and others, *Gradient-Based Learning Applied to Document Recognition*, 1998.
- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [02-convolutional-network-v2](../02-convolutional-network-v2): with the usual library

---

Seeing. [All projects](../../index.md)
