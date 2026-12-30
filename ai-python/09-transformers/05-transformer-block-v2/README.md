# Transformer Block with PyTorch

**What happens if you take a part out? A secret recipe book shows what looking, thinking and the shortcut are for.**

![it knows a lot, but it sees nothing](docs/images/take-the-looking-out.svg)

Everybody can list the parts of a brick. But what are they good for? The best way to find out is to leave one out, and see what no longer works.

The task needs two abilities: fetching ingredients from other places, and knowing what comes out when they are mixed.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 20 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **ablation** | leaving out a part, to see what it is good for |
| **depth** | how many bricks stand on top of each other |
| **width** | how many numbers each word has |
| **GELU** | a soft switch, used in nearly all transformers |
| **parameters** | another word for weights |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers, f floors | O(f · (n² · d + n · d²)) | the same | the same |
| Weights | O(f · d²) | O(f · d²) | O(f · d²) |
| High towers | with shortcuts: easy to train | slow without a warm start | without shortcuts: hardly at all |

## The code

From [block.py](block.py):

```python
def recipes(n: int, length: int = 12, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The task: at each place, mix the ingredient here with the two before it. What comes out stands in a secret recipe book.
    For that, one has to look (fetch the other ingredients) and to think (know the recipe). Before the start, there is only ingredient 0."""
    x = torch.randint(KINDS, (n, length), generator=torch.Generator().manual_seed(seed))
    z = torch.cat([torch.zeros(n, 2, dtype=torch.long), x], 1)
    return x, SECRET[z[:, 2:], z[:, 1:-1], z[:, :-2]]
```

```python
class Block(nn.Module):
    """Look, and then think. Each part may be left out, to see what it is good for."""

    def __init__(self, size: int, heads: int = 4, without: str = "") -> None:
        super().__init__()
        self.without, self.heads = without, heads
        self.tidy1, self.tidy2 = (nn.Identity() if without == "tidying" else nn.LayerNorm(size) for _ in range(2))
        self.qkv, self.mix = nn.Linear(size, 3 * size), nn.Linear(size, size)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))

    def look(self, x: torch.Tensor) -> torch.Tensor:
        n, t, size = x.shape
        q, k, v = self.qkv(x).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        return self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, size))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        old = 0 if self.without == "shortcuts" else 1
        if self.without != "looking":
            x = old * x + self.look(self.tidy1(x))
        if self.without != "thinking":
            x = old * x + self.think(self.tidy2(x))
        return x
```

```python
class Tower(nn.Module):
    def __init__(self, floors: int = 1, size: int = 48, without: str = "", seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(KINDS, size), nn.Embedding(32, size)
        self.blocks = nn.Sequential(*(Block(size, without=without) for _ in range(floors)))
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, 10))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.answer(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1]))))
```

```python
def learn(net: Tower, steps: int = 400, rate: float = 0.003) -> list[float]:
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        x, y = recipes(64, seed=1000 + i)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x).flatten(0, 1), y.flatten())
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

```python
@torch.no_grad()
def right(net: Tower) -> float:
    x, y = recipes(300, seed=1)
    return (net(x).argmax(2) == y).float().mean().item()
```

| File | What is in it |
| --- | --- |
| [block.py](block.py) | The brick with PyTorch: take out one part after the other, and see what is missing. |
| [demo.py](demo.py) | Follows a brick that has to look and to think, and takes its parts away one by one. |
| [test_block.py](test_block.py) | Tests of the brick and the tower. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving out a part, and training only once | Luck plays a part. In serious work, repeat it several times. |
| Believing that attention does everything | Two thirds of the weights are in the thinking part |
| Making it wider without need | Twice the width means four times the weights |

## When to use it, and when not

- **Yes:** Whenever you change a building plan: take one part out at a time
- **No:** Changing several parts at once. Then nobody knows what helped.

## Try it yourself

1. There are 5 ingredients, and always 3 are mixed. How many recipes are there?

   <details><summary>Answer</summary>

   5 · 5 · 5 = 125.

   </details>

2. Guessing is right in about 10% of the cases. Why does it reach 28% without looking?

   <details><summary>Answer</summary>

   It knows one of the three ingredients, and some results are more frequent with it.

   </details>

3. A brick with 48 numbers has about 28,000 weights. And one with 96?

   <details><summary>Answer</summary>

   About four times as many: some 111,000.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017; Geva and others, *Transformer Feed-Forward Layers Are Key-Value Memories*, 2021.

## The same, written in another way

- [05-transformer-block-v1](../05-transformer-block-v1): by hand

---

Transformers. [All projects](../../index.md)
