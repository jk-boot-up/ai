# Transformer Block

**Look around, think it over, tidy up, and never throw the old away. One brick, stacked again and again.**

![a meeting, and then quiet work](docs/images/first-look-around.svg)

All large language models are towers built from the same brick. If you understand one of them, you understand them all.

There are only four parts in it: looking, thinking, tidying up and a shortcut. Here, all of them are calculated by hand, also on the way back, and compared with a library.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **block** | the brick: one round of looking and thinking |
| **feed-forward network** | the thinking: each word for itself |
| **layer norm** | tidying up: all numbers get a common size |
| **residual connection** | the shortcut: the old stays, and something is added |
| **pre-norm** | tidy up before each part, and not after it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n² · d + n · d²) | O(n² · d + n · d²) | O(n² · d + n · d²) |
| Space | O(n · d) | O(n² + n · d) | O(n² + n · d) |
| Weights | about 12 · d² | about 12 · d² | about 12 · d² |

## The code

From [block.py](block.py):

```python
def norm(x: np.ndarray, gain: np.ndarray, shift: np.ndarray) -> tuple[np.ndarray, tuple]:
    """Brings the numbers of each word to a common size: average 0, spread 1. Then they may be stretched and moved again."""
    m, s = x.mean(-1, keepdims=True), np.sqrt(x.var(-1, keepdims=True) + 1e-5)
    z = (x - m) / s
    return z * gain + shift, (z, s, gain)
```

```python
class Block:
    """The brick: first look around, then think it over. Each of them only adds something to what was there before."""

    def __init__(self, size: int, heads: int, rng: np.random.Generator, shortcut: bool = True, tidy: bool = True) -> None:
        self.size, self.heads, self.shortcut, self.tidy = size, heads, shortcut, tidy
        few = 1 / np.sqrt(size)
        self.p = {k: rng.normal(0, few, (size, size)) for k in "QKVO"}
        self.p |= {"W1": rng.normal(0, few, (size, 4 * size)), "c1": np.zeros(4 * size), "W2": rng.normal(0, few / 2, (4 * size, size)), "c2": np.zeros(size)}
        self.p |= {"g1": np.ones(size), "b1": np.zeros(size), "g2": np.ones(size), "b2": np.zeros(size)}

    def look(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        """Every word looks at itself and at all words before it, with several heads."""
        n, t, _ = x.shape
        q, k, v = ((x @ self.p[a]).reshape(n, t, self.heads, -1).transpose(0, 2, 1, 3) for a in "QKV")
        points = q @ k.transpose(0, 1, 3, 2) / np.sqrt(q.shape[-1])
        points = np.where(np.tri(t, dtype=bool), points, -np.inf)
        e = np.exp(points - points.max(-1, keepdims=True))
        shares = e / e.sum(-1, keepdims=True)
        seen = (shares @ v).transpose(0, 2, 1, 3).reshape(n, t, -1)
        return seen @ self.p["O"], (x, q, k, v, shares, seen)

    def look_back(self, d: np.ndarray, kept: tuple, g: dict[str, np.ndarray]) -> np.ndarray:
        x, q, k, v, shares, seen = kept
        n, t, size = x.shape
        g["O"] = np.einsum("nti,ntj->ij", seen, d)
        dseen = (d @ self.p["O"].T).reshape(n, t, self.heads, -1).transpose(0, 2, 1, 3)
        ds = dseen @ v.transpose(0, 1, 3, 2)
        dpoints = shares * (ds - (ds * shares).sum(-1, keepdims=True)) / np.sqrt(q.shape[-1])
        out = np.zeros_like(x)
        for a, part in (("Q", dpoints @ k), ("K", dpoints.transpose(0, 1, 3, 2) @ q), ("V", shares.transpose(0, 1, 3, 2) @ dseen)):
            flat = part.transpose(0, 2, 1, 3).reshape(n, t, size)
            g[a] = np.einsum("nti,ntj->ij", x, flat)
            out += flat @ self.p[a].T
        return out

    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        p = self.p
        z1, k1 = norm(x, p["g1"], p["b1"]) if self.tidy else (x, None)
        seen, k2 = self.look(z1)
        a = x * self.shortcut + seen
        z2, k3 = norm(a, p["g2"], p["b2"]) if self.tidy else (a, None)
        h = np.maximum(z2 @ p["W1"] + p["c1"], 0)
        return a * self.shortcut + h @ p["W2"] + p["c2"], (k1, k2, k3, z2, h)

    def backward(self, d: np.ndarray, kept: tuple) -> tuple[np.ndarray, dict[str, np.ndarray]]:
        """The blame goes back the same way, and also over the shortcut."""
        k1, k2, k3, z2, h = kept
        g: dict[str, np.ndarray] = {"W2": np.einsum("nti,ntj->ij", h, d), "c2": d.sum((0, 1))}
        dh = (d @ self.p["W2"].T) * (h > 0)
        g["W1"], g["c1"] = np.einsum("nti,ntj->ij", z2, dh), dh.sum((0, 1))
        dz = dh @ self.p["W1"].T
        if self.tidy:
            dz, g["g2"], g["b2"] = norm_back(dz, k3)
        da = d * self.shortcut + dz
        dz = self.look_back(da, k2, g)
        if self.tidy:
            dz, g["g1"], g["b1"] = norm_back(dz, k1)
        return da * self.shortcut + dz, g
```

