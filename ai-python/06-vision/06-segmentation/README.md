# Segmentation

**Is this point road or not? For every single point. Look from far away, and then draw exactly.**

> **Needs a bigger machine.** On photos of a real camera with 2,000 by 1,000 points, the same network needs about 30 million weights, and a graphics card with at least 16 GB for the training.

![down to understand, up to draw](docs/images/look-from-far-away.svg)

A frame around a car is enough for counting. But a road does not fit into a frame. A self-driving car must know for each point of its camera whether it can drive there.

The network looks at the photo smaller and smaller, to understand the whole. Then it draws the answer larger and larger, and bridges bring back the fine details.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 20 seconds and about 620 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **semantic segmentation** | a kind for every point of the photo |
| **mask** | a picture that says yes or no for every point |
| **encoder** | the way down: smaller, and more meaning |
| **decoder** | the way up: larger, and more exact |
| **skip connection, or bridge** | brings the fine details from the way down over to the way up |
| **U-Net** | this network, named after its shape |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n points | O(n) | O(n) | O(n) |
| Space while learning | O(n · width) | O(n · width) | O(n · width): the first, large layers need the most |
| At the edge | with bridges: sharp | a few points off | without bridges: blurred |

## The code

From [road.py](road.py):

```python
class Painter(nn.Module):
    """Down: smaller and smaller, to see the whole. Up: larger again, to draw. The bridges bring back the fine details."""

    def __init__(self, bridges: bool = True, width: int = 8, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.bridges, w = bridges, width
        self.down = nn.ModuleList([pair(1, w), pair(w, 2 * w), pair(2 * w, 4 * w)])
        self.bottom = pair(4 * w, 4 * w)
        self.up = nn.ModuleList([pair(8 * w, 2 * w), pair(4 * w, w), pair(2 * w, w)])
        self.answer = nn.Conv2d(w, 1, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        fine = []
        for d in self.down:
            x = d(x)
            fine.append(x)
            x = nn.functional.max_pool2d(x, 2)
        x = self.bottom(x)
        for u in self.up:
            x, kept = nn.functional.interpolate(x, scale_factor=2), fine.pop()
            x = u(torch.cat([x, kept if self.bridges else torch.zeros_like(kept)], 1))
        return self.answer(x)
```

```python
class OnlyLight(nn.Module):
    """Decides about each point only from its own brightness."""

    def __init__(self) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.net = nn.Sequential(nn.Conv2d(1, 16, 1), nn.ReLU(), nn.Conv2d(16, 16, 1), nn.ReLU(), nn.Conv2d(16, 1, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)
```

```python
def fit(said: torch.Tensor, true: torch.Tensor) -> float:
    """The road that both agree on, divided by everything that one of them calls road."""
    true = true > 0
    return ((said & true).sum() / (said | true).sum().clamp(1)).item()
```

```python
def border(true: torch.Tensor) -> torch.Tensor:
    """The points right next to the edge of the road, where it is hard."""
    t = (true > 0).float()
    return nn.functional.max_pool2d(t, 3, 1, 1) != -nn.functional.max_pool2d(-t, 3, 1, 1)
```

| File | What is in it |
| --- | --- |
| [road.py](road.py) | Which points of a photo are road? A network that first looks from far away, and then draws exactly. |
| [demo.py](demo.py) | Follows a car that must know for every point of its camera whether it is road. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_road.py](test_road.py) | Tests of the painter. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only counting the points that are right | If three quarters are not road, "never road" is already 75% right. Measure the fit. |
| The size of the photo cannot be halved several times | Take a size that can be divided by 8, or add a border |
| Bridges without enough depth | Then it sees the edges, but does not know which side the road is on |

## When to use it, and when not

- **Yes:** Roads, organs in X-rays, fields on satellite photos, cutting people out of a video
- **No:** If a frame or a simple yes is enough: every point needs a label, and that is expensive

## Try it yourself

1. The network says 10 points are road, truly there are 12, and 8 are in both. How well does it fit?

   <details><summary>Answer</summary>

   8 / (10 + 12 - 8) = 0.57.

   </details>

2. Why does brightness alone not work here?

   <details><summary>Answer</summary>

   The sky is exactly as grey as the road.

   </details>

3. What do the bridges carry?

   <details><summary>Answer</summary>

   The large, exact pictures from the way down, before they were made smaller.

   </details>

## Sources

- Ronneberger, Fischer and Brox, *U-Net*, 2015; Long, Shelhamer and Darrell, 2015.

---

Seeing. [All projects](../../index.md)
