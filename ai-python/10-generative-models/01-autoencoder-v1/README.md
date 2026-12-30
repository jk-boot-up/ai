# Autoencoder

**A picture has to go through a narrow door, and come out again on the other side. What is the most important thing about it?**

![nobody has to write any answers](docs/images/the-goal-is-the-picture-itself.svg)

Up to now, our networks have recognised things. From here on, they create them. The first step is to understand what makes a picture what it is.

For that, we force a network to describe a digit with only eight numbers, and to paint it again from those. Nobody needs to give any answers: the goal is the picture itself.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 170 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **autoencoder** | packs something, and unpacks it again |
| **encoder** | the first half: packs |
| **decoder** | the second half: unpacks |
| **latent code** | the few numbers in between |
| **bottleneck** | the narrow door |
| **reconstruction error** | how far the unpacked picture is from the original |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, p points, inner size h, door k | O(p · h + h · k) | the same | the same |
| Space for a packed picture | O(k) | O(k) | O(k) |
| Error | small, for what it knows | grows with a narrower door | huge, for strange things |

## The code

From [door.py](door.py):

```python
class Squeezer:
    """64 -> 48 -> door -> 48 -> 64. The first half packs, and the second half unpacks."""

    def __init__(self, door: int, inner: int = 48, seed: int = 0) -> None:
        r, sizes = np.random.default_rng(seed), [64, inner, door, inner, 64]
        self.W = [r.normal(0, np.sqrt(1 / a), (a, b)) for a, b in zip(sizes, sizes[1:], strict=False)]
        self.b = [np.zeros(b) for b in sizes[1:]]

    def layers(self, x: np.ndarray) -> list[np.ndarray]:
        """What comes out after each of the four layers. The door and the last one are left as they are, the others get a soft bend."""
        out = [x]
        for i, (W, b) in enumerate(zip(self.W, self.b, strict=True)):
            z = out[-1] @ W + b
            out.append(np.tanh(z) if i in (0, 2) else z)
        return out

    def pack(self, x: np.ndarray) -> np.ndarray:
        return self.layers(x)[2]

    def unpack(self, code: np.ndarray) -> np.ndarray:
        return np.tanh(code @ self.W[2] + self.b[2]) @ self.W[3] + self.b[3]

    def both(self, x: np.ndarray) -> np.ndarray:
        return self.layers(x)[-1]

    def slopes(self, x: np.ndarray) -> tuple[float, list[np.ndarray]]:
        """The goal is the picture itself. How far off is it, and how must each weight change?"""
        out = self.layers(x)
        off = out[-1] - x
        d, gW, gb = 2 * off / off.size, [], []
        for i in reversed(range(4)):
            if i in (0, 2):
                d = d * (1 - out[i + 1] ** 2)
            gW.append(out[i].T @ d)
            gb.append(d.sum(0))
            d = d @ self.W[i].T
        return float((off**2).mean()), gW[::-1] + gb[::-1]
```

```python
def pack(self, x: np.ndarray) -> np.ndarray:
    return self.layers(x)[2]
```

```python
def unpack(self, code: np.ndarray) -> np.ndarray:
    return np.tanh(code @ self.W[2] + self.b[2]) @ self.W[3] + self.b[3]
```

```python
def slopes(self, x: np.ndarray) -> tuple[float, list[np.ndarray]]:
    """The goal is the picture itself. How far off is it, and how must each weight change?"""
    out = self.layers(x)
    off = out[-1] - x
    d, gW, gb = 2 * off / off.size, [], []
    for i in reversed(range(4)):
        if i in (0, 2):
            d = d * (1 - out[i + 1] ** 2)
        gW.append(out[i].T @ d)
        gb.append(d.sum(0))
        d = d @ self.W[i].T
    return float((off**2).mean()), gW[::-1] + gb[::-1]
```

```python
def learn(s: Squeezer, x: np.ndarray, rounds: int = 60, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, p, history = np.random.default_rng(seed), s.W + s.b, []
    fast, slow, n = [np.zeros_like(a) for a in p], [np.zeros_like(a) for a in p], 0
    for _ in range(rounds):
        losses = []
        for part in np.array_split(r.permutation(len(x)), len(x) // 50):
            loss, g = s.slopes(x[part])
            n += 1
            for a, m, v, d in zip(p, fast, slow, g, strict=True):
                m += 0.1 * (d - m)
                v += 0.001 * (d * d - v)
                a -= rate * (m / (1 - 0.9**n)) / (np.sqrt(v / (1 - 0.999**n)) + 1e-8)
            losses.append(loss)
        history.append(float(np.mean(losses)))
    return history
```

```python
def off(s: Squeezer, x: np.ndarray) -> np.ndarray:
    """How far each picture is off after going through the door: the average error of a point, 0 to 1."""
    return np.sqrt(((s.both(x) - x) ** 2).mean(axis=1))
```

| File | What is in it |
| --- | --- |
| [door.py](door.py) | Squeezes digits through a narrow door, by hand: 64 numbers become a few, and then 64 again. |
| [demo.py](demo.py) | Follows handwritten digits through a door that is only a few numbers wide. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_door.py](test_door.py) | Tests of the squeezer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A door as wide as the picture | Then it can simply let everything through, and learns nothing |
| Using it like a zip program | It only works for things like those in the training, and it loses details |
| Testing with the training pictures | Then you do not notice whether it has learned them by heart |

## When to use it, and when not

- **Yes:** Finding faults and unusual things
- **Yes:** Making data smaller before going on with them
- **Yes:** As the first stage of large picture models
- **No:** If every detail has to be kept

## Try it yourself

1. A digit has 64 points, and 8 numbers go through the door. How many times smaller is that?

   <details><summary>Answer</summary>

   8 times.

   </details>

2. Why does the noise come out so badly?

   <details><summary>Answer</summary>

   It never learned to describe noise. There is nothing in it that one could sum up.

   </details>

3. What does the network give if the door is closed (0 numbers)?

   <details><summary>Answer</summary>

   Always the same picture: the average of all digits.

   </details>

## Sources

- Rumelhart, Hinton and Williams, 1986; Hinton and Salakhutdinov, *Reducing the Dimensionality of Data with Neural Networks*, 2006. The digits come with scikit-learn.

## The same, written in another way

- [01-autoencoder-v2](../01-autoencoder-v2): with the usual library

---

Making pictures. [All projects](../../index.md)
