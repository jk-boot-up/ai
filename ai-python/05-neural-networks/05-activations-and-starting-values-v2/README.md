# Activations and Starting Values with PyTorch

**Hang an ear on every layer, and hear where the signal is lost. And find the neurons that have fallen asleep.**

![a healthy network is equally loud everywhere](docs/images/hang-an-ear-on-every-layer.svg)

When a network does not learn, most people change something at random and hope. A good mechanic listens first.

PyTorch lets you hang a small ear, called a hook, on every layer. Then you hear how strong the signal is, how much blame arrives, and which neurons never say anything at all.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 12 seconds and about 230 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hook** | a small function that listens when a layer has done its work |
| **dead relu** | a neuron that says zero to every example and so never learns again |
| **gelu** | like relu, but round in place of a sharp corner; used in most language models |
| **initialisation** | setting the weights before the start |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to listen, L layers of width w | O(L · w²): one pass | the same | the same |
| Space | O(L) | O(L) | O(L · w) if you keep everything you hear |
| Learning | good start: begins at once | a few sleeping neurons do no harm | wrong start: never begins |

## The code

From [signals.py](signals.py):

```python
def deep(bend: str, start: str = "good", depth: int = 12, width: int = 64, inputs: int = 2, seed: int = 0) -> nn.Sequential:
    """A deep network for yes or no. `start` is good, small or large."""
    torch.manual_seed(seed)
    layers: list[nn.Module] = []
    for i in range(depth):
        line = nn.Linear(inputs if i == 0 else width, width)
        if start == "good":
            if bend in ("relu", "gelu"):
                nn.init.kaiming_normal_(line.weight, nonlinearity="relu")
            else:
                nn.init.xavier_normal_(line.weight)
        else:
            nn.init.normal_(line.weight, std={"small": 0.01, "large": 1.0}[start])
        nn.init.zeros_(line.bias)
        layers += [line, BENDS[bend]()]
    return nn.Sequential(*layers, nn.Linear(width, 1))
```

```python
def listen(net: nn.Sequential, X: torch.Tensor) -> list[float]:
    """Hangs an ear on every bend, sends the examples through, and returns the strength after each one."""
    heard: list[float] = []
    ears = [m.register_forward_hook(lambda _m, _i, out: heard.append(out.std().item())) for m in net if isinstance(m, tuple(BENDS.values()))]
    with torch.no_grad():
        net(X)
    for ear in ears:
        ear.remove()
    return heard
```

```python
def blame(net: nn.Sequential, X: torch.Tensor, y: torch.Tensor) -> list[float]:
    """How much slope arrives at the weights of each layer."""
    net.zero_grad()
    nn.functional.binary_cross_entropy_with_logits(net(X), y).backward()
    return [m.weight.grad.norm().item() for m in net if isinstance(m, nn.Linear)]
```

```python
def asleep(net: nn.Sequential, X: torch.Tensor) -> float:
    """The share of relu neurons that say zero to every single example. They get no blame, so they can never wake up."""
    silent, all_ = 0, 0
    with torch.no_grad():
        for m in net:
            X = m(X)
            if isinstance(m, nn.ReLU):
                silent += int((X == 0).all(dim=0).sum())
                all_ += X.shape[1]
    return silent / all_
```

| File | What is in it |
| --- | --- |
| [signals.py](signals.py) | Bends and starting values with PyTorch: look inside a deep network while it learns, and find the neurons that are asleep. |
| [demo.py](demo.py) | Follows a mechanic who hangs an ear on every layer of a deep network, to hear where the signal is lost. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_signals.py](test_signals.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving the ears on | Take the hooks off again, or they slow everything down |
| Too large steps with relu | Neurons fall asleep and never wake up. Take smaller steps, or gelu. |
| Looking only at the loss | Look at the blame in the first and in the last layer. If they differ by a factor of a million, you know why nothing happens. |

## When to use it, and when not

- **Yes:** Whenever a network does not learn
- **No:** Sigmoid in the hidden layers

## Try it yourself

1. The loss stays at 0.69 for yes and no. What does that mean?

   <details><summary>Answer</summary>

   The network is guessing. 0.69 is the surprise of a coin toss.

   </details>

2. Why does a sleeping neuron never wake up?

   <details><summary>Answer</summary>

   Its output is zero for every example, and its slope as well. So no blame reaches its weights.

   </details>

3. A few sleeping neurons are there from the start. Is that bad?

   <details><summary>Answer</summary>

   No. In the example 12% sleep, and it learns perfectly.

   </details>

## Sources

- He, Zhang, Ren and Sun, 2015; Hendrycks and Gimpel, *Gaussian Error Linear Units*, 2016.

## The same, written in another way

- [05-activations-and-starting-values-v1](../05-activations-and-starting-values-v1): by hand

---

Neural networks. [All projects](../../index.md)
