# Speculative Decoding with PyTorch

**A big writer and a helper eleven times smaller write sixty stories. The big one now has only a quarter of the work.**

> **Needs a bigger machine.** In practice, a helper with one billion weights is put beside a model with 70 billion, on the same graphics chips.

![a quarter of the calls, and just as good](docs/images/together.svg)

Two transformers have learned from the same stories. The small one is eleven times lighter, and makes many more mistakes when it writes alone.

As a helper, it is still worth its weight in gold. Together, they write stories that are just as good as those of the big one, with only a quarter of its calls. You also meet a helper who has no network at all.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 43 seconds and about 300 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **draft model** | the small transformer that guesses |
| **greedy decoding** | always taking the likeliest word |
| **prompt lookup** | a helper that only copies from the text so far |
| **acceptance rate** | the share of guesses that count |
| **latency** | how long you wait for an answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the master for n words, k ahead | O(n / (k + 1)) | about n / 4 | O(n) |
| Space | O(big + small) | O(big + small) | O(big + small) |
| Quality | the same as alone | the same as alone | the same as alone |

## The code

From [guess.py](guess.py):

```python
class Writer(nn.Module):
    """The same building plan as a large language model, only much smaller."""

    def __init__(self, size: int = 64, floors: int = 2, heads: int = 4, longest: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(longest, size)
        self.blocks = nn.Sequential(*(Block(size, heads) for _ in range(floors)))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, len(WORDS), bias=False)
        self.out.weight = self.words.weight              # the same table for reading and for writing
        nn.init.normal_(self.words.weight, 0, 0.05)
        nn.init.normal_(self.places.weight, 0, 0.05)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.tidy(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1])))))
```

```python
class Counter:
    """Counts how often a model is asked, and for how many places it has to work."""

    def __init__(self, net: Writer) -> None:
        self.net, self.calls = net, 0

    @torch.no_grad()
    def __call__(self, x: list[int], warmth: float) -> torch.Tensor:
        self.calls += 1
        points = self.net(torch.tensor([x]))[0]
        return (points / warmth).softmax(1) if warmth else nn.functional.one_hot(points.argmax(1), len(WORDS)).float()
```

```python
def alone(big: Counter, start: list[int], g: torch.Generator, warmth: float = 1.0, most: int = 46) -> list[int]:
    """Word by word until the end."""
    x = list(start)
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        x.append(int(torch.multinomial(big(x, warmth)[-1], 1, generator=g)))
    return x
```

```python
def together(big: Counter, small: Counter, start: list[int], g: torch.Generator, warmth: float = 1.0,
             ahead: int = 4, most: int = 46) -> tuple[list[int], int, int]:
    """The helper runs ahead, and the big model checks everything at once. Returns the story, how many guesses there were, and how many of them counted."""
    x, tried, counted = list(start), 0, 0
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        n, y, qs = len(x), list(x), []
        for _ in range(min(ahead, most - len(x))):
            q = small(y, warmth)[-1]
            qs.append(q)
            y.append(int(torch.multinomial(q, 1, generator=g)))
        ps = big(y, warmth)[n - 1 :]
        tried += len(qs)
        for i, q in enumerate(qs):
            w, p = y[n + i], ps[i]
            if torch.rand((), generator=g) < p[w] / q[w]:
                x.append(w)
                counted += 1
            else:
                x.append(int(torch.multinomial((p - q).clamp_min(0), 1, generator=g)))
                break
            if w == NUMBER["<end>"]:
                break
        else:
            if len(x) < most:
                x.append(int(torch.multinomial(ps[-1], 1, generator=g)))
    return x, tried, counted
```

```python
def copied(big: Counter, start: list[int], warmth: float = 0.0, ahead: int = 4, most: int = 46) -> tuple[list[int], int]:
    """A helper without any network: if the last word already occurred, it guesses that the story goes on as it did there."""
    x, counted = list(start), 0
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        n = len(x)
        at = next((i for i in range(n - 2, -1, -1) if x[i] == x[-1]), None)
        guess = x[at + 1 : at + 1 + min(ahead, most - n)] if at is not None else []
        best = big(x + guess, warmth)[n - 1 :].argmax(1).tolist()
        k = 0
        while k < len(guess) and guess[k] == best[k]:
            k += 1
        new = best[: k + 1]
        if NUMBER["<end>"] in new:
            new = new[: new.index(NUMBER["<end>"]) + 1]
        counted += k
        x += new
    return x[:most], counted
```

| File | What is in it |
| --- | --- |
| [guess.py](guess.py) | A quick helper guesses, and the big model checks, with PyTorch: two story writers of different sizes. |
| [demo.py](demo.py) | Follows a big writer and a small helper through sixty stories. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_guess.py](test_guess.py) | Tests of helper and master for stories. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Counting only the calls | Measure the real time as well. If the helper is slow, fewer calls are of no use. |
| A helper with a different list of words | Both have to cut the text into the same pieces |
| Going on after the end | If a guess is the end of the story, everything after it is worthless |

## When to use it, and when not

- **Yes:** For quick answers from a large model on one's own computer
- **No:** If there is no room for a second model in memory

## Try it yourself

1. 1,936 words with 477 calls. How many words is that for each call?

   <details><summary>Answer</summary>

   About 4.1.

   </details>

2. Why can there be more than four words for one call, with four guesses?

   <details><summary>Answer</summary>

   If all four are right, the master adds one more.

   </details>

3. When does the helper that only copies shine?

   <details><summary>Answer</summary>

   If the answer repeats much of the question, as when correcting a text.

   </details>

## Sources

- Leviathan, Kalman and Matias, *Fast Inference from Transformers via Speculative Decoding*, 2023; Saxena, *Prompt Lookup Decoding*, 2023.

## The same, written in another way

- [16-speculative-decoding-v1](../16-speculative-decoding-v1): by hand

---

Large language models. [All projects](../../index.md)
