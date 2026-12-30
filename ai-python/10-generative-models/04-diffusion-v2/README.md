# Diffusion with PyTorch

**A network learns only one thing: which part of this is fog? After that, digits appear out of pure noise.**

> **Needs a bigger machine.** The large painting machines have billions of weights, and were trained with hundreds of millions of pictures on hundreds of graphics chips. Ready-made small ones run on a computer with 8 GB, but slowly.

![it sees something in the noise, and it appears](docs/images/out-of-the-fog.svg)

This is how the well-known painting machines work, only much smaller. A network gets a foggy picture, and says which part of it is fog.

The training is calm: one single error, which gets smaller and smaller. No duel, and no expert. That is why this method has replaced the forger and the expert in most places.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 13 seconds and about 430 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **diffusion model** | paints by taking noise away step by step |
| **noise prediction** | the network says what the fog was |
| **time step** | how thick the fog is; the network is told that |
| **schedule** | how much picture and how much fog there is at which time |
| **sampler** | the way back: how to go from step to step |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, k steps, w weights | O(k · w) | O(k · w) | O(k · w) |
| Space | O(w) | O(w) | O(w) |
| Clear pictures | a few steps are enough here | large pictures: 20 to 50 steps | one step: only a blur |

## The code

From [fog.py](fog.py):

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
def share(t: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """At time 0 there is only the picture, and at time 1 only fog. In between, both of them are mixed: how much of each?"""
    return (t * torch.pi / 2).cos()[:, None], (t * torch.pi / 2).sin()[:, None]
```

```python
def learn(net: Painter, x: torch.Tensor, rounds: int = 250, rate: float = 0.002) -> list[float]:
    """Mixes a picture with fog, and asks: what was the fog? Returns the errors."""
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=rounds)
    x = 2 * x - 1                                       # from -1 (white) to 1 (black)
    for _ in range(rounds):
        total = 0.0
        for part in torch.randperm(len(x)).split(128):
            t, noise = torch.rand(len(part)), torch.randn(len(part), 64)
            a, b = share(t)
            way.zero_grad()
            loss = (net(a * x[part] + b * noise, t) - noise).square().mean()
            loss.backward()
            way.step()
            total += loss.item() * len(part)
        plan.step()
        history.append(total / len(x))
    return history
```

```python
@torch.no_grad()
def paint(net: Painter, n: int, steps: int = 40, seed: int = 0) -> list[torch.Tensor]:
    """Begins with pure fog. Each time: which part is fog? Take it away, look at the picture behind it, and add a bit less fog again."""
    z, way = torch.randn(n, 64, generator=torch.Generator().manual_seed(seed)), []
    times = torch.linspace(0.99, 0, steps + 1)
    for now, then in zip(times, times[1:], strict=False):
        (a, b), (c, d) = share(now[None]), share(then[None])
        noise = net(z, now.expand(n))
        picture = ((z - b * noise) / a).clamp(-1, 1)
        noise = (z - a * picture) / b
        z = c * picture + d * noise
        way.append((z + 1) / 2)
    return way
```

```python
class Judge:
    """A strict judge with a file of real digits. A picture counts as clear if it is as close to its most similar real one as real ones are to each other."""

    def __init__(self, x: torch.Tensor, y: torch.Tensor) -> None:
        self.x, self.y = x, y
        d = torch.cdist(x, x).fill_diagonal_(torch.inf)
        self.usual = d.min(1).values.quantile(0.9)

    def sees(self, z: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """For each picture: is it clear, and which digit is it most similar to?"""
        d = torch.cdist(z, self.x).min(1)
        return d.values < self.usual, self.y[d.indices]

    def report(self, z: torch.Tensor) -> tuple[float, int]:
        """The share of clear pictures, and how many different digits are among them (at least one in a hundred)."""
        clear, which = self.sees(z)
        return clear.float().mean().item(), int((torch.bincount(which[clear], minlength=10) >= len(z) / 100).sum())
```

| File | What is in it |
| --- | --- |
| [fog.py](fog.py) | Takes noise away from pictures, with PyTorch: a network learns to say which part of a foggy picture is fog. |
| [demo.py](demo.py) | Follows digits into the fog, and new ones out of it. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_fog.py](test_fog.py) | Tests of the fog. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Not telling the network how thick the fog is | Then it does not know how much to take away |
| Pictures from 0 to 1 | Take -1 to 1, so that picture and fog are of about the same size |
| Stopping before the end | The last bit of fog makes the difference between a blur and a digit |

## When to use it, and when not

- **Yes:** Pictures, sound, videos, and new molecules
- **No:** If a picture must be ready in a flash: many steps take time

## Try it yourself

1. A foggy point is 0.5, made of 0.8 times picture and 0.6 times fog. The fog was -0.5. What was the picture?

   <details><summary>Answer</summary>

   (0.5 + 0.3) / 0.8 = 1.0.

   </details>

2. Why are no copies among them?

   <details><summary>Answer</summary>

   The network cannot remember everything. It has only understood what digits look like.

   </details>

3. Why are the pictures not clear before the end?

   <details><summary>Answer</summary>

   There is still fog in them, and the judge does not accept that.

   </details>

## Sources

- Ho, Jain and Abbeel, *Denoising Diffusion Probabilistic Models*, 2020; Song, Meng and Ermon, *Denoising Diffusion Implicit Models*, 2021. The digits come with scikit-learn.

## The same, written in another way

- [04-diffusion-v1](../04-diffusion-v1): by hand

---

Making pictures. [All projects](../../index.md)
