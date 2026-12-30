# Decoder Model

**Always guess the next word, write it down, and guess again. From this alone, short stories appear.**

![word by word, a story appears](docs/images/it-writes.svg)

This is the moment to which the whole course has been leading. We build a language model, completely by hand, without any library for learning.

It is tiny, and its stories are short. But it works in the same way as the large ones: it does nothing but guess the next word.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 50 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **language model** | says how likely each next word is |
| **decoder** | only looks back, and writes word by word |
| **autoregressive** | what has been written is read again, to write the next word |
| **cross-entropy** | the surprise at the true next word |
| **Adam** | learning in which each weight has its own step size |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a training step, n words, f floors | O(f · (n² · d + n · d²)) | the same | the same |
| Time to write n words | O(n) readings, each of the whole text | the same | the same |
| Space | O(weights) | O(weights + n² · f) | the same |

## The code

From [writer.py](writer.py):

```python
def tale(r: random.Random) -> str:
    """A short story with five things that may change. The name and the toy come back later, and have to stay the same."""
    n, t = r.choice(NAMES), r.choice(TOYS)
    return (f"{n} had a {r.choice(COLOURS)} {t} . one day {n} lost the {t} . {r.choice(HELPERS)} found it {r.choice(PLACES)} . "
            f"{n} took the {t} home and was happy . <end>")
```

```python
class Writer:
    """Words and places go in, two bricks work on them, and out come points for every possible next word."""

    def __init__(self, size: int = 32, floors: int = 2, longest: int = 40, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.blocks = [Block(size, 4, rng) for _ in range(floors)]
        self.p = {"words": rng.normal(0, 0.1, (len(WORDS), size)), "places": rng.normal(0, 0.1, (longest, size)),
                  "g": np.ones(size), "b": np.zeros(size), "out": rng.normal(0, 0.1, (size, len(WORDS)))}

    def all(self) -> dict[str, np.ndarray]:
        return self.p | {f"{i}{k}": v for i, b in enumerate(self.blocks) for k, v in b.p.items()}

    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        h, kept = self.p["words"][x] + self.p["places"][: x.shape[1]], []
        for b in self.blocks:
            h, k = b.forward(h)
            kept.append(k)
        z, k = norm(h, self.p["g"], self.p["b"])
        return z @ self.p["out"], (x, kept, z, k)

    def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, dict[str, np.ndarray]]:
        """How surprised is it by the true next words, and how would each weight make it less so?"""
        points, (_, kept, z, k) = self.forward(x)
        e = np.exp(points - points.max(-1, keepdims=True))
        chance = e / e.sum(-1, keepdims=True)
        n, t = x.shape
        said = chance[np.arange(n)[:, None], np.arange(t), y]
        d = chance.copy()
        d[np.arange(n)[:, None], np.arange(t), y] -= 1
        d /= n * t
        g = {"out": np.einsum("nti,ntj->ij", z, d)}
        d, g["g"], g["b"] = norm_back(d @ self.p["out"].T, k)
        for i in reversed(range(len(self.blocks))):
            d, inner = self.blocks[i].backward(d, kept[i])
            g |= {f"{i}{name}": v for name, v in inner.items()}
        g["places"], g["words"] = np.zeros_like(self.p["places"]), np.zeros_like(self.p["words"])
        g["places"][:t] = d.sum(0)
        np.add.at(g["words"], x, d)
        return float(-np.log(said).mean()), g
```

```python
def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, dict[str, np.ndarray]]:
    """How surprised is it by the true next words, and how would each weight make it less so?"""
    points, (_, kept, z, k) = self.forward(x)
    e = np.exp(points - points.max(-1, keepdims=True))
    chance = e / e.sum(-1, keepdims=True)
    n, t = x.shape
    said = chance[np.arange(n)[:, None], np.arange(t), y]
    d = chance.copy()
    d[np.arange(n)[:, None], np.arange(t), y] -= 1
    d /= n * t
    g = {"out": np.einsum("nti,ntj->ij", z, d)}
    d, g["g"], g["b"] = norm_back(d @ self.p["out"].T, k)
    for i in reversed(range(len(self.blocks))):
        d, inner = self.blocks[i].backward(d, kept[i])
        g |= {f"{i}{name}": v for name, v in inner.items()}
    g["places"], g["words"] = np.zeros_like(self.p["places"]), np.zeros_like(self.p["words"])
    g["places"][:t] = d.sum(0)
    np.add.at(g["words"], x, d)
    return float(-np.log(said).mean()), g
```

