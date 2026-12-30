# Pictures and Words Together

**You type in: a red ball on the left. And out of hundreds of photos come exactly the right ones, although nobody has ever labelled them.**

> **Needs a bigger machine.** The well-known large models have learned from 400 million photos with captions, on hundreds of graphics chips. Using a finished one needs only about 1 GB.

![take whatever lies closest](docs/images/search-with-a-sentence.svg)

On your telephone, you can search for photos with words. But nobody has ever written on them what they show. How does that work?

Two networks, one for pictures and one for sentences, learn to use the same map. What belongs together comes to lie close together. Here, they learn this in half a minute with painted shapes.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 13 seconds and about 370 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **multimodal** | several kinds of input at once, such as pictures and words |
| **CLIP** | the best-known model of this kind |
| **contrastive learning** | pull together what belongs together, and push apart the rest |
| **shared embedding space** | the map on which both pictures and sentences have a place |
| **zero-shot classification** | sorting into drawers that did not exist during the training |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to search n photos, map with d numbers | O(n · d) | O(n · d) | O(n · d) |
| Time to learn, handfuls of b pairs | O(b²) comparisons | O(b²) | O(b²) |
| Space for n photos | O(n · d) | O(n · d) | O(n · d) |

## The code

From [album.py](album.py):

```python
def photo(colour: str, shape: str, place: str, g: torch.Generator) -> torch.Tensor:
    """Paints a shape of 20 by 20 dots: always a little larger or smaller, somewhere else, and with noise."""
    size = 3 + 1.5 * torch.rand((), generator=g)
    cx = (5.5 if place == "left" else 13.5) + 2 * torch.rand((), generator=g) - 1
    cy = 9.5 + 6 * torch.rand((), generator=g) - 3
    y, x = torch.meshgrid(torch.arange(SIDE) - cy, torch.arange(SIDE) - cx, indexing="ij")
    far, wide, high = (x**2 + y**2).sqrt(), x.abs(), y.abs()
    there = {"ball": far < size, "box": (wide < size * 0.85) & (high < size * 0.85),
             "cross": ((wide < 1.1) | (high < 1.1)) & (wide < size) & (high < size),
             "ring": (far < size) & (far > size - 1.6),
             "stick": (wide < 1.1) & (high < size), "triangle": (high < size * 0.9) & (wide < (y + size) * 0.55)}[shape]
    return torch.tensor(COLOURS[colour])[:, None, None] * there + 0.12 * torch.randn(3, SIDE, SIDE, generator=g)
```

```python
def caption(colour: str, shape: str, place: str, g: torch.Generator) -> str:
    """People describe the same thing in different ways, and sometimes leave something out."""
    return [f"a {colour} {shape} on the {place}", f"a photo of a {colour} {shape}", f"there is something {colour} on the {place}", f"the {shape} is {colour}",
            f"on the {place} there is a {shape}"][int(torch.randint(5, (), generator=g))]
```

```python
def album(n: int, seed: int = 0, secret: bool = False) -> tuple[torch.Tensor, list[tuple[str, str, str]]]:
    """Photos and what is on them. With `secret`, only those combinations that never occur in the training."""
    g, pictures, facts = torch.Generator().manual_seed(seed), [], []
    while len(facts) < n:
        c, s, p = (v[int(torch.randint(len(v), (), generator=g))] for v in (list(COLOURS), SHAPES, PLACES))
        if ((c, s) in SECRET) == secret:
            facts.append((c, s, p))
            pictures.append(photo(c, s, p, g))
    return torch.stack(pictures), facts
```

