# Optimisers with PyTorch

**The hikers race on a real mountain: a network that learns to read digits. Who wins depends on the shoes.**

![Adam starts fast, and the ball wins here](docs/images/a-race-on-a-real-mountain.svg)

A valley with two directions is nice, but a real network has thousands. Here, four ways from the library compete with almost nine thousand weights.

The winner may surprise you. And you learn what really matters in practice: the size of the steps, a plan for them, and how many examples to look at before each step.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 13 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **optimiser** | the object that changes the weights after each walk back |
| **batch** | a handful of examples that share one step |
| **warm-up** | small steps at the very beginning |
| **cosine schedule** | steps that shrink smoothly to zero |
| **weight decay** | pulls all weights a little towards zero in each step |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, n examples, w weights | O(n · w) | O(n · w) | O(n · w) |
| Steps in one round, handfuls of b | n / b | n / b | n for handfuls of one |
| Extra space | O(1) plain | O(w) ball | O(w): Adam keeps two numbers for each weight |

## The code

From [downhill.py](downhill.py):

```python
def schedule(way: torch.optim.Optimizer, steps: int, warm: int) -> torch.optim.lr_scheduler.LambdaLR:
    """Small steps at first, then full ones, then smaller and smaller along a cosine."""
    def size(i: int) -> float:
        return (i + 1) / warm if i < warm else 0.5 * (1 + math.cos(math.pi * (i - warm) / (steps - warm)))
    return torch.optim.lr_scheduler.LambdaLR(way, size)
```

```python
def learn(name: str, rate: float, data: tuple[torch.Tensor, ...], rounds: int = 10, batch: int = 32,
          plan: bool = False, seed: int = 0) -> tuple[list[float], float]:
    """Trains with small handfuls. Returns the loss after each round on what it learns from, and the share of right answers in the exam."""
    X, y, X_new, y_new = data
    net = network(seed)
    way = WAYS[name](net.parameters(), rate)
    steps = rounds * math.ceil(len(X) / batch)
    pace = schedule(way, steps, steps // 10) if plan else None
    g = torch.Generator().manual_seed(seed)
    history = []
    for _ in range(rounds):
        for part in torch.randperm(len(X), generator=g).split(batch):
            way.zero_grad()
            nn.functional.cross_entropy(net(X[part]), y[part]).backward()
            way.step()
            if pace:
                pace.step()
        with torch.no_grad():
            history.append(nn.functional.cross_entropy(net(X), y).item())
    with torch.no_grad():
        return history, (net(X_new).argmax(1) == y_new).float().mean().item()
```

```python
def network(seed: int = 0) -> nn.Sequential:
    torch.manual_seed(seed)
    return nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
```

| File | What is in it |
| --- | --- |
| [downhill.py](downhill.py) | Optimisers and schedules of PyTorch on a real small task: handwritten digits. |
| [demo.py](demo.py) | Lets the hikers race on a real mountain: a network that learns to read digits. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_downhill.py](test_downhill.py) | Tests of the race. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Comparing optimisers with the same step size | Each one needs its own. Search for it in steps of ten. |
| Forgetting to clear the slopes | `zero_grad()` before each walk back |
| Larger handfuls with the same step size | Fewer steps are taken. Make the steps larger as well. |

## When to use it, and when not

- **Yes:** AdamW with a warm-up and a cosine as a safe start
- **No:** Changing five settings at the same time

## Try it yourself

1. There are 1,297 digits and handfuls of 32. How many steps are there in one round?

   <details><summary>Answer</summary>

   41, because the last handful is smaller.

   </details>

2. Why does Adam fail with steps of 0.3?

   <details><summary>Answer</summary>

   It always moves by about that much, however small the slope is. That is far too much for weights around 0.1.

   </details>

3. Why does plain walking need larger steps than Adam?

   <details><summary>Answer</summary>

   Its step is multiplied by the slope, and that is often tiny.

   </details>

## Sources

- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.
- Loshchilov and Hutter, *Decoupled Weight Decay Regularization*, 2019, and *SGDR*, 2017, for the cosine.

## The same, written in another way

- [06-optimisers-v1](../06-optimisers-v1): by hand

---

Neural networks. [All projects](../../index.md)
