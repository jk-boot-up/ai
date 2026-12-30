# Video and World Models

**Somebody throws you a ball, and you know where it will be. In your head, a little film runs ahead. Can a network do that, too?**

> **Needs a bigger machine.** Models that paint real films learn from millions of hours of video on thousands of graphics chips. Playing with a small finished one needs a graphics chip with about 24 GB.

![in the dream, there are walls, too](docs/images/dream-on.svg)

We all carry a small world in our heads. It tells us that a glass will fall if we push it over the edge, before it happens.

Here, a network watches short films of a ball that bounces off walls. Nobody explains any physics to it. Then it closes its eyes, and dreams on. In its dreams, it can even try out what would happen if it did this or that.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 20 seconds and about 350 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **world model** | a network that can guess what happens next |
| **video prediction** | painting the next picture |
| **rollout** | dreaming on for several steps |
| **latent state** | what it remembers, without painting it |
| **planning** | trying things out in the dream, and only then doing them |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one step of the dream, w weights | O(w) | O(w) | O(w) |
| Time for a plan, d dreams with s steps | O(d · s · w) | O(d · s · w) | O(d · s · w) |
| Error after s steps | grows slowly | grows | grows quickly, if dreaming was never practised |

## The code

From [world.py](world.py):

```python
def film(n: int, length: int, seed: int = 0) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """A ball flies through a room, and bounces off the walls. Somebody may push it: left, right, or not at all.
    Returns the pictures (n, length, dots), the pushes, and where the ball really is."""
    g = torch.Generator().manual_seed(seed)
    place, speed = torch.rand(n, 2, generator=g) * 7 + 2, torch.rand(n, 2, generator=g) * 1.6 - 0.8
    push = torch.randint(-1, 2, (n, length), generator=g) * (torch.rand(n, length, generator=g) < 0.3)
    where = []
    for t in range(length):
        where.append(place)
        speed = torch.stack([(speed[:, 0] + 0.35 * push[:, t]).clamp(-1, 1), speed[:, 1]], 1)
        place = place + speed
        out = (place < 1.5) | (place > SIZE - 2.5)
        speed = torch.where(out, -speed, speed)
        place = torch.where(place < 1.5, 3 - place, torch.where(place > SIZE - 2.5, 2 * (SIZE - 2.5) - place, place))
    where = torch.stack(where, 1)
    return paint(where), push.float(), where
```

```python
def paint(where: torch.Tensor) -> torch.Tensor:
    """Draws a soft ball at each place."""
    at = torch.arange(SIZE, dtype=torch.float32)
    x, y = where[..., 0, None], where[..., 1, None]
    across, down = (-((at - x) ** 2) / 1.2).exp(), (-((at - y) ** 2) / 1.2).exp()
    return (down[..., :, None] * across[..., None, :]).flatten(-2)
```

```python
def find(picture: torch.Tensor) -> torch.Tensor:
    """Where is the ball in this picture? The middle of everything that is bright."""
    p = picture.clamp_min(0).unflatten(-1, (SIZE, SIZE)) ** 2
    p = p / p.sum((-2, -1), keepdim=True).clamp_min(1e-6)
    at = torch.arange(SIZE, dtype=torch.float32)
    return torch.stack([(p.sum(-2) * at).sum(-1), (p.sum(-1) * at).sum(-1)], -1)
```

```python
class World(nn.Module):
    """Eye: a picture becomes a few numbers. Memory: what has happened so far, and what somebody does. Hand: draws the next picture."""

    def __init__(self, memory: int = 96, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.eye = nn.Sequential(nn.Linear(SIZE * SIZE, 128), nn.ReLU(), nn.Linear(128, 32))
        self.memory = nn.GRUCell(33, memory)
        self.hand = nn.Sequential(nn.Linear(memory, 128), nn.ReLU(), nn.Linear(128, SIZE * SIZE))

    def forward(self, seen: torch.Tensor, push: torch.Tensor, more: int = 0) -> torch.Tensor:
        """Watches the pictures, and guesses the next one each time. After that, it dreams on for `more` steps: it takes its own guess for the real picture.
        `push` holds the pushes for all steps, also for those of the dream."""
        h, out = torch.zeros(len(seen), self.memory.hidden_size), []
        for t in range(seen.shape[1] + more):
            x = seen[:, t] if t < seen.shape[1] else out[-1]
            h = self.memory(torch.cat([self.eye(x), push[:, t, None]], 1), h)
            out.append(self.hand(h).softmax(1) * BRIGHT)      # shares: where could the ball be?
        return torch.stack(out, 1)
```