```python
class Map(nn.Module):
    """One network for pictures and one for sentences. Both answer with a place on the same map: a direction with 32 numbers."""

    def __init__(self, size: int = 32, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.eye = nn.Sequential(nn.Conv2d(3, 24, 5, 2, 2), nn.ReLU(), nn.Conv2d(24, 48, 3, 2, 1), nn.ReLU(), nn.Flatten(),
                                 nn.Linear(48 * 25, 96), nn.ReLU(), nn.Linear(96, size))
        self.words = nn.Embedding(len(WORDS), 48, padding_idx=0)
        self.ear = nn.Sequential(nn.Linear(48, 96), nn.ReLU(), nn.Linear(96, size))
        self.sharp = nn.Parameter(torch.tensor(2.0))

    def see(self, pictures: torch.Tensor) -> torch.Tensor:
        return nn.functional.normalize(self.eye(pictures), dim=1)

    def hear(self, texts: list[str]) -> torch.Tensor:
        x = ids(texts)
        return nn.functional.normalize(self.ear(self.words(x).sum(1) / (x > 0).sum(1, keepdim=True)), dim=1)
```

```python
def learn(m: Map, pictures: torch.Tensor, facts: list[tuple[str, str, str]], steps: int = 500, handful: int = 64, seed: int = 0) -> list[float]:
    """Each picture is to find its own sentence among all 64, and each sentence its own picture. Nobody says what a ball is."""
    g, way, history = torch.Generator().manual_seed(seed), torch.optim.AdamW(m.parameters(), 0.002), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, 0.002, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(pictures), (handful,), generator=g)
        fit = m.sharp.exp() * m.see(pictures[i]) @ m.hear([caption(*facts[k], g) for k in i.tolist()]).T
        mine = torch.arange(handful)
        loss = (nn.functional.cross_entropy(fit, mine) + nn.functional.cross_entropy(fit.T, mine)) / 2
        way.zero_grad()
        loss.backward()
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

```python
@torch.no_grad()
def search(m: Map, pictures: torch.Tensor, sentence: str, best: int = 5) -> list[tuple[int, float]]:
    """The photos that are closest to the sentence on the map."""
    near = (m.see(pictures) @ m.hear([sentence])[0]).topk(best)
    return list(zip(near.indices.tolist(), near.values.tolist(), strict=True))
```

```python
@torch.no_grad()
def hits(m: Map, pictures: torch.Tensor, facts: list[tuple[str, str, str]], best: int = 5) -> float:
    """Searches for everything that is in the album. How many of the first five photos fit?"""
    out = []
    for c, s in sorted({(c, s) for c, s, _ in facts}):
        out += [facts[i][:2] == (c, s) for i, _ in search(m, pictures, f"a photo of a {c} {s}", best)]
    return sum(out) / len(out)
```

```python
@torch.no_grad()
def sort_into(m: Map, pictures: torch.Tensor, labels: list[str]) -> torch.Tensor:
    """Sorts photos into drawers that did not exist during the training: each drawer is only a sentence."""
    return (m.see(pictures) @ m.hear(labels).T).argmax(1)
```

| File | What is in it |
| --- | --- |
| [album.py](album.py) | Searching photos with a sentence: pictures and words are put on the same map. |
| [demo.py](demo.py) | Follows an album without a single label, in which one can still search. |
| [test_album.py](test_album.py) | Tests of the album. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Handfuls that are too small | With only a few others to compare with, the task is too easy |
| Trusting it with counting and order | Such a map knows what is there, but often not how many, or what is in front of what |
| Forgetting where the captions come from | The prejudices of the people who wrote them are learned as well |

## When to use it, and when not

- **Yes:** For searching and sorting pictures, without labelling them first
- **No:** If exact answers about details are needed, such as a price on a receipt

## Try it yourself

1. There are 64 pairs in a handful. How many wrong partners does each picture have?

   <details><summary>Answer</summary>

   63.

   </details>

2. Why can it find a blue ball without ever having seen one?

   <details><summary>Answer</summary>

   It knows blue from other things, and balls in other colours. On the map, the two come together.

   </details>

3. What has to be calculated when you search a second time?

   <details><summary>Answer</summary>

   Only the place of the new sentence. The places of the photos stay the same.

   </details>

## Sources

- Radford and others, *Learning Transferable Visual Models From Natural Language Supervision*, 2021.

---

Hearing, seeing and speaking. [All projects](../../index.md)
