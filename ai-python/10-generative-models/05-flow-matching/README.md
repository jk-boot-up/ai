# Flow Matching

**Why take detours? Draw a straight line from the noise to the picture, and learn only the direction.**

![the average of all directions](docs/images/stand-on-the-line-and-ask.svg)

Diffusion with its fog levels and shares is quite complicated. There is a simpler way, and it is even better: straight lines.

The network learns to answer only one question: I am here, so in which direction do I have to go? Most new painting machines work like this.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 25 seconds and about 450 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **flow matching** | learning the direction from the noise to the picture |
| **velocity** | the direction, and how fast |
| **rectified flow** | ways that have been made straight |
| **reflow** | learning once more from your own ways |
| **Euler step** | ask for the direction, take a step, and ask again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, k steps, w weights | O(w), with straight ways | O(k · w) | O(k · w) |
| Space | O(w) | O(w) | O(w) |
| Clear pictures | a few steps: most | one step after straightening: many | one step before that: none |

## The code

From [straight.py](straight.py):

```python
class Painter(nn.Module):
    """Gets a picture and a time, and says something about each of the 64 points."""

    def __init__(self, inner: int = 256, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.time = nn.Linear(16, inner)
        self.first, self.last = nn.Linear(64, inner), nn.Linear(inner, 64)
        self.blocks = nn.ModuleList(nn.Sequential(nn.LayerNorm(inner), nn.Linear(inner, inner), nn.SiLU(), nn.Linear(inner, inner)) for _ in range(3))

    def forward(self, z: torch.Tensor, t: torch.Tensor) -> torch.Tensor:
        """The time, 0 to 1, becomes the hands of several clocks."""
        angle = t[:, None] * 2.0 ** torch.arange(8) * 1.5
        h = self.first(z) + self.time(torch.cat([angle.sin(), angle.cos()], 1))
        for b in self.blocks:
            h = h + b(h)
        return self.last(h)
```

```python
def learn(net: Painter, x: torch.Tensor, rounds: int = 250, rate: float = 0.002) -> list[float]:
    """Draws a straight line from a random point to a picture, stands somewhere on it, and asks: in which direction does it go?"""
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds)
    x = 2 * x - 1
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x)).split(128):
            t, start = torch.rand(len(part)), torch.randn(len(part), 64)
            here = (1 - t[:, None]) * start + t[:, None] * x[part]
            way.zero_grad()
            loss = (net(here, t) - (x[part] - start)).square().mean()
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        plan.step()
        history.append(total / len(x))
    return history
```

```python
@torch.no_grad()
def walk(net: Painter, z: torch.Tensor, steps: int) -> list[torch.Tensor]:
    """Asks for the direction, takes a step, and asks again."""
    way = [z]
    for i in range(steps):
        way.append(way[-1] + net(way[-1], torch.full((len(z),), i / steps)) / steps)
    return way
```

```python
def detour(way: list[torch.Tensor]) -> float:
    """How much longer is the way than the straight line from the start to the end? 1 is perfectly straight."""
    length = sum((b - a).norm(dim=1) for a, b in zip(way, way[1:], strict=False))
    return (length / (way[-1] - way[0]).norm(dim=1)).mean().item()
```

```python
def again(old: Painter, rounds: int = 120, pairs: int = 4000, rate: float = 0.001) -> Painter:
    """Reflow: walks with the finished network, remembers start and end, and learns the straight lines between exactly these pairs."""
    start = noise(pairs, 77)
    end = walk(old, start, 30)[-1]
    net = Painter()
    net.load_state_dict(old.state_dict())
    way = torch.optim.AdamW(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, rounds)
    for _ in range(rounds):
        for part in torch.randperm(pairs).split(256):
            t = torch.rand(len(part))
            a, b = start[part], end[part]
            way.zero_grad()
            (net((1 - t[:, None]) * a + t[:, None] * b, t) - (b - a)).square().mean().backward()
            way.step()
        plan.step()
    return net
```

| File | What is in it |
| --- | --- |
| [straight.py](straight.py) | The straight way from noise to a picture: a network learns only in which direction to go. |
| [demo.py](demo.py) | Follows random points on their way to becoming digits, first with detours, and then nearly straight. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_straight.py](test_straight.py) | Tests of the straight way. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Expecting the error to go down to zero | At every place, many lines cross. Nobody can know which one is meant. |
| Giant steps on a curved way | You leave the way. Take more steps, or straighten it. |
| Straightening from a bad network | It learns from its own pictures, and so from its own mistakes |

## When to use it, and when not

- **Yes:** As the first choice for new picture, sound and video models
- **No:** Nothing speaks against it. If a good diffusion model already exists, you can keep it.

## Try it yourself

1. A line goes from -1 to 3. Where are you after a quarter of the way, and what is the direction?

   <details><summary>Answer</summary>

   At 0, and the direction is +4.

   </details>

2. The way is 1.00 times as long as a straight line. How many steps are needed?

   <details><summary>Answer</summary>

   One, in theory.

   </details>

3. Why can you walk back from a digit to its noise?

   <details><summary>Answer</summary>

   Nothing is random on the way. At every place, there is exactly one direction.

   </details>

## Sources

- Lipman and others, *Flow Matching for Generative Modeling*, 2023; Liu, Gong and Liu, *Flow Straight and Fast*, 2023. The digits come with scikit-learn.

---

Making pictures. [All projects](../../index.md)