```python
def learn(net: World, steps: int = 900, dream: bool = True, rate: float = 0.003) -> None:
    """Watches films. With `dream`, it also practises going on by itself for several steps."""
    way = torch.optim.AdamW(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for i in range(steps):
        see, more = (5, 7) if dream and i > steps // 3 else (11, 0)
        x, push, _ = film(64, 13, seed=1000 + i)
        guess = net(x[:, :see], push, more)
        way.zero_grad()
        (-(x[:, 1 : guess.shape[1] + 1] * (guess + 1e-6).log()).sum(2).mean()).backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        way.step()
        plan.step()
```

```python
@torch.no_grad()
def off(net: World, more: int, see: int = 5, n: int = 200) -> list[float]:
    """How many dots is the dreamed ball away from the real one, after each step of the dream?"""
    x, push, where = film(n, see + more + 1, seed=1)
    guess = find(net(x[:, :see], push, more)[:, see - 1 : see - 1 + more])
    return (guess - where[:, see : see + more]).norm(dim=2).mean(0).tolist()
```

```python
@torch.no_grad()
def straight_on(more: int, see: int = 5, n: int = 200) -> list[float]:
    """For comparison: the ball simply goes on as it did last, and knows neither walls nor pushes."""
    _, _, where = film(n, see + more + 1, seed=1)
    speed = where[:, see - 1] - where[:, see - 2]
    guess = where[:, see - 1, None] + speed[:, None] * torch.arange(1, more + 1)[None, :, None]
    return (guess - where[:, see : see + more]).norm(dim=2).mean(0).tolist()
```

```python
@torch.no_grad()
def plan_ahead(net: World, seen: torch.Tensor, before: torch.Tensor, goal: float, more: int = 6, tries: int = 200, seed: int = 0) -> torch.Tensor:
    """Dreams through many different sequences of pushes, and chooses the one after which the ball is closest to the goal (measured from left to right)."""
    g = torch.Generator().manual_seed(seed)
    ideas = torch.randint(-1, 2, (tries, more), generator=g).float()
    ideas[0] = 0
    end = find(net(seen.expand(tries, -1, -1), torch.cat([before.expand(tries, -1), ideas], 1), more)[:, -1])[:, 0]
    return ideas[(end - goal).abs().argmin()]
```

```python
def really(where: torch.Tensor, speed: torch.Tensor, push: torch.Tensor) -> torch.Tensor:
    """What would really happen after these pushes?"""
    x, v = where.clone(), speed.clone()
    for p in push:
        v[0] = (v[0] + 0.35 * p).clamp(-1, 1)
        x = x + v
        for k in range(2):
            if x[k] < 1.5:
                x[k], v[k] = 3 - x[k], -v[k]
            elif x[k] > SIZE - 2.5:
                x[k], v[k] = 2 * (SIZE - 2.5) - x[k], -v[k]
    return x
```

| File | What is in it |
| --- | --- |
| [world.py](world.py) | Guessing what happens next in a small world: a network watches short films of a ball, and then dreams on by itself. |
| [demo.py](demo.py) | Follows a network that watches a ball, and then closes its eyes. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_world.py](test_world.py) | Tests of the small world. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Testing only the next picture | One step is easy. Whether it has understood the world only shows after many. |
| Trusting the dream for too long | Small mistakes grow. Open your eyes from time to time, and plan anew. |
| Believing that it knows the laws of nature | It knows what it has seen. Something new can surprise it completely. |

## When to use it, and when not

- **Yes:** Robots, self-driving cars, games: wherever trying things out for real is expensive or dangerous
- **No:** If the rules are known exactly: then calculate them

## Try it yourself

1. Why is always straight on so bad after 12 steps?

   <details><summary>Answer</summary>

   It knows no walls. By then, the ball has long bounced off.

   </details>

2. How many steps does the network dream for a plan with 200 dreams of 6 steps?

   <details><summary>Answer</summary>

   1,200.

   </details>

3. After one step, it is 0.1 dots off, and after twelve 1.6. Why does it grow?

   <details><summary>Answer</summary>

   Each guess builds on the one before, together with its mistakes.

   </details>

## Sources

- Ha and Schmidhuber, *World Models*, 2018; Hafner and others, *Mastering Diverse Domains through World Models*, 2023.

---

Hearing, seeing and speaking. [All projects](../../index.md)
