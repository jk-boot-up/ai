# Vision Transformer

**Cut a picture into tiles, lay them in a row, and read them like the words of a sentence.**

> **Needs a bigger machine.** The first large vision transformers were trained with up to 300 million pictures. Ready-made ones can be used on a small computer, and trained a little further with your own pictures.

![sixteen tiles are like sixteen words](docs/images/cut-a-picture-into-tiles.svg)

For pictures, there were special networks with little windows. Then somebody asked: what if we simply treat a picture like a text?

It works astonishingly well. Tiles take the place of words, and everything else stays as it was. This is why today's models can read text and look at pictures at the same time.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 41 seconds and about 420 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **patch** | a tile: a small square piece of the picture |
| **class token** | an extra tile that collects everything and gives the answer |
| **patch embedding** | a tile becomes a row of numbers, like a word |
| **inductive bias** | what a network knows from its building plan, without learning it |
| **occlusion** | covering something up, to see how important it is |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n tiles, d numbers | O(n² · d) | O(n² · d) | O(n² · d) |
| Tiles for a picture with side s, tiles with side k | (s / k)² | (s / k)² | (s / k)² |
| With few pictures | worse than simple methods | about equally good | it needs very many to be ahead |

## The code

From [tiles.py](tiles.py):

```python
def cut(x: torch.Tensor, side: int = 2) -> torch.Tensor:
    """Cuts every picture into tiles of side by side points, and lays them in a row, line by line."""
    n, h, w = x.shape
    return x.view(n, h // side, side, w // side, side).transpose(2, 3).reshape(n, -1, side * side)
```

```python
class Viewer(nn.Module):
    """The tiles go into the same blocks as words. An extra one at the front collects what the others have seen, and gives the answer."""

    def __init__(self, side: int = 2, size: int = 48, floors: int = 2, places: bool = True, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.side, self.many = side, (8 // side) ** 2
        self.tile, self.collector = nn.Linear(side * side, size), nn.Parameter(torch.randn(size) * 0.02)
        self.places = nn.Parameter(torch.randn(self.many + 1, size) * 0.1, requires_grad=places)
        if not places:
            self.places.data.zero_()
        self.blocks = nn.ModuleList(nn.TransformerEncoderLayer(size, 4, 2 * size, 0.1, "gelu", batch_first=True, norm_first=True) for _ in range(floors))
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, 10))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = torch.cat([self.collector.expand(len(x), 1, -1), self.tile(cut(x, self.side))], 1) + self.places
        for b in self.blocks:
            h = b(h)
        return self.answer(h[:, 0])
```

```python
def learn(net: nn.Module, x: torch.Tensor, y: torch.Tensor, rounds: int = 25, rate: float = 0.004) -> None:
    torch.manual_seed(1)
    g = torch.Generator().manual_seed(1)
    way = torch.optim.AdamW(net.parameters(), rate, weight_decay=0.05)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds * -(-len(x) // 64))
    net.train()
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            nn.functional.cross_entropy(net(x[part]), y[part]).backward()
            way.step()
            plan.step()
    net.eval()
```

```python
@torch.no_grad()
def right(net: nn.Module, x: torch.Tensor, y: torch.Tensor) -> float:
    return (net(x).argmax(1) == y).float().mean().item()
```

```python
@torch.no_grad()
def important(net: Viewer, x: torch.Tensor, y: torch.Tensor) -> np.ndarray:
    """Covers up one tile after the other. How many pictures does it get wrong because of that?"""
    out, per = np.zeros(net.many), 8 // net.side
    for t in range(net.many):
        z, (r, c) = x.clone(), divmod(t, per)
        z[:, r * net.side : (r + 1) * net.side, c * net.side : (c + 1) * net.side] = 0
        out[t] = right(net, x, y) - right(net, z, y)
    return out.reshape(per, per)
```

| File | What is in it |
| --- | --- |
| [tiles.py](tiles.py) | A picture read as a row of tiles: the transformer looks at handwritten digits. |
| [demo.py](demo.py) | Follows a picture that is cut into tiles and then read like a sentence. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_tiles.py](test_tiles.py) | Tests of the tiles and the viewer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving out the places | Then the picture is only a heap of tiles |
| Very small tiles | Half the side means four times as many tiles, and sixteen times as many looks |
| Training it from nothing with few pictures | Take a ready-made one, or a network with windows |

## When to use it, and when not

- **Yes:** With a great many pictures, or with a ready-made model
- **Yes:** If text and pictures are to be understood together
- **No:** Few pictures, and no ready-made model

## Try it yourself

1. A picture has 224 by 224 points, and a tile 16 by 16. How many tiles are there?

   <details><summary>Answer</summary>

   14 · 14 = 196.

   </details>

2. Why does the network without places give the same answer for mixed-up tiles?

   <details><summary>Answer</summary>

   It only sees which tiles there are, and not where they were.

   </details>

3. Which columns of the picture hardly matter here?

   <details><summary>Answer</summary>

   The outer ones: the digits are in the middle.

   </details>

## Sources

- Dosovitskiy and others, *An Image is Worth 16x16 Words*, 2021. The digits come with scikit-learn.

---

Transformers. [All projects](../../index.md)
