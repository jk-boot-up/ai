# Automatic Gradients with PyTorch

**The same numbers with a memory, but now a thousand lemonade stands answer at once.**

![at the top of the hill, the slope is zero](docs/images/a-thousand-stands-at-once.svg)

PyTorch does what our small engine did, only with whole tables in place of single numbers. That makes it thousands of times faster, and it runs on graphics chips as well.

Two traps catch nearly every beginner: slopes that pile up, and results that have lost their memory. Both are shown here, together with a rule that we write ourselves.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 210 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tensor** | a table with any number of dimensions |
| **`requires_grad`** | this tensor wants to know its slope |
| **`backward()`** | sends the blame back through the memory |
| **`no_grad()`** | calculates without remembering, for example when the model is only used |
| **straight-through** | pretending on the way back that rounding never happened |
| **gradcheck** | PyTorch compares its slopes with trying it out |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for all slopes, n operations | O(n), about as long as forwards | O(n), about two to three times | O(n) |
| Space | O(1) without a memory | O(n): all numbers in between are kept | O(n) |
| Slope of the slope | O(n) in one direction | O(n) in one direction | O(inputs · n) for the full table |

## The code

From [engine.py](engine.py):

```python
def profit(price: torch.Tensor, lemons: torch.Tensor) -> torch.Tensor:
    """The lemonade stand, for one price or for a thousand at once."""
    guests = 40 - price * 10 + lemons * 4
    return guests * (price - lemons * 0.3)
```

```python
def slopes(f: Callable[..., torch.Tensor], *values: float | list[float]) -> list[torch.Tensor]:
    """The slope of f for each input."""
    inputs = [torch.tensor(v, dtype=torch.float64, requires_grad=True) for v in values]
    f(*inputs).sum().backward()
    return [i.grad for i in inputs]
```

```python
def climb(price: float, lemons: float, steps: int, rate: float = 0.02) -> tuple[float, float, float]:
    """Walks uphill with the slopes, and never puts more than six lemons into a jug."""
    p, n = (torch.tensor(v, dtype=torch.float64, requires_grad=True) for v in (price, lemons))
    for _ in range(steps):
        profit(p, n).backward()
        with torch.no_grad():                       # these steps are not part of the formula
            p += rate * p.grad
            n += rate * n.grad
            n.clamp_(0, 6)
        p.grad, n.grad = None, None                 # otherwise the next slopes would be added on top
    return p.item(), n.item(), profit(p, n).item()
```

```python
class Doubt(torch.autograd.Function):
    """A rule of our own: rounds on the way forwards, and pretends on the way back that nothing was rounded."""

    @staticmethod
    def forward(ctx, x: torch.Tensor) -> torch.Tensor:
        return x.round()

    @staticmethod
    def backward(ctx, slope: torch.Tensor) -> torch.Tensor:
        return slope
```

```python
def second_slope(f: Callable[[torch.Tensor], torch.Tensor], x: float) -> tuple[float, float]:
    """The slope, and the slope of the slope."""
    v = torch.tensor(x, dtype=torch.float64, requires_grad=True)
    (first,) = torch.autograd.grad(f(v), v, create_graph=True)
    (second,) = torch.autograd.grad(first, v)
    return first.item(), second.item()
```

| File | What is in it |
| --- | --- |
| [engine.py](engine.py) | The same engine in PyTorch: whole tables remember how they were made, and send their slopes back. |
| [demo.py](demo.py) | Follows the lemonade stand again, now with a library that asks a thousand stands at once. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_engine.py](test_engine.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Slopes pile up | Clear them before each round, with `zero_grad()` |
| Changing a weight inside the formula | Do the step within `no_grad()` |
| Storing the loss itself in a list | It keeps its whole memory. Store `loss.item()`. |

## When to use it, and when not

- **Yes:** For everything that is to be learned with slopes
- **No:** Steps that have no slope at all, such as choosing the largest one. There you need a trick.

## Try it yourself

1. Why is the slope 18 after asking three times?

   <details><summary>Answer</summary>

   6 + 6 + 6. PyTorch adds, because a number may be used in several places.

   </details>

2. What is the slope of rounding, really?

   <details><summary>Answer</summary>

   Zero nearly everywhere. Nothing could be learned through it, and that is why we pretend.

   </details>

3. At which price is the profit highest with three lemons?

   <details><summary>Answer</summary>

   At 3.05, where the slope is zero.

   </details>

## Sources

- Paszke and others, *PyTorch*, 2019; Bengio, Léonard and Courville, 2013, for the straight-through trick.

## The same, written in another way

- [04-automatic-gradients-v1](../04-automatic-gradients-v1): by hand

---

Neural networks. [All projects](../../index.md)
