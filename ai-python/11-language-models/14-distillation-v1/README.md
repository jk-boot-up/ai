# Distillation

**A good teacher does not only say, this is an eight. They say, it is an eight, but it looks almost like a four.**

![put together from small remarks](docs/images/a-digit-that-it-has-never-seen.svg)

A large network is good, but slow and heavy. A small one is quick, but it learns less well. Can the large one teach the small one something?

It can, and in a surprising way. The pupil does not learn from right answers, but from the doubts of the teacher. There is so much in these that the pupil even recognises a digit that it has never seen. Here, you calculate that by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **distillation** | a small network learns from a large one |
| **soft labels** | the shares that the teacher gives to all the answers |
| **temperature** | warmth: makes small shares visible |
| **dark knowledge** | what is hidden in the small shares |
| **compression** | making a model smaller |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer, w weights | O(w of the pupil) | O(w of the pupil) | O(w of the pupil) |
| Time to learn, s steps | O(s · (teacher + pupil)) | the same | the same |
| Quality of the pupil | almost like the teacher | a few percent worse | far worse, if it is too small |

## The code

From [pupil.py](pupil.py):

```python
class Net:
    """64 dots -> some neurons -> 10 digits."""

    def __init__(self, neurons: int, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.p = [r.normal(0, 1 / 8, (64, neurons)), np.zeros(neurons), r.normal(0, neurons**-0.5, (neurons, 10)), np.zeros(10)]

    def forward(self, x: np.ndarray) -> np.ndarray:
        U, a, V, b = self.p
        self.h = np.maximum(0, x @ U + a)
        return self.h @ V + b

    def size(self) -> int:
        return sum(a.size for a in self.p)
```

```python
def softmax(z: np.ndarray, warmth: float = 1.0) -> np.ndarray:
    """The warmer, the more evenly the shares are spread, and the better you can see the small ones."""
    e = np.exp((z - z.max(1, keepdims=True)) / warmth)
    return e / e.sum(1, keepdims=True)
```

```python
def slopes(net: Net, x: np.ndarray, want: np.ndarray, warmth: float) -> tuple[float, list[np.ndarray]]:
    """`want` are shares for all ten digits: 100% for one of them (hard), or what the teacher thinks (soft)."""
    p = softmax(net.forward(x), warmth)
    d = (p - want) / warmth / len(x) * warmth**2                 # the last factor makes up for the weaker slopes of warm shares
    back = d @ net.p[2].T * (net.h > 0)
    return float(-(want * np.log(p + 1e-12)).sum(1).mean()), [x.T @ back, back.sum(0), net.h.T @ d, d.sum(0)]
```

```python
def learn(net: Net, x: np.ndarray, want: np.ndarray, warmth: float = 1.0, steps: int = 1500, rate: float = 0.003, seed: int = 0) -> Net:
    r = np.random.default_rng(seed)
    fast, slow = [np.zeros_like(a) for a in net.p], [np.zeros_like(a) for a in net.p]
    for n in range(1, steps + 1):
        i = r.integers(0, len(x), 32)
        for a, m, v, g in zip(net.p, fast, slow, slopes(net, x[i], want[i], warmth)[1], strict=True):
            m += 0.1 * (g - m)
            v += 0.001 * (g * g - v)
            a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
    return net
```

```python
def hard(y: np.ndarray) -> np.ndarray:
    return np.eye(10)[y]
```

```python
def right(net: Net, x: np.ndarray, y: np.ndarray) -> float:
    return float((net.forward(x).argmax(1) == y).mean())
```

| File | What is in it |
| --- | --- |
| [pupil.py](pupil.py) | A big teacher and a small pupil, by hand: the pupil does not learn right and wrong, but how sure the teacher is. |
| [demo.py](demo.py) | Follows a small pupil who learns from a big teacher to read digits. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pupil.py](test_pupil.py) | Tests of teacher and pupil. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking the shares without any warmth | A sure teacher says 100% and nothing else. Then the doubts are invisible. |
| A pupil that is much too small | Even the best teacher cannot help then |
| A bad teacher | Its mistakes are learned as well |

## When to use it, and when not

- **Yes:** If a model is to run on a telephone, or has to answer very quickly
- **No:** If the licence of the teacher does not allow it: many do forbid it

## Try it yourself

1. The teacher gives 61% to 8 and 38% to 4. What does a plain answer say?

   <details><summary>Answer</summary>

   Only: 8. The similarity to the 4 is lost.

   </details>

2. The teacher has 19,210 weights, and the pupil 910. How many times smaller is that?

   <details><summary>Answer</summary>

   About 21 times.

   </details>

3. How can it recognise a 3 that it has never seen?

   <details><summary>Answer</summary>

   With many other digits, the teacher said: this looks a little like a 3.

   </details>

## Sources

- Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015. The digits come with scikit-learn.

## The same, written in another way

- [14-distillation-v2](../14-distillation-v2): with the usual library

---

Large language models. [All projects](../../index.md)
