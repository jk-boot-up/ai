# Autoencoder with PyTorch

**All digits on one map, a walk between a one and a zero, and a machine that washes dirty pictures.**

![it knows what digits usually look like](docs/images/dirty-in-clean-out.svg)

With the library, the narrow door gets some more tasks. With only two numbers, we can draw a map on which every digit has a place.

And if dirty pictures go in and clean ones are to come out, the network becomes a washing machine. This idea will later lead to the best painting machines of all.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 390 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **latent space** | the map on which every picture has a place |
| **interpolation** | walking from one place to another, and unpacking on the way |
| **denoising autoencoder** | dirty in, clean out |
| **prior** | an idea of what real pictures look like |
| **noise** | random dirt |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, p points, inner size h | O(p · h + h²) | the same | the same |
| Space for the weights | O(p · h + h²) | the same | the same |
| Cleaning | what it knows: well | strong dirt: it guesses | strange pictures: it paints over them |

## The code

From [door.py](door.py):

```python
class Squeezer(nn.Module):
    def __init__(self, door: int = 12, inner: int = 128, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.pack = nn.Sequential(nn.Linear(64, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, door))
        self.unpack = nn.Sequential(nn.Linear(door, inner), nn.ReLU(), nn.Linear(inner, inner), nn.ReLU(), nn.Linear(inner, 64), nn.Sigmoid())

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.unpack(self.pack(x))
```

```python
def dirty(x: torch.Tensor, how: float, g: torch.Generator) -> torch.Tensor:
    """Sprinkles noise onto the pictures."""
    return (x + how * torch.randn(x.shape, generator=g)).clamp(0, 1)
```

```python
def learn(net: Squeezer, x: torch.Tensor, rounds: int = 60, noise: float = 0.0, rate: float = 0.002, seed: int = 0) -> None:
    """With noise, dirty pictures go in, but the goal is always the clean one."""
    g, way = torch.Generator().manual_seed(seed), torch.optim.Adam(net.parameters(), rate)
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            way.zero_grad()
            nn.functional.mse_loss(net(dirty(x[part], noise, g) if noise else x[part]), x[part]).backward()
            way.step()
```

```python
def off(a: torch.Tensor, b: torch.Tensor) -> float:
    """How far a point is off on average."""
    return (a - b).square().mean(1).sqrt().mean().item()
```

| File | What is in it |
| --- | --- |
| [door.py](door.py) | The narrow door with PyTorch: a map of all digits, and pictures that become clean again. |
| [demo.py](demo.py) | Follows digits onto a map with only two numbers, and then through the dirt. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_door.py](test_door.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Washing again and again | Each time, a few details are lost |
| Trusting a cleaned picture blindly | It shows what is likely, and not what was there. In medicine, that is dangerous. |
| Inventing pictures from random numbers with it | There are gaps on the map. The next project closes them. |

## When to use it, and when not

- **Yes:** Removing noise from pictures and sound
- **Yes:** Drawing maps of data
- **No:** For inventing new pictures

## Try it yourself

1. Why does a clean picture have to be the goal, and not the dirty one?

   <details><summary>Answer</summary>

   Otherwise, it would learn to paint the dirt as well.

   </details>

2. Home of the 0 is at 2 and 0, home of the 3 at -1 and 0. Where does a picture at 1.5 and 0.2 belong?

   <details><summary>Answer</summary>

   To the 0: it is closer.

   </details>

3. Why does the error grow if one washes five times?

   <details><summary>Answer</summary>

   The clean pictures are treated as if they were dirty, and lose their details.

   </details>

## Sources

- Vincent and others, *Extracting and Composing Robust Features with Denoising Autoencoders*, 2008. The digits come with scikit-learn.

## The same, written in another way

- [01-autoencoder-v1](../01-autoencoder-v1): by hand

---

Making pictures. [All projects](../../index.md)
