# Long Texts with PyTorch

**In practice, it was always right. But then the texts got longer. What helps: squeezing, or practising?**

> **Needs a bigger machine.** Large models with windows of a million pieces are trained on hundreds of graphics chips, over which even one single text is divided.

![a map with a different scale](docs/images/squeeze-the-places.svg)

A model has practised with texts of thirty-two words. There, it is perfect. What happens if it gets five hundred?

You see how it fails, how a simple trick with the places saves most of it, and what a little practice with long texts brings.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 31 seconds and about 550 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **context length** | how long a text may be |
| **rotary positions** | places as turns of a clock hand |
| **position interpolation** | squeezing the places, so that they look familiar |
| **extrapolation** | going beyond what was practised |
| **fine-tuning** | practising a little more, with a finished model |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n words | O(n²) | O(n²) | O(n²) |
| Time with a window of w | O(n · w) | O(n · w) | O(n · w) |
| Right answers | as long as in practice: all | a few times longer: many | far longer: hardly better than guessing |

## The code

From [book.py](book.py):

```python
def register(n: int, facts: int, filling: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Texts in which facts are hidden among filling: a name, and right after it a thing. At the end, every name is asked for: which thing belongs to it?"""
    g = torch.Generator().manual_seed(seed)
    long = 2 * facts + filling
    x = torch.full((n, long + 2 * facts), 60)
    who = torch.rand(n, NAMES, generator=g).argsort(1)[:, :facts]
    what = torch.randint(40, 40 + THINGS, (n, facts), generator=g)
    # a random division of the filling between the facts
    gaps = torch.rand(n, facts + filling, generator=g).argsort(1)[:, :facts].sort(1).values + torch.arange(facts)
    x.scatter_(1, gaps, who)
    x.scatter_(1, gaps + 1, what)
    ask = torch.rand(n, facts, generator=g).argsort(1)                     # in which order the questions come
    x[:, long::2], x[:, long + 1 :: 2] = 61, who.gather(1, ask)
    return x, what.gather(1, ask) - 40
```

```python
def turn(x: torch.Tensor, stretch: float = 1.0) -> torch.Tensor:
    """Rotary places. With `stretch`, a long text is squeezed, so that its places stay within what was practised."""
    t, size = x.shape[-2:]
    angle = (torch.arange(t) / stretch)[:, None] * 1000.0 ** (-torch.arange(0, size, 2) / size)
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack([a * angle.cos() - b * angle.sin(), a * angle.sin() + b * angle.cos()], -1).flatten(-2)
```

```python
class Reader(nn.Module):
    def __init__(self, size: int = 64, heads: int = 4, floors: int = 2, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.heads, self.window, self.stretch = heads, 0, 1.0
        self.words = nn.Embedding(62, size)
        self.floors = nn.ModuleList(
            nn.ModuleDict({"tidy": nn.LayerNorm(size), "qkv": nn.Linear(size, 3 * size, bias=False), "mix": nn.Linear(size, size), "tidy2": nn.LayerNorm(size),
                           "think": nn.Sequential(nn.Linear(size, 2 * size), nn.GELU(), nn.Linear(2 * size, size))}) for _ in range(floors))
        self.out = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, THINGS))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h, (n, t) = self.words(x), x.shape
        cover = None
        if self.window:                                  # nobody looks further back than this
            far = torch.arange(t)[:, None] - torch.arange(t)
            cover = (far >= 0) & (far < self.window)
        for f in self.floors:
            q, k, v = f["qkv"](f["tidy"](h)).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
            q, k = turn(q, self.stretch), turn(k, self.stretch)
            seen = nn.functional.scaled_dot_product_attention(q, k, v, attn_mask=cover, is_causal=cover is None)
            h = h + f["mix"](seen.transpose(1, 2).reshape(n, t, -1))
            h = h + f["think"](f["tidy2"](h))
        return self.out(h[:, -2 * FACTS + 1 :: 2])            # an answer after each of the questions
```

```python
def learn(m: Reader, steps: int, lengths: tuple[int, ...], rate: float = 0.003, start: int = 1000) -> None:
    """Practises with texts of these lengths in turn."""
    way = torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = register(64, FACTS, lengths[i % len(lengths)] - 4 * FACTS, seed=start + i)
        way.zero_grad()
        nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten()).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(m: Reader, length: int, n: int = 60) -> float:
    x, y = register(n, FACTS, length - 4 * FACTS, seed=5)
    return (torch.cat([m(p) for p in x.split(50)]).argmax(2) == y).float().mean().item()
```

| File | What is in it |
| --- | --- |
| [book.py](book.py) | Long texts with PyTorch: a model that practised with short texts gets longer and longer ones. |
| [demo.py](demo.py) | Follows a reader who has practised with short texts, and suddenly gets a long one. |
| [test_book.py](test_book.py) | Tests of the reader. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing what stands on the package | A model may accept a hundred thousand words, and still only read the first few well |
| Testing only with short texts | The mistakes come with the length |
| Practising only with long texts | That is expensive, and the short ones suffer. Mix them. |

## When to use it, and when not

- **Yes:** If a finished model is to read longer texts than before
- **No:** If the texts can be split up without harm

## Try it yourself

1. A model has practised with 32 words, and the text has 128. By how much do you squeeze?

   <details><summary>Answer</summary>

   By four: place 100 becomes place 25.

   </details>

2. There are 20 things. How often is pure guessing right?

   <details><summary>Answer</summary>

   5% of the time.

   </details>

3. Why does a window of 64 do so badly with 256 words?

   <details><summary>Answer</summary>

   Most of the facts are too far away from the question.

   </details>

## Sources

- Su and others, *RoFormer*, 2021; Chen and others, *Extending Context Window of Large Language Models via Positional Interpolation*, 2023.

## The same, written in another way

- [05-long-texts-v1](../05-long-texts-v1): by hand

---

Large language models. [All projects](../../index.md)
