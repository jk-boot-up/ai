# Scaling Laws for Language Models

**Nine small models read a real text. With their surprise, you can predict how a longer training will end.**

> **Needs a bigger machine.** Research groups train dozens of models with up to several billion weights for such a rule. Here, nine small ones are enough, in half a minute.

![more helps, in both directions](docs/images/nine-models.svg)

In a toy world, the errors followed a rule. Does this also hold for real language models with a real text?

Nine small models read the manual of Python, letter by letter. Then we try to predict the best of them from the others, before we look.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 27 seconds and about 360 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **scaling law** | a rule for how the surprise falls with size and reading |
| **irreducible loss** | the floor: what nobody can guess |
| **compute** | the work: weights times letters read |
| **Chinchilla rule** | about twenty pieces of text for each weight |
| **data wall** | at some point, there is no more good text |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, w weights, n letters read | O(w · n) | O(w · n) | O(w · n) |
| Space | O(w) | O(w) | O(w) |
| Prediction | within a few hundredths | good for the next step | useless, if the text runs out |

## The code

From [scaling.py](scaling.py):

```python
def letters() -> tuple[torch.Tensor, torch.Tensor, int]:
    """The manual of Python as a long row of letters. Returns training, a secret part, and how many different letters there are."""
    text = " ".join(" ".join(topics[k].split()) for k in sorted(topics)).lower()
    known = sorted(set(text))
    x = torch.tensor([known.index(c) for c in text])
    return x[:-40_000], x[-40_000:], len(known)
```

```python
class Model(nn.Module):
    """Looks at the last 16 letters, and guesses the next one. `size` decides how large it is."""

    def __init__(self, kinds: int, size: int, back: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.back = back
        self.letters = nn.Embedding(kinds, 16)
        self.think = nn.Sequential(nn.Linear(16 * back, size), nn.GELU(), nn.Linear(size, size), nn.GELU(), nn.Linear(size, kinds))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.think(self.letters(x).flatten(1))
```

```python
def weights(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())
```

```python
def train(m: Model, text: torch.Tensor, secret: torch.Tensor, steps: int, handful: int = 256, rate: float = 0.003) -> float:
    """Trains, and returns the surprise at the secret part. The number of letters read is steps times handful."""
    g, way = torch.Generator().manual_seed(0), torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps, pct_start=0.1)
    look = torch.arange(m.back + 1)
    for _ in range(steps):
        part = text[torch.randint(len(text) - m.back - 1, (handful, 1), generator=g) + look]
        way.zero_grad()
        nn.functional.cross_entropy(m(part[:, :-1]), part[:, -1]).backward()
        way.step()
        plan.step()
    with torch.no_grad():
        part = secret[torch.arange(0, len(secret) - m.back - 1, 5)[:, None] + look]
        return nn.functional.cross_entropy(m(part[:, :-1]), part[:, -1]).item()
```

```python
def rule(size: list[int], loss: list[float], floor: float) -> tuple[float, float]:
    """Fits loss = floor + a / size^b. Something always remains that nobody can guess: the floor."""
    x, y = torch.tensor(size, dtype=torch.float64).log(), (torch.tensor(loss, dtype=torch.float64) - floor).log()
    b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    return math.exp((y.mean() - b * x.mean()).item()), -b.item()
```

| File | What is in it |
| --- | --- |
| [scaling.py](scaling.py) | Bigger model or more text? The same question for real little language models. |
| [demo.py](demo.py) | Follows language models of four sizes that read more and more. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_scaling.py](test_scaling.py) | Tests of the rule for language models. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting the floor | Text always contains surprises. Nobody can bring the surprise down to zero. |
| Reading the same text ten times and counting it ten times | Repeated text is worth less and less |
| Confusing the surprise with usefulness | A little less surprise can mean a great leap, or nothing at all |

## When to use it, and when not

- **Yes:** For planning a training, and for noticing early if something is wrong
- **No:** As a promise about what a model will be able to do

## Try it yourself

1. A model has 1 million weights. How much text does the rule of thumb recommend?

   <details><summary>Answer</summary>

   20 million pieces.

   </details>

2. The rule says: 1.0 + 87 / letters^0.39. What remains if one reads for ever?

   <details><summary>Answer</summary>

   1.0, the floor.

   </details>

3. 8,113 weights read 614,400 letters. How much work is that?

   <details><summary>Answer</summary>

   About 5 billion.

   </details>

## Sources

- Kaplan and others, *Scaling Laws for Neural Language Models*, 2020; Hoffmann and others, *Training Compute-Optimal Large Language Models*, 2022. The text is the language reference of Python.

## The same, written in another way

- [03-scaling-laws-v1](../03-scaling-laws-v1): by hand

---

Large language models. [All projects](../../index.md)
