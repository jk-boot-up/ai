# Recurrent Network

**Read one word after another, and keep a memory. Then even the little word "not" is understood.**

![does it sound as if they liked it?](docs/images/watch-it-read.svg)

"The film was good, and not long." "The film was not good." The same words, and the opposite opinion. If you only count, you have no chance.

A recurrent network reads as you do: one word after another. After every word, it rewrites its memory. Here it is built by hand, and the blame walks back through time.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **recurrent** | its own memory comes in again at the next word |
| **hidden state** | the memory: a list of numbers |
| **backpropagation through time** | the blame walks back word by word |
| **vanishing gradient** | the further back, the less blame arrives |
| **gradient clipping** | steps that are too large are cut back |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, memory m | O(n · m²) | O(n · m²) | O(n · m²) |
| Space for reading | O(m): only the memory | O(m) | O(m) |
| Space for learning | O(n · m) | O(n · m) | O(n · m): every memory is needed on the way back |

## The code

From [reader.py](reader.py):

```python
class Reader:
    """new memory = tanh(word + old memory). At the end, the memory says yes or no."""

    def __init__(self, words: list[str], memory: int = 16, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.place, n = {w: i for i, w in enumerate(words)}, len(words)
        self.p = {"E": rng.normal(0, 0.3, (n, memory)), "W": np.eye(memory) * 0.9 + rng.normal(0, 0.05, (memory, memory)), "b": np.zeros(memory),
                  "V": rng.normal(0, 0.3, memory), "c": np.zeros(1)}

    def read(self, sentence: list[str]) -> list[np.ndarray]:
        """The memory after each word. It begins empty."""
        h = [np.zeros(len(self.p["b"]))]
        for w in sentence:
            h.append(np.tanh(self.p["E"][self.place[w]] + h[-1] @ self.p["W"] + self.p["b"]))
        return h

    def likes(self, sentence: list[str]) -> float:
        z = float(self.read(sentence)[-1] @ self.p["V"] + self.p["c"][0])
        return 1 / (1 + np.exp(-z))

    def slopes(self, sentence: list[str], truth: int) -> tuple[dict[str, np.ndarray], list[float]]:
        """The blame starts at the end and walks back word by word. Also returns how much blame arrived at each word."""
        h = self.read(sentence)
        g = {k: np.zeros_like(v) for k, v in self.p.items()}
        wrong = 1 / (1 + np.exp(-float(h[-1] @ self.p["V"] + self.p["c"][0]))) - truth
        g["V"], g["c"] = wrong * h[-1], np.array([wrong])
        blame, arrived = wrong * self.p["V"], []
        for t in range(len(sentence), 0, -1):
            before = blame * (1 - h[t] ** 2)
            g["E"][self.place[sentence[t - 1]]] += before
            g["W"] += np.outer(h[t - 1], before)
            g["b"] += before
            arrived.append(float(np.linalg.norm(before)))
            blame = self.p["W"] @ before
        return g, arrived[::-1]

    def fit(self, data: list[tuple[list[str], int]], rounds: int = 12, rate: float = 0.1, limit: float = 1.0, seed: int = 0) -> None:
        """One sentence at a time. Steps that are too large are cut back."""
        r = random.Random(seed)
        for _ in range(rounds):
            for s, y in r.sample(data, len(data)):
                g, _ = self.slopes(s, y)
                size = np.sqrt(sum((v**2).sum() for v in g.values()))
                for k, v in g.items():
                    self.p[k] -= rate * v * min(1, limit / (size + 1e-12))

    def right(self, data: list[tuple[list[str], int]]) -> float:
        return float(np.mean([(self.likes(s) > 0.5) == y for s, y in data]))
```

```python
class BagOfWords:
    """For comparison: adds up points for each word, and does not know the order."""

    def __init__(self, words: list[str]) -> None:
        self.w = dict.fromkeys(words, 0.0)

    def fit(self, data: list[tuple[list[str], int]], rounds: int = 20, rate: float = 0.05) -> None:
        for _ in range(rounds):
            for s, y in data:
                wrong = 1 / (1 + np.exp(-sum(self.w[x] for x in s))) - y
                for x in s:
                    self.w[x] -= rate * wrong

    def right(self, data: list[tuple[list[str], int]]) -> float:
        return float(np.mean([(sum(self.w[x] for x in s) > 0) == y for s, y in data]))
```

```python
def opinions(n: int, seed: int) -> list[tuple[list[str], int]]:
    """Short opinions. A "not" turns everything round, but only if it stands before the word."""
    r, out = random.Random(seed), []
    for i in range(n):
        likes, turned = i % 2, r.random() < 0.5
        word = r.choice(GOOD if likes != turned else BAD)
        s = ["the", r.choice(THINGS), "was"] + (["not"] if turned else []) + r.choices(SMALL, k=r.randrange(3)) + [word]
        if not turned and r.random() < 0.5:
            s += ["and", "not", "long"]                  # here, not has nothing to do with the opinion
        out.append((s, likes))
    return out
```

| File | What is in it |
| --- | --- |
| [reader.py](reader.py) | A network with a memory, by hand: it reads word after word, and the blame walks back through time. |
| [demo.py](demo.py) | Follows a reader who goes through opinions word by word and must understand the little word not. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_reader.py](test_reader.py) | Tests of the reader. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The memory of the last sentence is still there | Begin every sentence with an empty one |
| Steps that explode | Cut them back to a fixed length |
| Expecting it to remember for long | After about twenty words, hardly anything is left |

## When to use it, and when not

- **Yes:** Short sequences in which the order matters
- **No:** Long texts: the beginning is forgotten

## Try it yourself

1. Why does counting get only half of the opinions right?

   <details><summary>Answer</summary>

   "Not" and "good" occur in good and in bad opinions equally often.

   </details>

2. Is there a different table of weights for each word position?

   <details><summary>Answer</summary>

   No, the same one is used again and again. That is why any length works.

   </details>

3. What is the memory before the first word?

   <details><summary>Answer</summary>

   All zeros.

   </details>

## Sources

- Elman, *Finding Structure in Time*, 1990; Bengio, Simard and Frasconi, 1994, for the memory that fades.

## The same, written in another way

- [04-recurrent-network-v2](../04-recurrent-network-v2): with the usual library

---

Words and sequences. [All projects](../../index.md)
