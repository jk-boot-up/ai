# Attention

**A question looks at all the labels, and takes most from where it fits best. This idea changed everything.**

![sharing out one hundred percent of attention](docs/images/points-for-every-shelf.svg)

When you look for something in a library, you do not learn the whole library by heart. You have a question, you read the labels on the shelves, and you go where they fit.

Attention does exactly this with numbers. It is the most important idea in this chapter, and the heart of all large language models. And it fits into three lines.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **query** | the question: what am I looking for? |
| **key** | the label: what is here? |
| **value** | the content: what do I get here? |
| **dot product** | the points: how well do a question and a label fit? |
| **softmax** | turns points into shares that add up to 1 |
| **attention weights** | the shares: how much it looks at each place |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, q questions, n places, d numbers | O(q · n · d) | O(q · n · d) | O(q · n · d) |
| Space for the shares | O(q · n) | O(q · n) | O(q · n) |
| Steps from any place to any other | 1 | 1 | 1: distance does not matter |

## The code

From [library.py](library.py):

```python
def attend(question: np.ndarray, labels: np.ndarray, contents: np.ndarray,
           sharp: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Points for each label, shares that add up to 1, and a mix of the contents. O(questions · labels · numbers)."""
    sharp = 1 / np.sqrt(labels.shape[-1]) if sharp is None else sharp
    shares = softmax(sharp * question @ labels.T)
    return shares @ contents, shares
```

```python
class Copier:
    """Learns to look at the right place. A row of cards is shown, and then the question: which card was on place number k?
    It must learn by itself that the place is what matters, and that the answer is what is on the card."""

    def __init__(self, places: int, cards: int, size: int = 16, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.places, self.cards = places, cards
        draw = lambda a, b: rng.normal(0, 0.3, (a, b))  # noqa: E731
        self.p = {"Q": draw(places, size), "K": draw(places + cards, size), "V": draw(places + cards, size), "O": draw(size, cards)}

    def forward(self, row: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
        """Each card is described by its place and by what is on it."""
        self.x = np.concatenate([np.eye(self.places), np.eye(self.cards)[row]], axis=1)
        self.k, self.labels, self.contents = k, self.x @ self.p["K"], self.x @ self.p["V"]
        self.mix, self.shares = attend(self.p["Q"][k], self.labels, self.contents)
        return softmax(self.mix @ self.p["O"]), self.shares

    def slopes(self, row: np.ndarray, k: int) -> dict[str, np.ndarray]:
        """The blame walks back to the question, to the labels, and to the contents."""
        answer, a = self.forward(row, k)
        wrong = answer.copy()
        wrong[row[k]] -= 1
        g = {n: np.zeros_like(v) for n, v in self.p.items()}
        g["O"] = np.outer(self.mix, wrong)
        blame = self.p["O"] @ wrong
        g["V"] = self.x.T @ np.outer(a, blame)
        points = self.contents @ blame
        points = a * (points - a @ points) / np.sqrt(len(blame))
        g["Q"][k], g["K"] = points @ self.labels, self.x.T @ np.outer(points, self.p["Q"][k])
        return g

    def fit(self, steps: int = 6000, rate: float = 0.1, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        for _ in range(steps):
            g = self.slopes(rng.integers(0, self.cards, self.places), int(rng.integers(self.places)))
            for n, v in g.items():
                self.p[n] -= rate * v

    def right(self, tries: int = 500, seed: int = 1) -> float:
        rng, hits = np.random.default_rng(seed), 0
        for _ in range(tries):
            row, k = rng.integers(0, self.cards, self.places), int(rng.integers(self.places))
            hits += self.forward(row, k)[0].argmax() == row[k]
        return hits / tries
```

| File | What is in it |
| --- | --- |
| [library.py](library.py) | Attention by hand: a question looks at all the labels, and takes a mix of what fits best. |
| [demo.py](demo.py) | Follows a librarian who never says no, but always looks at the shelves that fit best. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_library.py](test_library.py) | Tests of attention, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking the points as they are | With many numbers, they get huge, and only one place is seen. Divide by the root of how many there are. |
| The shares add up to 1 in the wrong direction | Each question must share out its own attention |
| Forgetting the places | Attention does not know the order. Tell it where each thing is. |

## When to use it, and when not

- **Yes:** Whenever the right thing can be anywhere
- **No:** Extremely long rows: everybody looks at everybody, and that is expensive

## Try it yourself

1. All points are the same. What are the shares of five shelves?

   <details><summary>Answer</summary>

   20% each. It takes the average.

   </details>

2. Why is a mix better than the single best place?

   <details><summary>Answer</summary>

   A mix has a slope everywhere, so it can be learned.

   </details>

3. What are the question, label and content in a dictionary?

   <details><summary>Answer</summary>

   The word you are looking for, the entries in bold, and the explanations.

   </details>

## Sources

- Bahdanau, Cho and Bengio, *Neural Machine Translation by Jointly Learning to Align and Translate*, 2015; Vaswani and others, *Attention Is All You Need*, 2017.

## The same, written in another way

- [07-attention-v2](../07-attention-v2): with the usual library

---

Words and sequences. [All projects](../../index.md)
