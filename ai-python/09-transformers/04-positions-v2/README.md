# Positions with PyTorch

**Four networks learn to look three places back. Then the rows get longer than ever before. Who can still do it?**

![only one of them understood it](docs/images/suddenly-the-rows-get-longer.svg)

In training, a network never sees texts of every length. What happens if a longer one arrives later?

Here, four kinds of places compete with each other. On short rows, three of them are perfect. On long ones, it becomes clear why nearly all new language models turn their words.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 15 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **learned positions** | a table with one row for each place, trained like everything else |
| **generalisation in length** | still works on texts that are longer than in training |
| **rotary encoding** | turns questions and labels by their place |
| **context length** | how much text a model can read at once |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n · d) | O(n · d) | O(n · d) |
| Weights | clocks and turning: 0 | 0 | learned: O(longest text · d) |
| Longer than in training | turning: still mostly right | it gets worse with the length | learned: pure guessing |

## The code

From [places.py](places.py):

```python
def rows(n: int, length: int, back: int = 3, kinds: int = 10, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor]:
    """The task: say which number stood `back` places before. Only the distance matters."""
    x = torch.randint(kinds, (n, length), generator=torch.Generator().manual_seed(seed))
    return x, torch.cat([torch.full((n, back), -100), x[:, :-back]], 1)
```

```python
def clocks(length: int, size: int) -> torch.Tensor:
    speed = 1000.0 ** (-torch.arange(0, size, 2) / size)
    angle = torch.arange(length)[:, None] * speed
    return torch.stack([angle.sin(), angle.cos()], 2).flatten(1)
```

```python
def turn(x: torch.Tensor) -> torch.Tensor:
    """Turns every pair of numbers by an angle that grows with the place."""
    t, size = x.shape[-2:]
    angle = torch.arange(t)[:, None] * 1000.0 ** (-torch.arange(0, size, 2) / size)
    a, b = x[..., 0::2], x[..., 1::2]
    return torch.stack([a * angle.cos() - b * angle.sin(), a * angle.sin() + b * angle.cos()], -1).flatten(-2)
```

```python
class Reader(nn.Module):
    """One round of looking back, with places of the given kind: none, learned, clocks or turned."""

    def __init__(self, kind: str, size: int = 64, heads: int = 4, longest: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.kind, self.heads = kind, heads
        self.words, self.table = nn.Embedding(10, size), nn.Embedding(longest, size)
        self.qkv, self.mix, self.answer = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size), nn.Linear(size, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t = x.shape
        h = self.words(x)
        if self.kind == "learned":
            h = h + self.table(torch.arange(t))
        elif self.kind == "clocks":
            h = h + clocks(t, h.shape[2])
        q, k, v = self.qkv(h).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        if self.kind == "turned":
            q, k = turn(q), turn(k)
        seen = nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.answer(self.mix(seen.transpose(1, 2).reshape(n, t, -1)))
```

```python
def learn(net: Reader, steps: int = 400, length: int = 24, rate: float = 0.005) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, steps)
    for i in range(steps):
        x, y = rows(64, length, seed=1000 + i)
        way.zero_grad()
        nn.functional.cross_entropy(net(x).transpose(1, 2), y, ignore_index=-100).backward()
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def right(net: Reader, length: int, first: int = 3) -> float:
    """The share of right answers from place `first` on."""
    x, y = rows(200, length, seed=1)
    return (net(x).argmax(2) == y)[:, first:].float().mean().item()
```

| File | What is in it |
| --- | --- |
| [places.py](places.py) | Places with PyTorch: three ways, trained on short rows and tested on longer ones. |
| [demo.py](demo.py) | Follows readers who learn to look three places back, and then get longer rows than ever before. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_places.py](test_places.py) | Tests of the three ways. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A learned table, and a text that is too long | There is no row for these places, or one that was never trained |
| Testing only with the length used in training | Test longer ones as well, if they can occur |
| Turning works for any length | No. Even there, it slowly gets worse, and there are extra tricks for that. |

## When to use it, and when not

- **Yes:** Turning, if texts can become long
- **Yes:** A learned table, if the length is always the same, as with the tiles of a picture
- **No:** Learned tables for texts without a fixed length

## Try it yourself

1. The row is 4 9 3 0. What is the answer at the fourth place, three back?

   <details><summary>Answer</summary>

   4.

   </details>

2. Why is guessing right in about 10% of all cases?

   <details><summary>Answer</summary>

   There are ten different numbers.

   </details>

3. Why does the network without places still reach 27%?

   <details><summary>Answer</summary>

   It sees which numbers have occurred so far, and at the beginning there are only a few to choose from.

   </details>

## Sources

- Su and others, *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021; Press, Smith and Lewis, *Train Short, Test Long*, 2022.

## The same, written in another way

- [04-positions-v1](../04-positions-v1): by hand

---

Transformers. [All projects](../../index.md)
