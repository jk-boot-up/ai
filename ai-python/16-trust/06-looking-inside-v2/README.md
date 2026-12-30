# Looking Inside a Network

**One unit calls for a cake, a dog, a ship and the sun. That makes no sense at all, until a small helper untangles it.**

> **Needs a bigger machine.** For a real language model, helpers with millions of units have been trained. That takes a hall of graphics chips and very much memory. The idea is exactly the one from this project.

![each station on a wavelength of its own](docs/images/a-helper-takes-them-apart.svg)

In our network by hand, one unit was fond of a single digit. In large models, it is nearly always different: a unit calls for many things that have nothing to do with each other. There are more things in the world than units, and so several have to share.

You build such a network yourself, with twelve things in six units. Then you train a small helper next to it, which takes the things apart again. After that, there is a knob for each of them, and you can turn it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 25 seconds and about 300 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **superposition** | more things than units, and so several things share the same units |
| **polysemantic** | a unit that calls for several things which do not belong together |
| **sparse autoencoder** | the helper: many units, of which only a few may call at a time |
| **feature** | a unit of the helper that stands for one thing |
| **steering** | turning one of these knobs, and letting the network go on calculating |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one picture, with u units and m units in the helper | O(u · m) | O(u · m) | O(u · m) |
| Space for the helper | O(u · m) | O(u · m) | O(u · m), and for large models that is enormous |
| Things that get a unit of their own | all of them | most of them | none, if calling costs nothing |

Here, we know what is in the pictures, and so we can check the helper. In a real language model, nobody knows that beforehand. There, people read hundreds of examples for each unit, and guess what they have in common.

## The code

From [untangle.py](untangle.py):

```python
class Narrow(nn.Module):
    """Twelve things have to go through six units, and come out again on the other side."""

    def __init__(self, units: int = 6) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.w, self.b = nn.Parameter(torch.randn(units, len(THINGS)) * 0.3), nn.Parameter(torch.zeros(len(THINGS)))

    def units(self, x: torch.Tensor) -> torch.Tensor:
        return x @ self.w.T

    def back(self, h: torch.Tensor) -> torch.Tensor:
        return relu(h @ self.w + self.b)

    def learn(self, rounds: int = 3000) -> Narrow:
        torch.set_num_threads(1)
        step = torch.optim.Adam(self.parameters(), lr=0.005)
        for r in range(rounds):
            x = scenes(512, r + 1)
            step.zero_grad()
            mse_loss(self.back(self.units(x)), x).backward()
            step.step()
        return self
```

```python
class Helper(nn.Module):
    """Many units, but only a few of them may call at the same time: each call costs a little. That forces it to give every thing a unit of its own."""

    def __init__(self, inside: int, many: int = 24) -> None:
        super().__init__()
        torch.manual_seed(1)
        self.out = nn.Parameter(normalize(torch.randn(many, inside), dim=1))
        self.into, self.b = nn.Parameter(self.out.detach().T.clone()), nn.Parameter(torch.zeros(many))

    def calls(self, h: torch.Tensor) -> torch.Tensor:
        return relu(h @ self.into + self.b)

    def back(self, c: torch.Tensor) -> torch.Tensor:
        return c @ normalize(self.out, dim=1)

    def learn(self, net: Narrow, price: float = 0.03, rounds: int = 4000) -> Helper:
        """It never sees what is in the pictures, but only the six numbers inside the network."""
        step = torch.optim.Adam(self.parameters(), lr=0.004)
        for r in range(rounds):
            with torch.no_grad():
                h = net.units(scenes(512, 50_000 + r))
            c = self.calls(h)
            step.zero_grad()
            (((self.back(c) - h) ** 2).sum(1).mean() + price * c.sum(1).mean()).backward()
            step.step()
        return self
```

```python
def learn(self, rounds: int = 3000) -> Narrow:
    torch.set_num_threads(1)
    step = torch.optim.Adam(self.parameters(), lr=0.005)
    for r in range(rounds):
        x = scenes(512, r + 1)
        step.zero_grad()
        mse_loss(self.back(self.units(x)), x).backward()
        step.step()
    return self
```

```python
def alike(calls: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
    """For each unit and each thing: does the unit call exactly when the thing is there? 1 means always, and 0 means that they have nothing in common."""
    a, b = calls - calls.mean(0), x - x.mean(0)
    return ((a.T @ b) / (a.norm(dim=0)[:, None] * b.norm(dim=0)[None] + 1e-9)).abs()
```

```python
def own_unit(calls: torch.Tensor, x: torch.Tensor, enough: float = 0.9) -> dict[str, int]:
    """Which things have a unit all to themselves?"""
    a = alike(calls, x)
    return {THINGS[t]: int(a[:, t].argmax()) for t in range(len(THINGS)) if a[:, t].max() > enough}
```

```python
def switch(net: Narrow, helper: Helper, x: torch.Tensor, unit: int, to: float) -> torch.Tensor:
    """Sets one unit of the helper to a value, changes nothing else, and lets the network go on calculating."""
    with torch.no_grad():
        h = net.units(x)
        c = helper.calls(h)
        new = c.clone()
        new[:, unit] = to
        return net.back(h + helper.back(new) - helper.back(c))
```

| File | What is in it |
| --- | --- |
| [untangle.py](untangle.py) | Untangling: a network with too few units puts several things into each of them. A helper with many units takes them apart again. |
| [demo.py](demo.py) | Follows twelve things that are squeezed into six units, and a helper that takes them apart. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_untangle.py](test_untangle.py) | Tests of the untangling. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving a unit a name because of one example | Look at all the pictures for which it calls, and also at those for which it is silent |
| Making calls too cheap | Then many units call at the same time, and everything stays tangled up |
| Believing that the helper has found everything | It only finds what occurs often enough. Rare things may remain hidden. |

## When to use it, and when not

- **Yes:** If you want to know what a network stores, or if you want to change one single thing in it
- **No:** As a proof that a model is harmless. You only see what the helper has found.

## Try it yourself

1. Why can twelve things live in six units without getting mixed up?

   <details><summary>Answer</summary>

   Because only one or two of them are there at the same time. If all twelve came at once, it would go wrong.

   </details>

2. What happens if calling costs nothing?

   <details><summary>Answer</summary>

   About five units call at the same time, and only 2 of 12 things get a unit of their own.

   </details>

3. How do you check that a unit really stands for the dog?

   <details><summary>Answer</summary>

   Turn it to zero, and see whether the dog disappears, and nothing else.

   </details>

## Sources

- Elhage and others, *Toy Models of Superposition*, 2022; Bricken and others, *Towards Monosemanticity*, 2023; Cunningham and others, *Sparse Autoencoders Find Highly Interpretable Features in Language Models*, 2023.

## The same, written in another way

- [06-looking-inside-v1](../06-looking-inside-v1): by hand

---

Trust and safety. [All projects](../../index.md)
