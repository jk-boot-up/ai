# Mixture of Experts with PyTorch

**Inside the transformer, the thinking part is divided among eight. For each letter, only two of them get up.**

> **Needs a bigger machine.** Open models of this kind have up to a thousand billion weights, and need several graphics chips with 80 GB each. Small ones with a few billion weights run on a good laptop.

![as good as the large one, with a third of the work](docs/images/one-thinker-or-many.svg)

In a transformer, the thinking part has most of the weights. So this is where it pays to divide the work.

Here, letters are to be translated with thirty-two secret codes. Eight small thinkers do this just as well as one large one, but with only a third of the work.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 32 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **sparse transformer** | a transformer in which only a part of the weights work |
| **expert** | one of several small thinking parts |
| **active parameters** | the weights that work for one word |
| **auxiliary loss** | an extra cost, here for being unfair |
| **cipher** | a secret code: every letter stands for another one |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, k experts of size w asked | O(n · k · w) | O(n · k · w) | O(n · k · w) |
| Space, e experts | O(e · w) | O(e · w) | O(e · w) |
| Quality for the same work | clearly better than one small | like one large | worse, if the doorman is unfair |

## The code

From [experts.py](experts.py):

```python
def notes(n: int, length: int = 12, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Every row begins with a sign for one of 32 secret codes. After that, each letter has to be translated with this code."""
    fixed, g = torch.Generator().manual_seed(7), torch.Generator().manual_seed(seed)
    codes = torch.stack([torch.randperm(20, generator=fixed) for _ in range(RULES)])
    which = torch.randint(RULES, (n,), generator=g)
    x = torch.randint(20, (n, length), generator=g)
    return torch.cat([20 + which[:, None], x], 1), torch.cat([torch.full((n, 1), -100), codes[which[:, None], x]], 1)
```

```python
class Experts(nn.Module):
    """A doorman and many small thinkers. Only those who are asked have to work."""

    def __init__(self, size: int, experts: int, asked: int, inner: int) -> None:
        super().__init__()
        self.door, self.asked = nn.Linear(size, experts, bias=False), asked
        self.thinkers = nn.ModuleList(nn.Sequential(nn.Linear(size, inner), nn.GELU(), nn.Linear(inner, size)) for _ in range(experts))
        self.busy, self.unfair = torch.zeros(experts), torch.zeros(())

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        flat = x.reshape(-1, x.shape[-1])
        points, who = self.door(flat).topk(self.asked, 1)
        share, out = points.softmax(1), torch.zeros_like(flat)
        for e, thinker in enumerate(self.thinkers):
            row, place = (who == e).nonzero(as_tuple=True)
            if len(row):
                out = out.index_add(0, row, share[row, place, None] * thinker(flat[row]))
        everybody = self.door(flat).softmax(1).mean(0)
        self.unfair = len(self.thinkers) * (everybody**2).sum() - 1             # 0 if all are asked equally often
        self.busy = torch.bincount(who.flatten(), minlength=len(self.thinkers)) / who.numel()
        self.who = who.view(*x.shape[:-1], -1)
        return out.view_as(x)
```

```python
class Model(nn.Module):
    def __init__(self, experts: int = 8, asked: int = 2, inner: int = 6, size: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(20 + RULES, size), nn.Embedding(16, size)
        self.look = nn.MultiheadAttention(size, 4, batch_first=True)
        self.tidy1, self.tidy2, self.tidy3 = (nn.LayerNorm(size) for _ in range(3))
        self.think = Experts(size, experts, asked, inner)
        self.out = nn.Linear(size, 20)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        t = x.shape[1]
        h = self.words(x) + self.places(torch.arange(t))
        z = self.tidy1(h)
        h = h + self.look(z, z, z, attn_mask=torch.ones(t, t, dtype=torch.bool).triu(1), need_weights=False)[0]
        return self.out(self.tidy3(h + self.think(self.tidy2(h))))
```

```python
def learn(m: Model, steps: int = 600, fair: float = 0.05, rate: float = 0.004) -> None:
    way = torch.optim.AdamW(m.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = notes(64, seed=1000 + i)
        way.zero_grad()
        (nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten(), ignore_index=-100) + fair * m.think.unfair).backward()
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(m: Model) -> float:
    x, y = notes(400, seed=1)
    return (m(x).argmax(2) == y)[:, 1:].float().mean().item()
```

```python
def used(m: Model) -> tuple[int, int]:
    """All weights of the thinking part, and those that work for one word."""
    one = sum(p.numel() for p in m.think.thinkers[0].parameters())
    door = m.think.door.weight.numel()
    return one * len(m.think.thinkers) + door, one * m.think.asked + door
```

| File | What is in it |
| --- | --- |
| [experts.py](experts.py) | Experts inside a transformer, with PyTorch: the thinking part is split up, and each word goes to only two of many. |
| [demo.py](demo.py) | Follows letters that are to be translated with one of thirty-two secret codes, and the experts for it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_experts.py](test_experts.py) | Tests of the experts in a transformer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that each expert has a clear subject | In language models, they are usually divided in a way that people cannot name |
| Sending words one by one | Collect all the words for an expert first, and let it do them in one go |
| Comparing only the total number of weights | For the speed, only those that work count |

## When to use it, and when not

- **Yes:** Large models for many users
- **No:** Little memory, or small models

## Try it yourself

1. A model has 671 billion weights, and 37 billion work. What share is that?

   <details><summary>Answer</summary>

   5.5%.

   </details>

2. Why does it need the whole memory in spite of that?

   <details><summary>Answer</summary>

   For the next word, other experts may be needed.

   </details>

3. How many of the experts work for a row of 13 letters?

   <details><summary>Answer</summary>

   Up to all eight: two for each letter, but often different ones.

   </details>

## Sources

- Fedus, Zoph and Shazeer, *Switch Transformers*, 2022; Jiang and others, *Mixtral of Experts*, 2024.

## The same, written in another way

- [04-mixture-of-experts-v1](../04-mixture-of-experts-v1): by hand

---

Large language models. [All projects](../../index.md)