```python
def learn(w: Writer, texts: list[str], steps: int = 300, handful: int = 16, rate: float = 0.01, seed: int = 0) -> list[float]:
    """Adam by hand: each weight gets its own step size."""
    r, p, history = random.Random(seed), w.all(), []
    fast, slow = ({k: np.zeros_like(v) for k, v in p.items()} for _ in range(2))
    rows = [[NUMBER[t] for t in s.split()] for s in texts]
    for i in range(steps):
        part = [r.choice(rows) for _ in range(handful)]
        t = min(map(len, part))
        a = np.array([row[:t] for row in part])
        loss, g = w.slopes(a[:, :-1], a[:, 1:])
        now = rate * min(1, (i + 1) / 20) * (1 - 0.9 * i / steps)
        for k in p:
            fast[k] += 0.1 * (g[k] - fast[k])
            slow[k] += 0.01 * (g[k] ** 2 - slow[k])
            p[k] -= now * (fast[k] / (1 - 0.9 ** (i + 1))) / (np.sqrt(slow[k] / (1 - 0.99 ** (i + 1))) + 1e-8)
        history.append(loss)
    return history
```

```python
def write(w: Writer, start: str, r: random.Random, longest: int = 38) -> str:
    """Always guesses the next word, writes it down, and reads everything again."""
    words = start.split()
    while len(words) < longest:
        points = w.forward(np.array([[NUMBER[t] for t in words]]))[0][0, -1]
        e = np.exp(points - points.max())
        new = r.choices(WORDS, e.tolist())[0]
        if new == "<end>":
            break
        words.append(new)
    return " ".join(words)
```

```python
def makes_sense(story: str) -> bool:
    """Is it a complete story, in which the name and the toy stay the same?"""
    for n in NAMES:
        for t in TOYS:
            for c in COLOURS:
                if story.startswith(f"{n} had a {c} {t} . one day {n} lost the {t} . "):
                    rest = story[len(f"{n} had a {c} {t} . one day {n} lost the {t} . ") :]
                    return any(rest == f"{h} found it {p} . {n} took the {t} home and was happy ." for h in HELPERS for p in PLACES)
    return False
```

| File | What is in it |
| --- | --- |
| [writer.py](writer.py) | A tiny model that writes short stories, by hand: every weight, every slope, and every step of the training. |
| [demo.py](demo.py) | Follows a tiny model that has read a few hundred short stories, and then writes its own. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_writer.py](test_writer.py) | Tests of the writer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking ahead in training | Then the surprise is zero, and it still cannot write anything |
| Moving the answers by one place too few | Then it only learns to repeat the last word |
| Believing everything that it writes | It writes what is likely, and not what is true |

## When to use it, and when not

- **Yes:** To understand how language models work
- **No:** Real texts: for these, take the library and a much larger model

## Try it yourself

1. There are 47 words, and all are equally likely. How large is the surprise?

   <details><summary>Answer</summary>

   ln(47) = 3.85.

   </details>

2. Why does the surprise not go down to zero?

   <details><summary>Answer</summary>

   Nobody can know which colour or which helper comes next.

   </details>

3. Why does the model know the toy at the end of the story?

   <details><summary>Answer</summary>

   It looks back to the place where the toy was mentioned.

   </details>

## Sources

- Radford and others, *Improving Language Understanding by Generative Pre-Training*, 2018; Eldan and Li, *TinyStories*, 2023, for the idea of simple stories.

## The same, written in another way

- [07-decoder-model-v2](../07-decoder-model-v2): with the usual library

---

Transformers. [All projects](../../index.md)
