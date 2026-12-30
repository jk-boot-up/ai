# Pictures from Words

**A blue square at the bottom left. The painter has never seen one, but it knows what blue is, and what a square is.**

> **Needs a bigger machine.** The large ones have billions of weights, a language model for reading the wish, and have seen hundreds of millions of pictures. To train one takes hundreds of graphics chips. To use a small ready-made one, 8 GB are just enough.

![put together from what it knows](docs/images/something-it-has-never-seen.svg)

This is the last project about creating pictures, and everything comes together here: words that become numbers, and noise that becomes a picture.

The painter reads your wish at every step. And it can do something astonishing: put things together that it has never seen together before.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 14 seconds and about 350 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **text-to-image** | a picture from a description |
| **conditioning** | the wish, which the painter reads at every step |
| **guidance** | how strictly it follows the wish |
| **compositionality** | putting known things together in a new way |
| **prompt** | the description that you type in |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, k steps, w weights | O(k · w) | O(2 · k · w), because it asks twice | the same |
| Space | O(w) | O(w) | O(w) |
| Does it obey | known words in a familiar form: yes | new combinations: yes, after enough examples | words it has never read: no |

## The code

From [wish.py](wish.py):

```python
def picture(w: Wish) -> torch.Tensor:
    """The clean picture for a wish: 9 by 9 points with three colours, on white."""
    x, (r, c) = torch.ones(SIDE, SIDE, 3), PLACES[w[2]]
    shape = torch.tensor([[int(v) for v in row] for row in SHAPES[w[1]]], dtype=torch.bool)
    x[r : r + 4, c : c + 4][shape] = torch.tensor(COLOURS[w[0]])
    return x.flatten()
```

```python
class Painter(nn.Module):
    """Reads the wish, and says at every moment in which direction the picture has to change."""

    def __init__(self, inner: int = 256, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.wish = nn.Embedding(len(WORDS), 32), nn.Linear(7 * 32, inner)
        self.time, self.first, self.last = nn.Linear(16, inner), nn.Linear(POINTS, inner), nn.Linear(inner, POINTS)
        self.blocks = nn.ModuleList(nn.Sequential(nn.LayerNorm(inner), nn.Linear(inner, inner), nn.SiLU(), nn.Linear(inner, inner)) for _ in range(3))

    def forward(self, z: torch.Tensor, t: torch.Tensor, words: torch.Tensor) -> torch.Tensor:
        angle = t[:, None] * 2.0 ** torch.arange(8) * 1.5
        told = self.wish(self.words(words).flatten(1)) + self.time(torch.cat([angle.sin(), angle.cos()], 1))
        h = self.first(z)
        for b in self.blocks:
            h = h + b(h + told)
        return self.last(h)
```

```python
def learn(net: Painter, steps: int = 2000, rate: float = 0.002, seed: int = 0) -> list[float]:
    """Pictures with their descriptions. One in seven descriptions is hidden, so that it also learns what pictures look like in general."""
    g, wishes = torch.Generator().manual_seed(seed), all_wishes(False)
    x, w = torch.stack([picture(v) for v in wishes]) * 2 - 1, numbers([text(v) for v in wishes])
    way, history = torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(x), (128,), generator=g)
        goal = (x[i] * (0.85 + 0.15 * torch.rand(128, 1, generator=g)) + 0.03 * torch.randn(128, POINTS, generator=g))
        told = torch.where(torch.rand(128, 1, generator=g) < 1 / 7, 0, w[i])
        t, start = torch.rand(128, generator=g), torch.randn(128, POINTS, generator=g)
        way.zero_grad()
        loss = (net((1 - t[:, None]) * start + t[:, None] * goal, t, told) - (goal - start)).square().mean()
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

```python
@torch.no_grad()
def paint(net: Painter, texts: list[str], obey: float = 2.0, steps: int = 20, seed: int = 0) -> torch.Tensor:
    """At every step it asks twice: where to with the wish, and where to without it? And then it goes further in the direction that the wish makes."""
    told, n = numbers(texts), len(texts)
    z = torch.randn(n, POINTS, generator=torch.Generator().manual_seed(seed))
    for i in range(steps):
        t = torch.full((n,), i / steps)
        free, wish = net(z, t, torch.zeros_like(told)), net(z, t, told)
        z = z + (free + obey * (wish - free)) / steps
    return ((z + 1) / 2).clamp(0, 1)
```

```python
def recognise(x: torch.Tensor, near: float = 2.5) -> list[Wish | None]:
    """A strict judge: which of all possible pictures is it? None if it is not close to any of them."""
    d = torch.cdist(x, CLEAN).min(1)
    return [EVERY[i] if v < near else None for v, i in zip(d.values.tolist(), d.indices.tolist(), strict=True)]
```

| File | What is in it |
| --- | --- |
| [wish.py](wish.py) | Pictures from words: tell the model what to draw, and it draws it out of the noise. |
| [demo.py](demo.py) | Follows wishes in words, and the pictures that come out of the noise for them. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_wish.py](test_wish.py) | Tests of wishes and pictures. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Never hiding the wish in training | Then it cannot say what it would paint without one, and there is nothing to compare with |
| Following the wish too strictly | In large models, the pictures become garish and stiff |
| Too few different examples | With 3 colours and 4 shapes, our painter mixed things up. With 5 and 6, it got everything right. |

## When to use it, and when not

- **Yes:** Drafts, illustrations, ideas
- **No:** Pictures that are to prove something
- **No:** Imitating real people or living artists without their consent

## Try it yourself

1. There are 5 colours, 6 shapes and 4 places. How many wishes are possible?

   <details><summary>Answer</summary>

   5 · 6 · 4 = 120.

   </details>

2. Without the wish, the direction is 1, and with it 3. Where does strength 2 lead?

   <details><summary>Answer</summary>

   1 + 2 · (3 - 1) = 5.

   </details>

3. Why does it not know what a purple star is?

   <details><summary>Answer</summary>

   It has never read these words, or seen such a picture.

   </details>

## Sources

- Rombach and others, *High-Resolution Image Synthesis with Latent Diffusion Models*, 2022; Ho and Salimans, *Classifier-Free Diffusion Guidance*, 2022.

---

Making pictures. [All projects](../../index.md)
