# Looking Inside

**A network is not a locked safe. You can open it, and ask a single unit: when do you call, what do you look at, and what would happen without you?**

![it calls for the three, but the eight needs it](docs/images/switch-it-off.svg)

We know every number in a network, and still, we often do not know why it does something. But we can examine it, as a doctor examines a patient.

Here, you open a small network that reads handwritten digits. You look for a unit with a clear task, draw what it looks at, switch it off, and turn a knob until a one becomes a seven.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **interpretability** | finding out how a model works inside |
| **neuron** | a single unit that calls more or less loudly |
| **ablation** | switching something off, and seeing what is missing |
| **probe** | checking whether something can be read off the units |
| **steering** | pushing the units in one direction, and so changing the answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to ask u units about n pictures | O(n · u) | the same | the same |
| Time to switch each unit off once | O(u · n · w) | O(u · n · w) | O(u · n · w) |
| Space | O(n · u) | O(n · u) | O(n · u) |

In a network with 24 units, you can look at each one. Large models have millions, and most units there take part in many things at once. That is why people look for directions in place of single units.

## The code

From [inside.py](inside.py):

```python
class Net:
    """64 dots, 24 units in the middle, and 10 answers. The units can be looked at, and switched off."""

    def __init__(self, units: int = 24, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.a, self.b = rng.normal(0, 0.15, (64, units)), rng.normal(0, 0.15, (units, 10))
        self.c, self.d = np.zeros(units), np.zeros(10)

    def units(self, x: np.ndarray) -> np.ndarray:
        """How loudly does each unit call for each picture?"""
        return np.maximum(0, x @ self.a + self.c)

    def points(self, x: np.ndarray, off: list[int] = ()) -> np.ndarray:
        h = self.units(x)
        h[:, list(off)] = 0
        return h @ self.b + self.d

    def right(self, x: np.ndarray, y: np.ndarray, off: list[int] = ()) -> float:
        return float((self.points(x, off).argmax(1) == y).mean())

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 80, pace: float = 0.3, handful: int = 64, seed: int = 0, calm: float = 1e-3) -> Net:
        rng = np.random.default_rng(seed)
        for _ in range(rounds):
            order = rng.permutation(len(x))
            for i in range(0, len(x), handful):
                bx, by = x[order[i:i + handful]], y[order[i:i + handful]]
                h = self.units(bx)
                z = h @ self.b + self.d
                p = np.exp(z - z.max(1, keepdims=True))
                p /= p.sum(1, keepdims=True)
                p[np.arange(len(by)), by] -= 1
                inner = (p @ self.b.T) * (h > 0)
                self.b -= pace * (h.T @ p / len(by) + calm * self.b)
                self.a -= pace * (bx.T @ inner / len(by) + calm * self.a)
                self.d -= pace * p.mean(0)
                self.c -= pace * inner.mean(0)
        return self
```

```python
def units(self, x: np.ndarray) -> np.ndarray:
    """How loudly does each unit call for each picture?"""
    return np.maximum(0, x @ self.a + self.c)
```

```python
def points(self, x: np.ndarray, off: list[int] = ()) -> np.ndarray:
    h = self.units(x)
    h[:, list(off)] = 0
    return h @ self.b + self.d
```

```python
def loudest(net: Net, x: np.ndarray, unit: int, n: int = 50) -> np.ndarray:
    """The pictures for which a unit calls the loudest."""
    return np.argsort(-net.units(x)[:, unit], kind="stable")[:n]
```

```python
def specialist(net: Net, x: np.ndarray, y: np.ndarray) -> tuple[int, int, float]:
    """The unit that is most devoted to a single digit: which one, which digit, and how many of its 50 loudest pictures show it."""
    best = []
    for u in range(net.a.shape[1]):
        count = np.bincount(y[loudest(net, x, u)], minlength=10)
        best.append((count.max() / 50, u, int(count.argmax())))
    share, unit, digit = max(best)
    return unit, digit, float(share)
```

```python
def hidden_share(net: Net, x: np.ndarray, y: np.ndarray, unit: int) -> dict[int, float]:
    """For each digit, how much is lost if this unit is switched off?"""
    before, after = net.points(x).argmax(1), net.points(x, [unit]).argmax(1)
    return {d: float((before[y == d] == d).mean() - (after[y == d] == d).mean()) for d in range(10)}
```

```python
def probe(h: np.ndarray, answer: np.ndarray, new: np.ndarray, truth: np.ndarray, calm: float = 1.0) -> float:
    """Can something be read off the units that nobody asked for? A straight line is fitted, and tried on new pictures."""
    a = np.column_stack([h, np.ones(len(h))])
    w = np.linalg.solve(a.T @ a + calm * np.eye(a.shape[1]), a.T @ (answer * 2.0 - 1))
    return float(((np.column_stack([new, np.ones(len(new))]) @ w > 0) == truth).mean())
```

```python
def push(net: Net, x: np.ndarray, towards: int, away: int, much: float) -> np.ndarray:
    """Adds a direction to the units, from one digit to another one, and lets the network go on calculating."""
    way = net.b[:, towards] - net.b[:, away]
    return (np.maximum(0, net.units(x) + much * way / np.linalg.norm(way)) @ net.b + net.d).argmax(1)
```

```python
def draw(dots: np.ndarray) -> list[str]:
    """Eight rows of signs: # for what a unit likes, - for what it does not like."""
    top = np.abs(dots).max()
    return ["".join("#" if v > 0.4 * top else "-" if v < -0.4 * top else "." for v in row) for row in dots.reshape(8, 8)]
```

| File | What is in it |
| --- | --- |
| [inside.py](inside.py) | What a single unit has learned: looking into a small network for handwritten digits. |
| [demo.py](demo.py) | Opens a network, and asks a single unit what it is there for. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_inside.py](test_inside.py) | Tests of the look inside. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving a unit a name after three pictures | Look at many, and also at those for which it stays silent |
| Believing that what can be read off is also used | It may be there, without the network doing anything with it. Only switching off or pushing shows that. |
| Forgetting to compare | Much can already be read off a network that has learned nothing at all |

## When to use it, and when not

- **Yes:** For finding mistakes, for safety, and out of curiosity
- **No:** If you only want to know whether a model is good: then an exam is enough

## Try it yourself

1. Of the 50 loudest pictures of a unit, 49 show a three. How many percent is that?

   <details><summary>Answer</summary>

   98.

   </details>

2. Why is the comparison with an untrained network so important?

   <details><summary>Answer</summary>

   It shows how much was already contained in the pictures themselves.

   </details>

3. Why does the eight suffer if a unit for the three is switched off?

   <details><summary>Answer</summary>

   Both share the same curves on the right. The unit helps with both.

   </details>

## Sources

- Alain and Bengio, *Understanding Intermediate Layers Using Linear Classifier Probes*, 2016; Olah and others, *Zoom In: An Introduction to Circuits*, 2020.

## The same, written in another way

- 06-looking-inside-v2: with the usual library, not written yet

---

Trust and safety. [All projects](../../index.md)
