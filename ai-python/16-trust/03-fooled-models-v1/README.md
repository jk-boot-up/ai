# Fooled Models

**There is a famous picture of a panda. Somebody changed it by so little that no human being noticed. After that, the model saw an ape in it, and was very sure.**

![a one, and still a one, but not for the model](docs/images/a-one-becomes-a-three.svg)

Models can be fooled with tiny changes that people hardly notice, or not at all. This does not happen by chance, but with exactly the same calculation by which the model has learned.

Here, you do it with small handwritten digits, entirely by hand. And then you teach the model to defend itself.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **adversarial example** | an input that has been changed on purpose so that the model is wrong |
| **gradient** | in which direction, and how strongly, something has to change |
| **fast gradient sign method** | one small step for every dot, each in the worst direction |
| **transferability** | a trick made for one model often works on another one |
| **adversarial training** | practising with fooled examples |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to fool one picture, w weights | O(w) | O(w) | O(w) |
| Time to learn with tricks | about three times as long | the same | the same |
| Space | O(w) | O(w) | O(w) |

The digits have only 8 by 8 dots, so a change of 10% can be seen here if you look closely. In a large photo with many dots, a much smaller one is enough.

## The code

From [panda.py](panda.py):

```python
def digits(n_test: int = 500, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """1,797 handwritten digits of 8 by 8 dots, from 0 for white to 1 for black."""
    d = load_digits()
    order = np.random.default_rng(seed).permutation(len(d.target))
    x, y = d.data[order] / 16, d.target[order]
    return x[n_test:], y[n_test:], x[:n_test], y[:n_test]
```

```python
class Net:
    """A small network with one hidden layer. It can also say in which direction each dot would have to change."""

    def __init__(self, hidden: int = 48, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.a, self.b = rng.normal(0, 0.15, (64, hidden)), rng.normal(0, 0.15, (hidden, 10))
        self.c, self.d = np.zeros(hidden), np.zeros(10)

    def sure(self, x: np.ndarray) -> np.ndarray:
        self.x, self.h = x, np.maximum(0, x @ self.a + self.c)
        return shares(self.h @ self.b + self.d)

    def says(self, x: np.ndarray) -> np.ndarray:
        return self.sure(x).argmax(1)

    def right(self, x: np.ndarray, y: np.ndarray) -> float:
        return float((self.says(x) == y).mean())

    def back(self, y: np.ndarray, p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        out = p.copy()
        out[np.arange(len(y)), y] -= 1
        return out, (out @ self.b.T) * (self.h > 0)

    def towards_wrong(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
        """The same calculation as in learning, but it goes on back to the picture: which way does each dot make the mistake larger?"""
        return self.back(y, self.sure(x))[1] @ self.a.T

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, pace: float = 0.3, handful: int = 64, tricks: float = 0, seed: int = 0) -> Net:
        """With `tricks`, each handful is also shown in its fooled form, with the right label."""
        rng = np.random.default_rng(seed)
        for _ in range(rounds):
            order = rng.permutation(len(x))
            for i in range(0, len(x), handful):
                bx, by = x[order[i:i + handful]], y[order[i:i + handful]]
                if tricks:
                    bx, by = np.vstack([bx, fool(self, bx, by, tricks)]), np.concatenate([by, by])
                out, inner = self.back(by, self.sure(bx))
                n = len(by)
                self.b -= pace * self.h.T @ out / n
                self.d -= pace * out.mean(0)
                self.a -= pace * bx.T @ inner / n
                self.c -= pace * inner.mean(0)
        return self
```

```python
def sure(self, x: np.ndarray) -> np.ndarray:
    self.x, self.h = x, np.maximum(0, x @ self.a + self.c)
    return shares(self.h @ self.b + self.d)
```

```python
def towards_wrong(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """The same calculation as in learning, but it goes on back to the picture: which way does each dot make the mistake larger?"""
    return self.back(y, self.sure(x))[1] @ self.a.T
```

```python
def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, pace: float = 0.3, handful: int = 64, tricks: float = 0, seed: int = 0) -> Net:
    """With `tricks`, each handful is also shown in its fooled form, with the right label."""
    rng = np.random.default_rng(seed)
    for _ in range(rounds):
        order = rng.permutation(len(x))
        for i in range(0, len(x), handful):
            bx, by = x[order[i:i + handful]], y[order[i:i + handful]]
            if tricks:
                bx, by = np.vstack([bx, fool(self, bx, by, tricks)]), np.concatenate([by, by])
            out, inner = self.back(by, self.sure(bx))
            n = len(by)
            self.b -= pace * self.h.T @ out / n
            self.d -= pace * out.mean(0)
            self.a -= pace * bx.T @ inner / n
            self.c -= pace * inner.mean(0)
    return self
```

```python
def fool(net: Net, x: np.ndarray, y: np.ndarray, much: float) -> np.ndarray:
    """Changes every dot by the same small amount, but each one in the worst direction."""
    return np.clip(x + much * np.sign(net.towards_wrong(x, y)), 0, 1)
```

```python
def noise(x: np.ndarray, much: float, seed: int = 0) -> np.ndarray:
    """Changes every dot by the same amount, too, but in a random direction."""
    return np.clip(x + much * np.random.default_rng(seed).choice([-1, 1], x.shape), 0, 1)
```

| File | What is in it |
| --- | --- |
| [panda.py](panda.py) | A picture that looks the same to us, and like something else to a model. Everything by hand, with small handwritten digits. |
| [demo.py](demo.py) | Follows a digit that hardly changes, and becomes something else. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_panda.py](test_panda.py) | Tests of the fooled model. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Testing only with random noise | It is harmless. An attacker does not roll dice. |
| Believing that keeping the model secret is enough | Tricks made for another model often work as well |
| Practising with one trick, and feeling safe | A stronger or a different trick gets through all the same |

## When to use it, and when not

- **Yes:** To test how reliable your own model is, before somebody else does it
- **No:** Never use this on systems that do not belong to you

## Try it yourself

1. Why does random noise do so little harm?

   <details><summary>Answer</summary>

   Half of the dots help, and half of them do harm. It nearly cancels out.

   </details>

2. How many dots are changed, and by how much?

   <details><summary>Answer</summary>

   All 64, each by at most a tenth.

   </details>

3. What does it cost to practise with the tricks?

   <details><summary>Answer</summary>

   More time, and here one percent of the normal digits.

   </details>

## Sources

- Szegedy and others, *Intriguing Properties of Neural Networks*, 2013; Goodfellow and others, *Explaining and Harnessing Adversarial Examples*, 2014; Madry and others, *Towards Deep Learning Models Resistant to Adversarial Attacks*, 2017.

## The same, written in another way

- 03-fooled-models-v2: with the usual library, not written yet

---

Trust and safety. [All projects](../../index.md)
