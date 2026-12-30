# Object Detection

**Not only whether there is a car, but where, how large, and how many. In one single look.**

> **Needs a bigger machine.** Real detectors such as YOLO or RT-DETR work in the same way with 20 to 100 million weights and know 80 kinds of things. Their small versions also run on 8 GB, but training them takes a graphics card with at least 12 GB for some days.

![in which square is the middle of a car?](docs/images/five-questions-for-each-square.svg)

So far, a network said what is in a photo. A camera above a street needs more: where are the cars, how large are they, and are there one or three?

The trick is to cut the photo into squares, and to ask each of them the same five questions. Everything is found in one look, and that is fast enough for a video.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 34 seconds and about 590 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **bounding box** | the frame around a thing: middle, width, height |
| **intersection over union** | the shared area of two boxes, divided by the area of both together |
| **confidence** | how sure the network is |
| **non-maximum suppression** | of several boxes on the same thing, only the surest one stays |
| **precision** | how many of the reports are right |
| **recall** | how many of the cars were found |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one photo | O(points): one look | O(points) | O(points) |
| Keeping the best of k boxes | O(k) | O(k · kept) | O(k²) |
| Two cars in the same square | fine, if they are in different ones | rare | one of them is lost |

## The code

From [street.py](street.py):

```python
class Finder(nn.Module):
    """Three times smaller by half, and then five numbers for each cell of the street."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)

        def part(a: int, b: int) -> list[nn.Module]:
            return [nn.Conv2d(a, b, 3, padding=1), nn.BatchNorm2d(b), nn.ReLU(), nn.MaxPool2d(2)]
        self.body = nn.Sequential(*part(1, 16), *part(16, 32), *part(32, 48), nn.Conv2d(48, 48, 3, padding=1), nn.ReLU(), nn.Conv2d(48, 5, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.body(x)
```

```python
def answers(boxes: list[torch.Tensor]) -> torch.Tensor:
    """What each cell should say: is the middle of a car in me, where exactly, and how large is the car?"""
    t = torch.zeros(len(boxes), 5, CELLS, CELLS)
    for i, found in enumerate(boxes):
        for x, y, w, h in found.tolist():
            c, r = int(x // CELL), int(y // CELL)
            t[i, :, r, c] = torch.tensor([1, x / CELL - c, y / CELL - r, w / SIZE, h / SIZE])
    return t
```

```python
def overlap(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """For every box of a and every box of b: the shared area, divided by the area of both together."""
    (ax, ay, aw, ah), (bx, by, bw, bh) = a[:, None].unbind(2), b[None].unbind(2)
    w = (torch.minimum(ax + aw / 2, bx + bw / 2) - torch.maximum(ax - aw / 2, bx - bw / 2)).clamp(0)
    h = (torch.minimum(ay + ah / 2, by + bh / 2) - torch.maximum(ay - ah / 2, by - bh / 2)).clamp(0)
    return w * h / (aw * ah + bw * bh - w * h)
```

```python
def only_the_best(boxes: torch.Tensor, sure: torch.Tensor, most: float = 0.3) -> list[int]:
    """If several boxes lie on the same car, only the surest one stays."""
    kept: list[int] = []
    for i in sure.argsort(descending=True).tolist():
        if not kept or overlap(boxes[i][None], boxes[kept]).max() < most:
            kept.append(i)
    return kept
```

```python
def check(net: nn.Module, X: torch.Tensor, truth: list[torch.Tensor], least: float = 0.5, enough: float = 0.5) -> tuple[float, float]:
    """The share of the reported boxes that are cars, and the share of the cars that were found. Every car counts only once."""
    hits = reported = cars = 0
    for x, t in zip(X, truth, strict=True):
        boxes, _ = find(net, x, least)
        reported, cars = reported + len(boxes), cars + len(t)
        free = set(range(len(t)))
        for b in boxes:
            o = overlap(b[None], t)[0]
            best = max(free, key=lambda j: o[j].item(), default=None)
            if best is not None and o[best] >= enough:
                hits += 1
                free.remove(best)
    return hits / max(reported, 1), hits / cars
```

| File | What is in it |
| --- | --- |
| [street.py](street.py) | Finds cars in a street: where they are, how large they are, and how sure the network is. |
| [demo.py](demo.py) | Follows a camera above a street that must find every car. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_street.py](test_street.py) | Tests of the parts and of the finder. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Nearly all squares are empty, so the network always says no | Let the squares with a car count more |
| Asking empty squares where the car is | Only ask those that have one |
| Counting two boxes on the same car as two hits | Every car counts once. The rest are false alarms. |

## When to use it, and when not

- **Yes:** Counting, finding, following: cars, people, screws, cells
- **No:** If you only want to know whether there is something in the photo at all

## Try it yourself

1. Two boxes of 10 by 10 are moved by half against each other. How well do they fit?

   <details><summary>Answer</summary>

   50 shared, 150 together: 0.33.

   </details>

2. Would you choose 10% or 95% for an emergency brake?

   <details><summary>Answer</summary>

   A low one. A false alarm is better than an accident.

   </details>

3. What happens if the middles of two cars lie in the same square?

   <details><summary>Answer</summary>

   Only one of them can be reported. Real detectors use finer squares, or several boxes for each.

   </details>

## Sources

- Redmon and others, *You Only Look Once*, 2016.

---

Seeing. [All projects](../../index.md)
