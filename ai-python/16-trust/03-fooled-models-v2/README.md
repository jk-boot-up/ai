# Fooled Models

**A new defence stops every attack, and everybody is relieved. Then somebody simply comes in through another door.**

![the door is locked, and the window is open](docs/images/it-only-looks-like-a-defence.svg)

Our first attack took a single large step. Now a library works out the direction, and we take many small steps, choose a goal, or put a sticker on the picture that nearly always says the same thing.

Then you test two defences. One of them seems to be perfect, and is worth nothing. The other one only helps a little, but it really does. How to tell the two apart is the most important thing in this project.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 41 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **projected gradient descent** | many small steps, never further than a fixed distance from the original |
| **targeted attack** | the model should say something that we have chosen |
| **adversarial patch** | a sticker that works on nearly any picture |
| **gradient masking** | the direction is hidden, but the weakness is still there |
| **transfer** | pictures made for one network also fool another one |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for an attack with s steps | O(1) calculation back and forth | O(s) | O(s) |
| Time for practising with fooled pictures | O(s) times normal learning | O(s) times | O(s) times |
| Protection | against the attack that was practised | less against stronger ones | none against completely different ones |

## The code

From [attack.py](attack.py):

```python
def one_step(net: Says, x: torch.Tensor, y: torch.Tensor, much: float) -> torch.Tensor:
    """The attack that we built by hand: one large step in the worst direction."""
    x = x.clone().requires_grad_()
    way = torch.autograd.grad(cross_entropy(net(x), y), x)[0].sign()
    return (x + much * way).clamp(0, 1).detach()
```

```python
def many_steps(net: Says, x: torch.Tensor, y: torch.Tensor, much: float, steps: int = 10, goal: int | None = None) -> torch.Tensor:
    """Many small steps. After each one, it looks again, and never goes further than `much` from the original.
    With a goal, it does not run away from the right answer, but towards a wrong one that we have chosen."""
    now, want = x.clone(), y if goal is None else torch.full_like(y, goal)
    for _ in range(steps):
        now.requires_grad_()
        way = torch.autograd.grad(cross_entropy(net(now), want), now)[0].sign() * (1 if goal is None else -1)
        now = (now + much / 4 * way).detach()
        now = torch.min(torch.max(now, x - much), x + much).clamp(0, 1)
    return now
```

```python
def sticker(net: Says, x: torch.Tensor, y: torch.Tensor, goal: int, size: int = 4, steps: int = 40) -> torch.Tensor:
    """One small square that is stuck onto any picture, and always says the same thing. It is not hidden at all."""
    s = torch.full((1, 1, size, size), 0.5)
    for _ in range(steps):
        s.requires_grad_()
        way = torch.autograd.grad(cross_entropy(net(stick(x, s)), torch.full_like(y, goal)), s)[0]
        s = (s - 0.1 * way.sign()).clamp(0, 1).detach()
    return s
```

```python
def coarse(net: Says) -> Says:
    """A defence that sounds good: every dot is rounded to black, white or grey first. Tiny changes disappear, and so does the direction."""
    return lambda x: net((x * 2).round() / 2)
```

```python
def learn(net: nn.Sequential, x: torch.Tensor, y: torch.Tensor, much: float = 0, rounds: int = 12) -> nn.Sequential:
    """With `much`, it practises only with fooled pictures, made by the strong attack."""
    torch.set_num_threads(1)
    g, step = torch.Generator().manual_seed(0), torch.optim.Adam(net.parameters(), lr=0.002)
    for _ in range(rounds):
        for part in torch.randperm(len(x), generator=g).split(64):
            bx = many_steps(net, x[part], y[part], much, 5) if much else x[part]
            step.zero_grad()
            cross_entropy(net(bx), y[part]).backward()
            step.step()
    return net.eval()
```

```python
def right(net: Says, x: torch.Tensor, y: torch.Tensor) -> float:
    with torch.no_grad():
        return float((net(x).argmax(1) == y).float().mean())
```

| File | What is in it |
| --- | --- |
| [attack.py](attack.py) | Stronger attacks on a larger network: many small steps, a chosen goal, a sticker that always works, and a defence that only looks like one. |
| [demo.py](demo.py) | Follows stronger and stronger attacks on a network, and two defences, of which only one is real. |
| [test_attack.py](test_attack.py) | Tests of the attacks. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Testing a defence only with the attack that it was built for | Also attack it by other routes, for example with pictures from a similar network |
| Being relieved when an attack simply does nothing | If not a single picture changes, the direction is only hidden |
| Relying on nobody knowing the model | Pictures made for another network will do |

## When to use it, and when not

- **Yes:** To find out how much a model can take, before somebody else tries it
- **No:** Attacks on systems that do not belong to you, if nobody has allowed it

## Try it yourself

1. One step brings it down to 60 percent, and ten small ones to 55. Why are small ones stronger?

   <details><summary>Answer</summary>

   After every step, it looks again for the worst direction.

   </details>

2. Why does the attack do nothing against rounding?

   <details><summary>Answer</summary>

   A tiny change makes no difference to the rounded picture. So there is no direction to be seen.

   </details>

3. How did we find out that the rounding does not protect?

   <details><summary>Answer</summary>

   With pictures that were made for a similar network. Then only 38 percent were right.

   </details>

## Sources

- Madry and others, *Towards Deep Learning Models Resistant to Adversarial Attacks*, 2018; Athalye, Carlini and Wagner, *Obfuscated Gradients Give a False Sense of Security*, 2018; Brown and others, *Adversarial Patch*, 2017.

## The same, written in another way

- [03-fooled-models-v1](../03-fooled-models-v1): by hand

---

Trust and safety. [All projects](../../index.md)
