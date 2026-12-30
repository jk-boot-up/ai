# Many Heads with PyTorch

**Three questions at once. Nobody assigns the work, and still each reader finds a task of its own.**

![the same size, but better organised](docs/images/how-many-readers-are-needed.svg)

By hand, we told each reader what to look for. Here, nobody does. The network only sees questions and answers.

Then we look inside, and even send single readers home. In this way, we find out who does what, and who is needed. Researchers examine large language models in the same way.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 12 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **specialisation** | each head takes on a task of its own |
| **ablation** | switching something off, to see what it was good for |
| **redundancy** | two heads do the same, so one can be spared |
| **pruning** | taking out heads that nobody needs |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n cards, d numbers | O(n² · d) | O(n² · d) | O(n² · d) |
| Space, h heads | O(n² · h) | O(n² · h) | O(n² · h) |
| Right answers | enough heads: all | too few: some questions suffer | one head for everything: about half |

## The code

From [readers.py](readers.py):

```python
def cards(n: int, length: int = 16, kinds: int = 8, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Rows of cards, each with a colour (8 kinds) and a shape (8 kinds). For every card there are three questions:
    what is on the card before? What is the shape of the first card of the same colour? And how does the row begin?"""
    g = torch.Generator().manual_seed(seed)
    colour, shape = torch.randint(kinds, (n, length), generator=g), torch.randint(kinds, (n, length), generator=g)
    before = torch.cat([shape[:, :1], shape[:, :-1]], 1)
    same = colour[:, :, None] == colour[:, None]
    first = shape.gather(1, same.int().argmax(2))
    start = colour[:, :1].expand(-1, length)
    return torch.stack([colour, shape], 2), torch.stack([before, first, start], 2)
```

```python
class Readers(nn.Module):
    """One layer of looking with several heads, and an answer for each of the three questions."""

    def __init__(self, heads: int, size: int = 48, kinds: int = 8, length: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.heads, self.kinds = heads, kinds
        self.colour, self.shape, self.place = nn.Embedding(kinds, size), nn.Embedding(kinds, size), nn.Embedding(length, size)
        self.qkv, self.mix = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size, bias=False)
        self.answer = nn.Linear(size, 3 * kinds)
        self.asleep: set[int] = set()

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        n, t, _ = x.shape
        h = self.colour(x[..., 0]) + self.shape(x[..., 1]) + self.place(torch.arange(t))
        q, k, v = self.qkv(h).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        shares = (q @ k.transpose(2, 3) / q.shape[-1] ** 0.5).softmax(3)
        seen = shares @ v
        if self.asleep:
            keep = torch.tensor([float(i not in self.asleep) for i in range(self.heads)])
            seen = seen * keep[:, None, None]
        return self.answer(self.mix(seen.transpose(1, 2).reshape(n, t, -1))).view(n, t, 3, self.kinds), shares
```

```python
def learn(net: Readers, steps: int = 400, rate: float = 0.005) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, steps)
    for i in range(steps):
        x, y = cards(64, seed=1000 + i)
        way.zero_grad()
        nn.functional.cross_entropy(net(x)[0].flatten(0, 2), y.flatten()).backward()
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(net: Readers, asleep: set[int] | None = None) -> list[float]:
    """The share of right answers for each of the three questions, perhaps with some heads asleep."""
    x, y = cards(300, seed=1)
    net.asleep = asleep or set()
    out = (net(x)[0].argmax(3) == y).float().mean((0, 1)).tolist()
    net.asleep = set()
    return out
```

| File | What is in it |
| --- | --- |
| [readers.py](readers.py) | Several readers with PyTorch: does more than one help, and who is really needed? |
| [demo.py](demo.py) | Follows readers of card rows who have to answer three questions at once. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_readers.py](test_readers.py) | Tests of the trained readers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that every head has a clear task | In large models, many do something that nobody can put into words |
| Judging a head only by where it looks | Switch it off, and see what is missing |
| More and more heads | Once there are enough, more do not help |

## When to use it, and when not

- **Yes:** Whenever a network has to look for several things at once
- **No:** If there is only one simple question. Then one head is enough.

## Try it yourself

1. Without head A, only the question about the colour suffers. What was its task?

   <details><summary>Answer</summary>

   To look for cards of the same colour.

   </details>

2. Two heads look at the beginning. What happens if only one of them is missing?

   <details><summary>Answer</summary>

   Little: the other one can do most of it, 96% or 87% stay right.

   </details>

3. Why does guessing give about 12% here?

   <details><summary>Answer</summary>

   There are 8 possible answers: 1 / 8 = 12.5%.

   </details>

## Sources

- Voita and others, *Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned*, 2019; Michel, Levy and Neubig, *Are Sixteen Heads Really Better than One?*, 2019.

## The same, written in another way

- [03-many-heads-v1](../03-many-heads-v1): by hand

---

Transformers. [All projects](../../index.md)
