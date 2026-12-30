# Long Short-Term Memory with PyTorch

**How much electricity will the town need in an hour? Three memories compete, and one of them dreams of tomorrow.**

![five days in the life of a town](docs/images/how-much-electricity.svg)

Memories with doors are not only good for words. They can read anything that happens one after another: heartbeats, prices, the weather, or the electricity of a town.

With the library, the kinds of memory can be exchanged with a single word. So you can compare them honestly, also with two very simple guesses without any learning.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 330 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **GRU** | a smaller sister of the LSTM, with two doors and no separate diary |
| **time series** | numbers that come one after another |
| **baseline** | a simple guess that every model has to beat |
| **bidirectional** | reads from both sides |
| **autoregressive** | reads its own guesses, and so looks further ahead |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n hours, memory m | O(n · m²) | O(n · m²) | O(n · m²) |
| Weights, 1 input | plain: about m² | GRU: about 3 · m² | LSTM: about 4 · m² |
| Looking k hours ahead | O(k) steps | the mistakes add up | the mistakes explode |

## The code

From [diary.py](diary.py):

```python
class Reader(nn.Module):
    """Any memory, and one number at the end."""

    def __init__(self, kind: str, size: int = 24, layers: int = 1, both: bool = False, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.memory = {"plain": nn.RNN, "lstm": nn.LSTM, "gru": nn.GRU}[kind](1, size, layers, batch_first=True, bidirectional=both)
        self.answer = nn.Linear(size * (2 if both else 1), 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        out, _ = self.memory(x)
        return x[:, -1, 0] + self.answer(out[:, -1])[:, 0]        # it only has to say what changes
```

```python
def town(hours: int = 24 * 7 * 30, seed: int = 0) -> torch.Tensor:
    """The electricity use of a small town, hour by hour: day and night, weekends, warm and cold weeks, and chance."""
    g = torch.Generator().manual_seed(seed)
    t = torch.arange(hours).float()
    day = 1 - torch.cos(2 * math.pi * (t % 24 - 4) / 24)
    evening = torch.exp(-(((t % 24) - 19) ** 2) / 6)
    weekend = 1 - 0.35 * ((t // 24) % 7 >= 5).float()
    cold = 0.3 * torch.sin(2 * math.pi * t / (24 * 40))
    return (1 + day + evening) * weekend + cold + 0.08 * torch.randn(hours, generator=g)
```

```python
def windows(series: torch.Tensor, look: int, every: int = 5) -> tuple[torch.Tensor, torch.Tensor]:
    """Many short pieces: `look` hours to read, and the hour that comes next."""
    starts = range(0, len(series) - look, every)
    return torch.stack([series[s : s + look] for s in starts])[:, :, None], torch.stack([series[s + look] for s in starts])
```

```python
def dream(net: nn.Module, start: torch.Tensor, hours: int) -> torch.Tensor:
    """Goes on by itself: each guess is read as if it had really happened."""
    x = start.clone()
    for _ in range(hours):                                      # detach, not no_grad: with that, LSTM fails for a single example on some Macs
        x = torch.cat([x, net(x[None, -len(start) :, None]).detach()])
    return x[len(start) :]
```

| File | What is in it |
| --- | --- |
| [diary.py](diary.py) | Memories with doors in PyTorch: LSTM, its smaller sister GRU, two layers, and reading from both sides. The task: predict the electricity a town will need. |
| [demo.py](demo.py) | Follows the power station of a small town that must know how much electricity will be needed. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_diary.py](test_diary.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Mixing the hours before cutting off the exam | Then the future is in the training. Cut by time. |
| No simple comparison | "The same as an hour ago" is often hard to beat |
| Reading from both sides when you predict | The other side is the future, and you do not have it |

## When to use it, and when not

- **Yes:** Numbers over time: electricity, temperature, heartbeats
- **No:** If there is only a daily and a weekly rhythm: a small table can do that as well

## Try it yourself

1. Which weights does the GRU save?

   <details><summary>Answer</summary>

   It has three tables in place of four, so about a quarter less.

   </details>

2. Chance makes a difference of 0.08 on average. Why can nobody do better than 0.064?

   <details><summary>Answer</summary>

   The mean distance of such chance is 0.08 · √(2/π) = 0.064.

   </details>

3. Why does it only have to say what changes?

   <details><summary>Answer</summary>

   The last hour is already a good guess. The small rest is easier to learn.

   </details>

## Sources

- Cho and others, 2014, for the GRU. The town and its numbers are invented.

## The same, written in another way

- [05-long-short-term-memory-v1](../05-long-short-term-memory-v1): by hand

---

Words and sequences. [All projects](../../index.md)
