# Low-Rank Adaptation with PyTorch

**Three customers want three different models. You need only one, and three small caps.**

> **Needs a bigger machine.** With a model of 7 billion weights, a cap can be trained on one graphics chip with 24 GB, or with 8 GB if the model is also stored in a smaller form.

![the right cap for each job](docs/images/change-caps.svg)

Every company would like to have a model of its own. But a large model takes up many gigabytes, and you cannot keep one ready for each customer.

With small add-ons, that is not necessary. One model stays in memory, and for each customer, it puts on a different cap. Here, you build this around a small transformer.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 20 seconds and about 310 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **adapter** | the cap: a small add-on for one task |
| **base model** | the large model that everybody shares |
| **target modules** | the layers that get an add-on |
| **scaling factor** | how strongly the cap works |
| **multi-adapter serving** | one model, and many caps for many customers |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Space for k customers, model w, cap c | O(w + k · c) | O(w + k · c) | O(k · w), without caps |
| Time to change caps | O(1) | O(1) | O(c), if it has to be loaded first |
| Quality | like a rebuilt model | almost like it | poor, if the task is very different |

## The code

From [addon.py](addon.py):

```python
def codes(seed: int = 7) -> torch.Tensor:
    """Secret codes for 20 letters. The first one is the main job, and the others are related: some letters are swapped."""
    g = torch.Generator().manual_seed(seed)
    main = torch.randperm(20, generator=g)
    out = [main]
    for _ in range(3):
        c, who = main.clone(), torch.randperm(20, generator=g)[:8]
        c[who] = main[who.roll(1)]
        out.append(c)
    return torch.stack(out)
```

```python
def task(k: int, n: int, length: int = 10, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """Translate every letter with code k. But a letter that follows the letter 0 is translated twice."""
    x = torch.randint(20, (n, length), generator=torch.Generator().manual_seed(seed))
    y = CODES[k][x]
    after = torch.cat([torch.zeros(n, 1, dtype=torch.bool), x[:, :-1] == 0], 1)
    return x, torch.where(after, CODES[k][y], y)
```

```python
class WithCap(nn.Module):
    """A linear layer that is frozen, with narrow add-ons beside it. Only the one with the name in `on` works."""

    def __init__(self, old: nn.Linear) -> None:
        super().__init__()
        self.old, self.caps, self.on = old.requires_grad_(False), nn.ModuleDict(), ""

    def add(self, name: str, rank: int, strength: float) -> None:
        down, up = nn.Linear(self.old.in_features, rank, bias=False), nn.Linear(rank, self.old.out_features, bias=False)
        nn.init.zeros_(up.weight)
        self.caps[name] = nn.Sequential(down, up)
        self.strength = strength / rank

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        out = self.old(x)
        return out + self.strength * self.caps[self.on](x) if self.on else out
```

```python
class Model(nn.Module):
    def __init__(self, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(20, size), nn.Embedding(10, size)
        self.q, self.k, self.v, self.mix = (nn.Linear(size, size) for _ in range(4))
        self.tidy1, self.tidy2, self.tidy3 = (nn.LayerNorm(size) for _ in range(3))
        self.up, self.down, self.out = nn.Linear(size, 4 * size), nn.Linear(4 * size, size), nn.Linear(size, 20)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t = x.shape
        h = self.words(x) + self.places(torch.arange(t))
        z = self.tidy1(h)
        q, k, v = (f(z).view(n, t, 4, -1).transpose(1, 2) for f in (self.q, self.k, self.v))
        h = h + self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, -1))
        h = h + self.down(nn.functional.gelu(self.up(self.tidy2(h))))
        return self.out(self.tidy3(h))
```

```python
def prepare(m: Model) -> list[WithCap]:
    """Freezes the whole model, and puts a holder for caps on the linear layers."""
    m.requires_grad_(False)
    holders = []
    for name in ("q", "v", "up", "down"):
        holder = WithCap(getattr(m, name))
        setattr(m, name, holder)
        holders.append(holder)
    return holders
```

```python
def put_on(holders: list[WithCap], name: str) -> None:
    for h in holders:
        h.on = name
```

```python
def learn(m: nn.Module, k: int, steps: int, rate: float = 0.004, seed: int = 1000, examples: int = 0) -> None:
    """Only what is not frozen learns. With `examples`, there are only so many different rows."""
    way = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    few = task(k, examples, seed=seed) if examples else None
    g = torch.Generator().manual_seed(seed)
    for i in range(steps):
        if few:
            j = torch.randint(examples, (32,), generator=g)
            x, y = few[0][j], few[1][j]
        else:
            x, y = task(k, 64, seed=seed + i)
        way.zero_grad()
        nn.functional.cross_entropy(m(x).flatten(0, 1), y.flatten()).backward()
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(m: nn.Module, k: int) -> float:
    x, y = task(k, 500, seed=1)
    return (m(x).argmax(2) == y).float().mean().item()
```

```python
def count(m: nn.Module) -> tuple[int, int]:
    """All weights, and those that learn."""
    return sum(p.numel() for p in m.parameters()), sum(p.numel() for p in m.parameters() if p.requires_grad)
```

| File | What is in it |
| --- | --- |
| [addon.py](addon.py) | Small add-ons for a transformer, with PyTorch: one base model, and several little caps that can be put on. |
| [demo.py](demo.py) | Follows one model that puts on a different cap for each customer. |
| [test_addon.py](test_addon.py) | Tests of the caps. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Wearing the wrong cap | Then it is worse than with no cap at all. Always store the name with it. |
| Moving the caps to another base model | A cap fits only the head for which it was made |
| Forgetting to freeze the model | Then all the customers get a different model without noticing |

## When to use it, and when not

- **Yes:** Several tasks or customers with the same base model
- **No:** If one good set of instructions in the question is enough

## Try it yourself

1. A model has 53,332 weights, and a cap 3,584. What share is that?

   <details><summary>Answer</summary>

   About 7%.

   </details>

2. Why is code 0 only 58% right with Anna's cap?

   <details><summary>Answer</summary>

   Anna has changed 8 of 20 letters, and the cap translates them in her way.

   </details>

3. Ten customers: how many weights are there in all?

   <details><summary>Answer</summary>

   53,332 + 10 · 3,584 = 89,172.

   </details>

## Sources

- Hu and others, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021; Dettmers and others, *QLoRA*, 2023.

## The same, written in another way

- [10-low-rank-adaptation-v1](../10-low-rank-adaptation-v1): by hand

---

Large language models. [All projects](../../index.md)
