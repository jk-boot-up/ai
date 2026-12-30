# Self-Attention with PyTorch

**The cup does not fit into the box because it is too large. Who is it? A network learns by itself where to look.**

![one word at the end decides](docs/images/who-is-it.svg)

By hand, we decided what each word asks for. A real network has to find that out by itself, only from examples.

As a test, there is a kind of riddle that was hard for computers for a long time: whom does the small word "it" mean? The answer depends on one single word at the very end of the sentence.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 320 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **pronoun resolution** | finding out what a word like "it" means |
| **layer** | one round of looking |
| **residual** | each round adds something, and the old stays |
| **scaled_dot_product_attention** | the ready-made function in the library |
| **quadratic** | twice as many words, four times the work |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n words, d numbers | O(n² · d) | O(n² · d) | O(n² · d) |
| Space | O(n · d), with clever library functions | O(n²) | O(n²) |
| Rounds of looking needed | 1, if the answer is right there | 2, if you need a clue first | many, for long chains of thought |

## The code

From [look.py](look.py):

```python
def riddle(r: random.Random) -> tuple[list[str], int]:
    """The ... does not fit into the ... because it is too large (or small). If it is too large, the first thing is meant, otherwise the second.
    Returns the words, and the place of the thing that is meant. Sometimes the sentence is turned round: "into the box the cup does not fit"."""
    a, b = r.sample(list(THINGS), 2)
    why = r.choice(["small", "large"])
    if r.random() < 0.5:
        s = ["the", a, "does", "not", "fit", "into", "the", b]
        first, second = 1, 7
    else:
        s = ["into", "the", b, "the", a, "does", "not", "fit"]
        first, second = 4, 2
    return [*s, "because", "it", "is", "too", why], first if why == "large" else second
```

```python
class Looker(nn.Module):
    """Two rounds of looking. In the first, "it" can learn whether something is too small or too large. In the second, it can find what is meant."""

    def __init__(self, size: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(16, size)
        self.tables = nn.ModuleList(nn.ModuleDict({k: nn.Linear(size, size, bias=False) for k in "qkv"}) for _ in range(2))
        self.norms = nn.ModuleList(nn.LayerNorm(size) for _ in range(2))
        self.size = size

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, list[torch.Tensor]]:
        """Returns the points of "it" for each place in the last round, and all shares."""
        h, seen = self.words(x) + self.places(torch.arange(x.shape[1])), []
        for t, norm in zip(self.tables, self.norms, strict=True):
            z = norm(h)
            points = t["q"](z) @ t["k"](z).transpose(1, 2) / self.size**0.5
            seen.append(points.softmax(2))
            h = h + seen[-1] @ t["v"](z)
        return points[torch.arange(len(x)), (x == WORDS.index("it")).int().argmax(1)], seen
```

```python
def learn(net: Looker, rounds: int = 400, handful: int = 64, rate: float = 0.003, seed: int = 0) -> list[float]:
    r, way, history = random.Random(seed), torch.optim.Adam(net.parameters(), rate), []
    for _ in range(rounds):
        s, y = zip(*(riddle(r) for _ in range(handful)), strict=True)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(table(s))[0], torch.tensor(y))
        loss.backward()
        way.step()
        history.append(loss.item())
    return history
```

```python
@torch.no_grad()
def right(net: Looker, n: int = 500, seed: int = 1) -> float:
    r = random.Random(seed)
    s, y = zip(*(riddle(r) for _ in range(n)), strict=True)
    return (net(table(s))[0].argmax(1) == torch.tensor(y)).float().mean().item()
```

| File | What is in it |
| --- | --- |
| [look.py](look.py) | Self-attention with PyTorch, trained: who is meant by "it"? |
| [demo.py](demo.py) | Follows the small word it, which must find out what it stands for. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_look.py](test_look.py) | Tests of the trained lookers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only one round for a riddle with two steps | First the clue has to be found, and then the thing |
| Taking the shares for an explanation of everything | They show where it looks, and not always why |
| Calculating the shares yourself in large projects | The ready-made function is faster, and needs less memory |

## When to use it, and when not

- **Yes:** As a building block. You will hardly ever use one alone.
- **No:** Hundreds of thousands of words, without special tricks

## Try it yourself

1. The ring does not fit into the bag because it is too small. What is too small?

   <details><summary>Answer</summary>

   The bag.

   </details>

2. How many looks are there for 1,000 words?

   <details><summary>Answer</summary>

   1,000 · 1,000 = 1 million.

   </details>

3. Why does "it" look at the end of the sentence first?

   <details><summary>Answer</summary>

   Large or small decides which of the two things is meant.

   </details>

## Sources

- Levesque, Davis and Morgenstern, *The Winograd Schema Challenge*, 2012; Vaswani and others, *Attention Is All You Need*, 2017.

## The same, written in another way

- [02-self-attention-v1](../02-self-attention-v1): by hand

---

Transformers. [All projects](../../index.md)
