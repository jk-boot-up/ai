# Dropout and Normalisation with PyTorch

**Two lines make a deep network learn at last. And one forgotten switch ruins everything.**

![one line for each layer changes everything](docs/images/where-they-are-indispensable.svg)

In the library, sending players home and making everybody equally loud are one line each. The hard part is to use them properly.

Here you see how much they really bring, where they are indispensable, and what happens if the switch for the match is forgotten. At the end, a network even tells us when it is not sure.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 15 seconds and about 370 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **`nn.Dropout`** | sends neurons home while learning |
| **`nn.BatchNorm1d`** | equally loud within a handful |
| **`nn.LayerNorm`** | equally loud within one example |
| **`eval()`** | the switch to the match |
| **Monte Carlo dropout** | ask many times with changing players, and see whether they agree |
| **gradient clipping** | a step may never be larger than a fixed limit |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a handful of b, width w | O(b · w²) | O(b · w²) | O(b · w²) |
| Extra weights | dropout: none | a norm: 2 · w for each layer | the same |
| Asking for doubts, k times | O(k) answers | O(k) answers | O(k) answers |

## The code

From [team.py](team.py):

```python
def reader(norm: str = "none", share: float = 0.0, depth: int = 3, width: int = 128, seed: int = 0) -> nn.Sequential:
    """Each hidden layer: weigh, make equally loud, bend, send some home."""
    torch.manual_seed(seed)
    layers: list[nn.Module] = []
    for i in range(depth):
        layers.append(nn.Linear(64 if i == 0 else width, width))
        layers += {"none": [], "batch": [nn.BatchNorm1d(width)], "layer": [nn.LayerNorm(width)]}[norm]
        layers += [nn.ReLU(), nn.Dropout(share)]
    return nn.Sequential(*layers, nn.Linear(width, 10))
```

```python
def learn(net: nn.Module, X: torch.Tensor, y: torch.Tensor, rounds: int = 30, batch: int = 32, rate: float = 0.05, seed: int = 0) -> list[float]:
    way = torch.optim.SGD(net.parameters(), lr=rate, momentum=0.9)
    g = torch.Generator().manual_seed(seed)
    history = []
    net.train()
    for _ in range(rounds):
        total, count = 0.0, 0
        for part in torch.randperm(len(y), generator=g).split(batch):
            if len(part) < 2:
                continue                            # one example alone has no spread
            way.zero_grad()
            loss = nn.functional.cross_entropy(net(X[part]), y[part])
            loss.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 5.0)
            way.step()
            total, count = total + loss.item(), count + 1
        history.append(total / count)
    return history
```

```python
@torch.no_grad()
def right(net: nn.Module, X: torch.Tensor, y: torch.Tensor, exam: bool = True) -> float:
    """`exam` is the switch: False leaves the network in learning mode, which is a common mistake."""
    net.train(not exam)
    return (net(X).argmax(1) == y).float().mean().item()
```

```python
@torch.no_grad()
def doubts(net: nn.Module, x: torch.Tensor, times: int = 200) -> tuple[float, float]:
    """Asks the same network many times while some neurons stay at home. If they do not agree, it is not sure.
    Returns the average share of the favourite, and how often it wins."""
    torch.manual_seed(0)
    net.eval()
    for m in net.modules():
        if isinstance(m, nn.Dropout):
            m.train()                               # only the players change, the norms stay as in the match
    p = torch.stack([net(x[None]).softmax(1)[0] for _ in range(times)])
    favourite = int(p.mean(0).argmax())
    return p[:, favourite].mean().item(), (p.argmax(1) == favourite).float().mean().item()
```

| File | What is in it |
| --- | --- |
| [team.py](team.py) | Dropout and normalisation with PyTorch, and the switch that everybody forgets. |
| [demo.py](demo.py) | Follows a reader of digits with few examples, and the switch between training and match. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_team.py](test_team.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| `eval()` is forgotten | The answers depend on chance and on the neighbours in the handful |
| After the exam, `train()` is forgotten | Then dropout does nothing for the rest of the training |
| Trusting a difference of half a percent | Repeat it with several starting values first |

## When to use it, and when not

- **Yes:** A norm in every network with more than a few layers
- **No:** Expecting miracles in small networks: here, all four teams are nearly the same

## Try it yourself

1. Where does the norm belong: before or after the bend?

   <details><summary>Answer</summary>

   Mostly before it. Both ways work.

   </details>

2. Why does the network become so bad if two digits at a time are read in training mode?

   <details><summary>Answer</summary>

   The norm then takes the average of only two digits, and some players stay at home as well.

   </details>

3. The favourite gets 56% of the votes. Would you trust the answer?

   <details><summary>Answer</summary>

   No. Better hand it to a human being.

   </details>

## Sources

- Gal and Ghahramani, *Dropout as a Bayesian Approximation*, 2016, for the doubts.
- The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [08-dropout-and-normalisation-v1](../08-dropout-and-normalisation-v1): by hand

---

Neural networks. [All projects](../../index.md)
