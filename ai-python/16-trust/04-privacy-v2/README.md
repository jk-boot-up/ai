# Learning Without Giving Anything Away

**A network knows by heart what six hundred people have told it. A spy finds out who they are. How do you make it forget?**

![nobody may pull too hard, and then there is noise](docs/images/everybody-may-pull-a-little.svg)

With a count, a little noise was enough to protect Ben. But a network has thousands of weights, and all of them have seen the data. Can it give somebody away, too? A spy shows that it can.

A library helps. While the network is learning, it looks at each person separately, limits how hard anybody may pull, and adds noise. In the end, it even tells you how much could have leaked out. And there is a surprise: the network does not get worse that way, but better.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 11 seconds and about 450 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **membership inference** | finding out whether somebody was among the training data |
| **DP-SGD** | learning with a limit for each person, and with noise |
| **clipping** | cutting off whoever pulls too hard |
| **epsilon** | how much can leak out at most: the smaller, the safer |
| **memorising** | knowing single examples by heart, instead of learning a rule |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round with n people and w weights | O(n · w) | O(n · w) | O(n · w), but several times slower than usual |
| Space for a handful of b people | O(w) | O(b · w), each has their own pull | O(b · w) |
| What can leak out after r rounds | less with more people | grows with the root of r | grows with r |

The measure says what the very best spy could find out in the worst case. Our simple spy finds out much less. The protection has to hold against spies who are not born yet, too. For real data, also switch on the secure random numbers of the library (secure_mode): ours can be repeated, so that everybody sees the same result.

## The code

From [school.py](school.py):

```python
def learn(x: torch.Tensor, y: torch.Tensor, rounds: int = 200) -> nn.Sequential:
    """The usual way: it goes on until it knows everything by heart."""
    torch.set_num_threads(1)
    net = network()
    step = torch.optim.Adam(net.parameters(), lr=0.01)
    for _ in range(rounds):
        step.zero_grad()
        cross_entropy(net(x), y).backward()
        step.step()
    return net.eval()
```

```python
def learn_privately(x: torch.Tensor, y: torch.Tensor, noise: float, rounds: int = 20, pull: float = 1.0) -> tuple[nn.Module, float]:
    """The library looks at each person separately, cuts off whoever pulls too hard, and adds noise. In the end, it says how much could have leaked out."""
    torch.set_num_threads(1)
    net, g = network(), torch.Generator().manual_seed(0)
    step = torch.optim.SGD(net.parameters(), lr=0.5)
    engine = PrivacyEngine(accountant="rdp")
    net, step, handfuls = engine.make_private(
        module=net,
        optimizer=step,
        data_loader=DataLoader(TensorDataset(x, y), batch_size=60),
        noise_multiplier=noise,
        max_grad_norm=pull,
        noise_generator=g,
        poisson_sampling=True,
    )
    torch.manual_seed(1)
    for _ in range(rounds):
        for bx, by in handfuls:
            if len(bx):
                step.zero_grad()
                cross_entropy(net(bx), by).backward()
                step.step()
    return net.eval(), float(engine.get_epsilon(delta=1e-3))
```

```python
def spy(net: nn.Module, inside: tuple, outside: tuple) -> float:
    """Was this person among the training data? The spy takes one from inside and one from outside, and points to the one that surprises the network less.
    50 in 100 means that they are only guessing."""
    a, b = surprise(net, *inside), surprise(net, *outside)
    return float(((a[:, None] < b[None]).float() + 0.5 * (a[:, None] == b[None]).float()).mean())
```

```python
def surprise(net: nn.Module, x: torch.Tensor, y: torch.Tensor) -> torch.Tensor:
    with torch.no_grad():
        return cross_entropy(net(x), y, reduction="none")
```

```python
def people(n: int = 600, seed: int = 0) -> tuple[torch.Tensor, ...]:
    """Everybody has given one handwritten digit. Every tenth label is wrong, and that is the secret which only this person has.
    The first half is used for training, and the other half is never shown to the network."""
    d, rng = load_digits(), np.random.default_rng(seed)
    order = rng.permutation(len(d.target))[: 2 * n + 500]
    x, y = torch.tensor(d.data[order] / 16, dtype=torch.float32), torch.tensor(d.target[order])
    odd = torch.tensor(rng.random(len(y)) < 0.1)
    told = torch.where(odd, (y + torch.tensor(rng.integers(1, 10, len(y)))) % 10, y)
    return x[:n], told[:n], x[n : 2 * n], told[n : 2 * n], x[2 * n :], y[2 * n :]
```

| File | What is in it |
| --- | --- |
| [school.py](school.py) | Training a whole network without remembering anybody: every person may only pull a little, and then there is noise. |
| [demo.py](demo.py) | Follows a spy who asks a network who has been in its school. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_school.py](test_school.py) | Tests of the school. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Thinking that a model contains no data | It may know single people by heart, and then somebody can ask it for them |
| Turning the noise up to the maximum | Then nobody finds anything out, and the network does not learn anything, either |
| Looking around first, and then only protecting the last training | Every attempt with the real data lets a little out. All of them have to be added up. |

## When to use it, and when not

- **Yes:** If a model learns from illnesses, letters, or money matters, and is given to others afterwards
- **No:** If the data are public anyway, or if there are only a few dozen people. Then the noise drowns everything.

## Try it yourself

1. The spy is right in 52 of 100 cases. How good is that?

   <details><summary>Answer</summary>

   Hardly better than a coin, which would be right in 50.

   </details>

2. Why does the protected network read new digits better?

   <details><summary>Answer</summary>

   It cannot learn the strange answers by heart, and so it learns the rule instead.

   </details>

3. 75 people or 600: with which is the protection better, with the same noise?

   <details><summary>Answer</summary>

   With 600. The more people there are, the less a single one stands out.

   </details>

## Sources

- Abadi and others, *Deep Learning with Differential Privacy*, 2016; Shokri and others, *Membership Inference Attacks Against Machine Learning Models*, 2017; Yousefpour and others, *Opacus*, 2021.

## The same, written in another way

- [04-privacy-v1](../04-privacy-v1): by hand

---

Trust and safety. [All projects](../../index.md)