```python
def look(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
    """Every word looks at itself and at all words before it, with several heads."""
    n, t, _ = x.shape
    q, k, v = ((x @ self.p[a]).reshape(n, t, self.heads, -1).transpose(0, 2, 1, 3) for a in "QKV")
    points = q @ k.transpose(0, 1, 3, 2) / np.sqrt(q.shape[-1])
    points = np.where(np.tri(t, dtype=bool), points, -np.inf)
    e = np.exp(points - points.max(-1, keepdims=True))
    shares = e / e.sum(-1, keepdims=True)
    seen = (shares @ v).transpose(0, 2, 1, 3).reshape(n, t, -1)
    return seen @ self.p["O"], (x, q, k, v, shares, seen)
```

```python
def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
    p = self.p
    z1, k1 = norm(x, p["g1"], p["b1"]) if self.tidy else (x, None)
    seen, k2 = self.look(z1)
    a = x * self.shortcut + seen
    z2, k3 = norm(a, p["g2"], p["b2"]) if self.tidy else (a, None)
    h = np.maximum(z2 @ p["W1"] + p["c1"], 0)
    return a * self.shortcut + h @ p["W2"] + p["c2"], (k1, k2, k3, z2, h)
```

```python
def backward(self, d: np.ndarray, kept: tuple) -> tuple[np.ndarray, dict[str, np.ndarray]]:
    """The blame goes back the same way, and also over the shortcut."""
    k1, k2, k3, z2, h = kept
    g: dict[str, np.ndarray] = {"W2": np.einsum("nti,ntj->ij", h, d), "c2": d.sum((0, 1))}
    dh = (d @ self.p["W2"].T) * (h > 0)
    g["W1"], g["c1"] = np.einsum("nti,ntj->ij", z2, dh), dh.sum((0, 1))
    dz = dh @ self.p["W1"].T
    if self.tidy:
        dz, g["g2"], g["b2"] = norm_back(dz, k3)
    da = d * self.shortcut + dz
    dz = self.look_back(da, k2, g)
    if self.tidy:
        dz, g["g1"], g["b1"] = norm_back(dz, k1)
    return da * self.shortcut + dz, g
```

```python
def climb(blocks: list[Block], x: np.ndarray) -> tuple[np.ndarray, list[float], float]:
    """Goes up through all blocks, and then sends a message back down.
    Returns the result, how large the numbers were on each floor, and how much of the message arrives at the bottom."""
    kept, sizes = [], []
    for b in blocks:
        x, k = b.forward(x)
        kept.append(k)
        sizes.append(float(np.abs(x).mean()))
    d = np.ones_like(x) / x.size
    top = np.abs(d).mean()
    for b, k in zip(reversed(blocks), reversed(kept), strict=True):
        d, _ = b.backward(d, k)
    return x, sizes, float(np.abs(d).mean() / top)
```

| File | What is in it |
| --- | --- |
| [block.py](block.py) | The brick that every transformer is built from, by hand: look around, think it over, and tidy up. |
| [demo.py](demo.py) | Follows a few words through one brick, and then through a whole tower of them. |
| [test_block.py](test_block.py) | Tests of the brick, also against PyTorch. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Tidying on the shortcut | Then the old does not go through unchanged. Tidy only what goes into the parts. |
| Leaving out the shortcut in a high tower | Hardly any message arrives at the bottom, and nothing is learned |
| Letting the words talk to each other while thinking | That is the task of looking. Each word thinks for itself. |

## When to use it, and when not

- **Yes:** As the building block for text, pictures, sound and everything else that can be cut into pieces
- **No:** Very small tasks with fixed columns. There, trees are better.

## Try it yourself

1. A word has the numbers 100, 300, 200 and 400. What is their average?

   <details><summary>Answer</summary>

   250. After tidying up, it is 0.

   </details>

2. Which part has more weights: looking or thinking?

   <details><summary>Answer</summary>

   Thinking, about twice as many.

   </details>

3. Why can one stack as many bricks as one likes?

   <details><summary>Answer</summary>

   What comes out has the same shape as what goes in.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017; Ba, Kiros and Hinton, *Layer Normalization*, 2016; He and others, *Deep Residual Learning for Image Recognition*, 2016.

## The same, written in another way

- [05-transformer-block-v2](../05-transformer-block-v2): with the usual library

---

Transformers. [All projects](../../index.md)
