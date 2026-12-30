# Convolutional Network with PyTorch

**Shake and turn the digits, and the network learns more from the same examples. Then cover them, and see what it looks at.**

![the same seven, again and again a little different](docs/images/what-if-somebody-writes-at-an-angle.svg)

With the library, a network for seeing takes ten lines, and it reads 98% of the new digits. But what if somebody writes at an angle?

This project shows how to get more examples for free, and how to find out what a network looks at. That is important, because a network can be right for the wrong reasons.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 24 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **data augmentation** | changing examples a little, so that there are more of them |
| **global average pooling** | at the end, only one number for each window: how much of it was there |
| **occlusion map** | cover a piece, and see whether the answer suffers |
| **batch norm** | equally loud within the handful |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n photos | O(n · weights · places) | the same | the same |
| Asking what is important, p places | O(p) answers | O(p) answers | O(p) answers |
| Help from shaking | turned digits: great | few examples: a little | untouched digits: none |

## The code

From [network.py](network.py):

```python
def reader(seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.BatchNorm2d(16), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 32, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(32, 10),
    )
```

```python
def shake(x: torch.Tensor, g: torch.Generator, turn: float = 0.25, zoom: float = 0.15, move: float = 0.15) -> torch.Tensor:
    """Turns, stretches and moves every picture a little. It stays the same digit, but the network has never seen it."""
    n = len(x)
    a, z = (torch.rand(n, generator=g) * 2 - 1) * turn, 1 + (torch.rand(n, generator=g) * 2 - 1) * zoom
    table = torch.zeros(n, 2, 3)
    table[:, 0, 0], table[:, 0, 1], table[:, 1, 0], table[:, 1, 1] = z * a.cos(), -z * a.sin(), z * a.sin(), z * a.cos()
    table[:, :, 2] = (torch.rand(n, 2, generator=g) * 2 - 1) * move
    return nn.functional.grid_sample(x, nn.functional.affine_grid(table, list(x.shape), align_corners=False), align_corners=False)
```

```python
def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 25, shaken: bool = False, rate: float = 0.01, seed: int = 0) -> list[float]:
    way = torch.optim.AdamW(net.parameters(), rate)
    steps = rounds * -(-len(y) // 32)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    g, history = torch.Generator().manual_seed(seed), []
    net.train()
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(y), generator=g).split(32):
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(shake(X[part], g) if shaken else X[part]), y[part])
            loss.backward()
            way.step()
            plan.step()
            total += loss.item() * len(part)
        history.append(total / len(y))
    return history
```

```python
@torch.no_grad()
def important(net: nn.Module, x: torch.Tensor, digit: int, size: int = 3) -> torch.Tensor:
    """Covers one small square after another. Where the answer suffers most, there is what the network looks at."""
    net.eval()
    side = x.shape[-1] - size + 1
    covered = x.repeat(side * side, 1, 1, 1)
    for i in range(side * side):
        r, c = divmod(i, side)
        covered[i, :, r : r + size, c : c + size] = 0
    return net(x[None]).softmax(1)[0, digit] - net(covered).softmax(1)[:, digit].view(side, side)
```

| File | What is in it |
| --- | --- |
| [network.py](network.py) | A convolutional network with PyTorch, more examples for free, and a look at what it looks at. |
| [demo.py](demo.py) | Follows a reader of digits that gets shaken pictures, and asks it what it looks at. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_network.py](test_network.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Shaking so hard that the meaning changes | A six turned upside down is a nine |
| Shaking in the exam as well | Only while learning |
| Believing that a network looks where you would look | Check it. There are networks that recognised a wolf by the snow around it. |

## When to use it, and when not

- **Yes:** Photos, whenever there are not enough of them
- **No:** Flipping letters and digits: a mirrored b is a d

## Try it yourself

1. Which changes would be allowed for photos of cats?

   <details><summary>Answer</summary>

   Mirroring, a bit of turning, zooming, and other light. Not upside down.

   </details>

2. The network has 14,474 weights, whatever the size of the sheet. Why?

   <details><summary>Answer</summary>

   The average at the end makes one number of each window, however large the picture is.

   </details>

3. Why does shaking hardly help in the exam with normal digits?

   <details><summary>Answer</summary>

   Because nobody there writes at an angle. It only helps against what really happens.

   </details>

## Sources

- Zeiler and Fergus, *Visualizing and Understanding Convolutional Networks*, 2014, for covering; Lin, Chen and Yan, *Network in Network*, 2014.
- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [02-convolutional-network-v1](../02-convolutional-network-v1): by hand

---

Seeing. [All projects](../../index.md)
