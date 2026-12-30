# Variational Autoencoder

**If every digit is a little cloud and not a point, there are no gaps on the map. Then you can point anywhere, and get a digit.**

![no hand has ever written them](docs/images/digits-that-nobody-ever-wrote.svg)

The narrow door gave us a map with gaps. Whoever pointed at it blindly got a blot.

This project closes the gaps. Every picture is packed into a small cloud, and all the clouds are pulled together gently in the middle. After that, ninety-six of a hundred invented pictures are real digits, which nobody ever wrote.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 12 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **variational autoencoder** | a squeezer that packs into clouds |
| **sampling** | taking a random place, and unpacking it |
| **KL divergence** | how far a cloud is from the one in the middle |
| **generative model** | a model that can invent new things |
| **trade-off** | you cannot have everything: exact pictures and a tidy map |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to invent one picture, p points, inner size h | O(h² + h · p) | the same | the same |
| Space | O(weights) | O(weights) | O(weights) |
| Invented pictures | good balance: nearly all clear | too little order: gaps | too much order: all the same grey |

## The code

From [invent.py](invent.py):

```python
class Inventor(nn.Module):
    """Does not pack a picture into a point, but into a small cloud. `tidy` says how strictly all clouds are pulled to the middle; 0 is a normal squeezer."""

    def __init__(self, door: int = 10, inner: int = 192, tidy: float = 0.15, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.door, self.tidy = door, tidy
        self.pack = nn.Sequential(nn.Linear(64, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 2 * door))
        self.unpack = nn.Sequential(nn.Linear(door, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 64), nn.Sigmoid())

    def cloud(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """The middle of the cloud, and the logarithm of its width."""
        return self.pack(x).chunk(2, 1)

    def loss(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """How far off is the picture, and how far are the clouds from the one at the middle with width 1?"""
        middle, width = self.cloud(x)
        code = middle + width.exp() * torch.randn_like(middle) if self.tidy else middle
        off = (self.unpack(code) - x).square().sum(1).mean()
        order = (0.5 * (middle**2 + (2 * width).exp() - 1) - width).sum(1).mean()
        return off, order

    @torch.no_grad()
    def invent(self, n: int, seed: int = 0) -> torch.Tensor:
        """Throws a dice for a place on the map, and unpacks it."""
        return self.unpack(torch.randn(n, self.door, generator=torch.Generator().manual_seed(seed)))
```

```python
def cloud(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """The middle of the cloud, and the logarithm of its width."""
    return self.pack(x).chunk(2, 1)
```

```python
def loss(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """How far off is the picture, and how far are the clouds from the one at the middle with width 1?"""
    middle, width = self.cloud(x)
    code = middle + width.exp() * torch.randn_like(middle) if self.tidy else middle
    off = (self.unpack(code) - x).square().sum(1).mean()
    order = (0.5 * (middle**2 + (2 * width).exp() - 1) - width).sum(1).mean()
    return off, order
```

```python
@torch.no_grad()
def invent(self, n: int, seed: int = 0) -> torch.Tensor:
    """Throws a dice for a place on the map, and unpacks it."""
    return self.unpack(torch.randn(n, self.door, generator=torch.Generator().manual_seed(seed)))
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

```python
def learn(net: Inventor, x: torch.Tensor, rounds: int = 100, rate: float = 0.002) -> None:
    way = torch.optim.Adam(net.parameters(), rate)
    plan = torch.optim.lr_scheduler.CosineAnnealingLR(way, rounds)
    for _ in range(rounds):
        for part in torch.randperm(len(x)).split(64):
            way.zero_grad()
            off, order = net.loss(x[part])
            (off + net.tidy * order).backward()
            way.step()
        plan.step()
```

| File | What is in it |
| --- | --- |
| [invent.py](invent.py) | Digits that nobody ever wrote: a squeezer whose map has no gaps. |
| [demo.py](demo.py) | Follows a machine that packs digits into little clouds, and then invents its own. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_invent.py](test_invent.py) | Tests of the inventor and the judge. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Pulling too hard to the middle | Then all clouds lie on top of each other, and nobody can tell what was packed |
| Not pulling at all | Then the clouds shrink to points, and the gaps are back |
| Throwing the dice without a trick | Take the middle plus width times chance. Then the blame can flow back through it. |

## When to use it, and when not

- **Yes:** Inventing similar things, walking between pictures, and as the first stage of large picture models
- **No:** If the pictures have to be very sharp: they are always a little soft

## Try it yourself

1. The middle is 1.0, the width 0.2, and the dice show -1.5. Which place is it?

   <details><summary>Answer</summary>

   1.0 + 0.2 · (-1.5) = 0.7.

   </details>

2. Why do clouds close the gaps?

   <details><summary>Answer</summary>

   Each one covers an area, and everything in it has to make sense.

   </details>

3. How do we check that it does not simply copy?

   <details><summary>Answer</summary>

   By measuring the distance to all digits in the book.

   </details>

## Sources

- Kingma and Welling, *Auto-Encoding Variational Bayes*, 2014. The digits come with scikit-learn.

---

Making pictures. [All projects](../../index.md)
