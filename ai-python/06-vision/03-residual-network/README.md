# Residual Network

**A message has to go through forty-nine floors. On the stairs it gets lost. With a lift, it arrives.**

![the message, plus what the floor has to say](docs/images/we-build-a-lift.svg)

Deeper networks should be better, for each layer can build on the one before. For years, the opposite was true: beyond some depth, they got worse, even on the examples they had learned from.

The solution is one plus sign. What comes into a block is added to what comes out. Almost every large network today, also for language, has this shortcut.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 27 seconds and about 390 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **residual, or skip connection** | the shortcut: what came in is added at the end |
| **block** | a few layers that belong together |
| **identity** | passing everything on unchanged |
| **degradation** | deeper networks get worse even on known examples |
| **zero start** | at first, each block does nothing |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, L layers | O(L) | O(L) | O(L) |
| Extra weights for the shortcut | none | none | a small layer, if the sizes change |
| Blame that reaches the first layer | all of it, through the shortcut | nearly all | without it: less with each layer |

## The code

From [shortcut.py](shortcut.py):

```python
class Block(nn.Module):
    """Two layers of windows. With the shortcut, what came in is added at the end, so the layers only have to learn the difference."""

    def __init__(self, width: int, shortcut: bool) -> None:
        super().__init__()
        self.shortcut = shortcut
        self.one, self.two = nn.Conv2d(width, width, 3, padding=1, bias=False), nn.Conv2d(width, width, 3, padding=1, bias=False)
        self.norm1, self.norm2 = nn.BatchNorm2d(width), nn.BatchNorm2d(width)
        if shortcut:
            nn.init.zeros_(self.norm2.weight)       # at first, every block only passes on what came in

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        y = self.norm2(self.two(self.norm1(self.one(x)).relu()))
        return (x + y if self.shortcut else y).relu()
```

```python
class Deep(nn.Module):
    """Many equal blocks in a row that read digits of 8 x 8 points."""

    def __init__(self, blocks: int, shortcut: bool, width: int = 8, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.enter = nn.Sequential(nn.Conv2d(1, width, 3, padding=1, stride=2), nn.BatchNorm2d(width), nn.ReLU())
        self.blocks = nn.ModuleList(Block(width, shortcut) for _ in range(blocks))
        self.answer = nn.Linear(width * 16, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.enter(x)
        for b in self.blocks:
            x = b(x)
        return self.answer(x.flatten(1))
```

```python
def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 5, rate: float = 0.02, seed: int = 0) -> list[float]:
    way = torch.optim.SGD(net.parameters(), rate, momentum=0.9)
    g, history = torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(y), generator=g).split(64):
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(X[part]), y[part])
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        history.append(total / len(y))
    return history
```

```python
@torch.no_grad()
def leave_out(net: Deep, which: int, X: torch.Tensor, y: torch.Tensor) -> float:
    """How good is the network if one of its blocks is simply skipped?"""
    kept = net.blocks
    net.blocks = nn.ModuleList(b for i, b in enumerate(kept) if i != which)
    mark = right(net, X, y)
    net.blocks = kept
    return mark
```

| File | What is in it |
| --- | --- |
| [shortcut.py](shortcut.py) | Very deep networks with and without a shortcut. |
| [demo.py](demo.py) | Follows a message through a very tall office building, with and without a lift. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shortcut.py](test_shortcut.py) | Tests of the shortcut. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The two sides of the plus have different sizes | Then the shortcut needs a small layer of its own |
| A shortcut around a single layer without a bend | Then it is the same as a slightly different layer |
| Making it deeper, although there is little to learn | Here, 17 layers are as good as 49 |

## When to use it, and when not

- **Yes:** In every network with more than about ten layers
- **No:** Small networks: they work without it

## Try it yourself

1. A block has learned to do nothing. What comes out with a shortcut, and what without?

   <details><summary>Answer</summary>

   With it, exactly what came in. Without it, nothing.

   </details>

2. Why is it called residual?

   <details><summary>Answer</summary>

   The block only learns the rest, the difference between what comes in and what should come out.

   </details>

3. Why can one block be left out without much harm?

   <details><summary>Answer</summary>

   The message takes the lift past it, and the others hardly notice.

   </details>

## Sources

- He, Zhang, Ren and Sun, *Deep Residual Learning for Image Recognition*, 2016; Veit, Wilber and Belongie, 2016, for leaving out blocks.
- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

---

Seeing. [All projects](../../index.md)
