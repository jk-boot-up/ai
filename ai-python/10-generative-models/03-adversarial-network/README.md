# Adversarial Network

**A forger who has never seen a real digit, and an expert who only says yes or no. Both get better and better.**

> **Needs a bigger machine.** Sharp faces with a million points were trained for weeks on several large graphics chips. The duel itself is the same.

![painted without ever seeing an original](docs/images/the-best-forgeries.svg)

Who can best judge whether a picture looks real? Another network! So let two of them play against each other: one forges, and the other tries to catch the forgeries.

This duel has given us astonishingly sharp pictures, also of faces that do not exist. But it is a wild ride, and this project shows both sides.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 14 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **generator** | the forger: turns random numbers into pictures |
| **discriminator** | the expert: real or false? |
| **adversarial training** | the two learn against each other |
| **mode collapse** | the forger always paints the same few things |
| **deepfake** | a deceptively real picture or video of somebody |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one forgery, w weights | O(w) | O(w) | O(w): a single go |
| Space | O(w) | O(w) | O(w) |
| Training | balanced: good forgeries | it goes up and down | one is too strong: only a few kinds, or none |

## The code

From [forger.py](forger.py):

```python
def forger(chance: int = 16, seed: int = 0) -> nn.Sequential:
    """Turns a handful of random numbers into a picture. It never gets to see a real digit."""
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(chance, 128), nn.BatchNorm1d(128), nn.ReLU(), nn.Linear(128, 128), nn.BatchNorm1d(128), nn.ReLU(),
                         nn.Linear(128, 64), nn.Sigmoid())
```

```python
def expert(seed: int = 1) -> nn.Sequential:
    """Looks at a picture and gives points: positive for real, negative for false."""
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(64, 128), nn.LeakyReLU(0.2), nn.Dropout(0.3), nn.Linear(128, 128), nn.LeakyReLU(0.2), nn.Dropout(0.3), nn.Linear(128, 1))
```

```python
def duel(f: nn.Module, e: nn.Module, x: torch.Tensor, steps: int = 3000, rate: float = 0.0004, expert_rate: float = 0.0004, watch: int = 500,
         judge: Judge | None = None) -> list[tuple[int, float, float, int]]:
    """In turn: the expert learns to tell real from false, and the forger learns to be taken for real.
    Returns now and then how often the expert is right, how many pictures the judge finds clear, and how many different digits there are."""
    torch.manual_seed(2)
    wf, we = (torch.optim.Adam(n.parameters(), r, betas=(0.5, 0.99)) for n, r in ((f, rate), (e, expert_rate)))
    points, history = nn.functional.binary_cross_entropy_with_logits, []
    for i in range(1, steps + 1):
        real = x[torch.randint(len(x), (64,))]
        false = f(torch.randn(64, f[0].in_features))
        a, b = e(real), e(false.detach())
        we.zero_grad()
        (points(a, torch.full_like(a, 0.9)) + points(b, torch.zeros_like(b))).backward()
        we.step()
        c = e(false)
        wf.zero_grad()
        points(c, torch.ones_like(c)).backward()             # the forger wants the expert to say: real
        wf.step()
        if judge and i % watch == 0:
            e.eval()
            with torch.no_grad():
                z = paint(f, 1000)
                right = ((e(x[:1000]) > 0).float().mean() + (e(z) < 0).float().mean()) / 2
            e.train()
            history.append((i, right.item(), *judge.report(z)))
    return history
```

```python
def paint(f: nn.Module, n: int, seed: int = 0) -> torch.Tensor:
    f.eval()
    with torch.no_grad():
        out = f(torch.randn(n, f[0].in_features, generator=torch.Generator().manual_seed(seed)))
    f.train()
    return out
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
| [forger.py](forger.py) | A forger against an expert: one paints digits, and the other has to find out which ones are false. |
| [demo.py](demo.py) | Follows a forger who has never seen a real digit, and an expert who gives nothing away but a yes or no. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_forger.py](test_forger.py) | Tests of the duel. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Looking only at the errors of the two | They go up and down, and say little. Look at the pictures, and count. |
| Letting one of them become too strong | Then the other one no longer learns anything from it |
| Being satisfied with a few good pictures | Check whether all kinds occur |

## When to use it, and when not

- **Yes:** If one picture has to be ready very quickly, or for making pictures larger and sharper
- **No:** For deceiving people
- **No:** If the training has to be reliable: the next project is better at that

## Try it yourself

1. The expert is right in 50% of all cases. Is it a bad one?

   <details><summary>Answer</summary>

   Not necessarily. Perhaps the forgeries are so good that nobody can do more than guess.

   </details>

2. How does the forger find out what a digit looks like?

   <details><summary>Answer</summary>

   Only through the expert: it says in which direction the picture would look more real.

   </details>

3. Why does the forger get random numbers?

   <details><summary>Answer</summary>

   Otherwise, it would always paint the same picture.

   </details>

## Sources

- Goodfellow and others, *Generative Adversarial Nets*, 2014. The digits come with scikit-learn.

---

Making pictures. [All projects](../../index.md)
