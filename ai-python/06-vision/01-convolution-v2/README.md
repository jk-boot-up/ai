# Convolution with PyTorch

**Sixteen windows slide over a colour photo at the same time. And one secret window is found out.**

![learned from the photo before and after](docs/images/a-secret-window.svg)

In the library, many windows work at once, and they see all colours. The most important step comes next: we no longer choose the weights. They are learned from examples.

You also learn to work out the size of the results, how far a single answer can see, and how to save most of the weights.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 390 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **channel** | a colour, or later the answers of one window |
| **receptive field** | how large a piece of the photo one answer depends on |
| **dilation** | a window with gaps, that sees further with the same weights |
| **depthwise convolution** | each window looks at only one channel |
| **1 by 1 convolution** | mixes the channels, point by point |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Weights, window k by k, a channels in, b out | split: a·k² + a·b | a·b·k² | a·b·k² |
| Time, n points | O(n · weights) | O(n · weights) | O(n · weights) |
| How far L windows of 3 see | 2·L + 1 | with shrinking: doubles each time | 2·L + 1 |

## The code

From [window.py](window.py):

```python
def out_size(n: int, window: int, stride: int = 1, edge: int = 0, gap: int = 1) -> int:
    """How many places a window has along one side."""
    return (n + 2 * edge - gap * (window - 1) - 1) // stride + 1
```

```python
def learn_window(before: torch.Tensor, after: torch.Tensor, steps: int = 300, seed: int = 0) -> tuple[torch.Tensor, float]:
    """Somebody has changed a photo with a secret window. Finds the window from the photo before and after."""
    torch.manual_seed(seed)
    window = nn.Conv2d(1, 1, 3, bias=False)
    way = torch.optim.Adam(window.parameters(), 0.05)
    for _ in range(steps):
        way.zero_grad()
        loss = nn.functional.mse_loss(window(before), after)
        loss.backward()
        way.step()
    return window.weight.detach()[0, 0], loss.item()
```

```python
def sees(layers: nn.Sequential, size: int = 64) -> int:
    """How wide a piece of the photo one single answer in the middle depends on. Found by asking for the slopes."""
    x = torch.zeros(1, 1, size, size, requires_grad=True)
    y = layers(x)
    y[0, 0, y.shape[2] // 2, y.shape[3] // 2].backward()
    used = x.grad[0, 0].abs().sum(0).nonzero()
    return int(used.max() - used.min()) + 1
```

```python
def chain(windows: int, size: int = 3, shrink: bool = False) -> nn.Sequential:
    """Several windows, one after another, all of whose weights are 1."""
    parts: list[nn.Module] = []
    for _ in range(windows):
        layer = nn.Conv2d(1, 1, size, padding=size // 2)
        nn.init.ones_(layer.weight)
        parts.append(layer)
        if shrink:
            parts.append(nn.AvgPool2d(2))
    return nn.Sequential(*parts)
```

| File | What is in it |
| --- | --- |
| [window.py](window.py) | The sliding window with PyTorch: many windows at once, colours, and windows that are learned from examples. |
| [demo.py](demo.py) | Follows sixteen windows over a colour photo, and finds out a secret window. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_window.py](test_window.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Colours at the end: rows, columns, colours | PyTorch wants examples, colours, rows, columns |
| The size does not fit | Use the formula: (n + 2·border - window) / step + 1, rounded down |
| One large window in place of several small ones | Two of size 3 see as far as one of 5, but with fewer weights and one more bend |

## When to use it, and when not

- **Yes:** As the first layers for everything that has neighbours: photos, sound, time series
- **No:** When far apart points matter from the start

## Try it yourself

1. 32 colours in, 64 windows of 3 by 3. How many weights are there?

   <details><summary>Answer</summary>

   32·64·9 + 64 = 18,496.

   </details>

2. A photo has 160 columns, the window is 3 wide, the border 1, the step 2. What comes out?

   <details><summary>Answer</summary>

   80 columns.

   </details>

3. How far do three small windows in a row see?

   <details><summary>Answer</summary>

   7 points.

   </details>

## Sources

- The photo "China" is by the user ultraorange_raf, licence CC BY 2.0, and comes with scikit-learn.
- Chollet, *Xception*, 2017, and Howard and others, *MobileNets*, 2017, for the split form.

## The same, written in another way

- [01-convolution-v1](../01-convolution-v1): by hand

---

Seeing. [All projects](../../index.md)
