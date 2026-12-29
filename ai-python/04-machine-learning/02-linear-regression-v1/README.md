# Linear Regression

**What is a fair price for a flat? Draw a straight line through twenty others, and read it off.**

![no other line is closer to the dots](docs/images/the-best-line.svg)

Linear regression draws a straight line through points, so that the line is as close to all of them as possible. It is the oldest method of machine learning, more than two hundred years old, and still one of the most useful.

It is also the smallest neural network there is: one number to multiply with, one number to add. Everything that you see here, the loss, the slope and the steps downhill, comes back in the largest models.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **weight, or slope** | how much the price grows for one more square metre |
| **bias, or intercept** | the start of the line |
| **residual** | how far a point lies above or below the line |
| **mean squared error** | square all these distances, and take the average |
| **R squared** | the share of the differences that the line explains |
| **outlier** | a point that is far away from all others |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, exact, n points | O(n) | O(n) | O(n) |
| Time, downhill, s steps | O(n) | O(s · n) | O(s · n), or it runs away if the rate is too large |
| Space | O(1) | O(1) | O(n) |
| Quality | the points lie along a line: excellent | a useful first guess | a bent relation, or one palace: misleading |

## The code

From [line.py](line.py):

```python
@dataclass(frozen=True)
class Line:
    """price = slope * size + start"""

    slope: float
    start: float

    def price(self, size: float) -> float:
        return self.slope * size + self.start
```

```python
def loss(line: Line, sizes: list[float], prices: list[float]) -> float:
    """The mean of the squared mistakes. Large mistakes count much more than small ones."""
    return sum((line.price(x) - y) ** 2 for x, y in zip(sizes, prices, strict=True)) / len(sizes)
```

```python
def exact(sizes: list[float], prices: list[float]) -> Line:
    """The best line, worked out directly: how size and price vary together, divided by how the size varies. O(n)."""
    mx, my = sum(sizes) / len(sizes), sum(prices) / len(prices)
    spread = sum((x - mx) ** 2 for x in sizes)
    if spread == 0:
        raise ValueError("all sizes are the same: no line can be found")
    slope = sum((x - mx) * (y - my) for x, y in zip(sizes, prices, strict=True)) / spread
    return Line(slope, my - slope * mx)
```

```python
def downhill(sizes: list[float], prices: list[float], rate: float = 0.1, steps: int = 200) -> list[Line]:
    """Gradient descent, returning the line after each step. O(steps * n).

    The sizes are brought to a small scale first, around 0. Otherwise one direction would be far steeper than the other.
    """
    n = len(sizes)
    mx = sum(sizes) / n
    scale = (sum((x - mx) ** 2 for x in sizes) / n) ** 0.5
    small = [(x - mx) / scale for x in sizes]
    a = b = 0.0
    lines = []
    for _ in range(steps + 1):
        lines.append(Line(a / scale, b - a * mx / scale))
        mistakes = [a * x + b - y for x, y in zip(small, prices, strict=True)]
        a -= rate * 2 * sum(m * x for m, x in zip(mistakes, small, strict=True)) / n
        b -= rate * 2 * sum(mistakes) / n
    return lines
```

| File | What is in it |
| --- | --- |
| [line.py](line.py) | A straight line through points: the exact way, and the way downhill. |
| [demo.py](demo.py) | Follows somebody who looks for a flat, and wants to know what a fair price is. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_line.py](test_line.py) | Tests: the exact line is the best one, and walking downhill arrives at it. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reading the line where there are no points | A flat with 0 square metres does not cost 73 thousand. Stay between the smallest and the largest flat. |
| Not looking at the points first | Always draw them. One palace can spoil everything. |
| Walking downhill with sizes like 100 and start values like 1 | Bring the numbers to one scale first, or the walk zigzags |
| Believing that the size causes the whole price | The line shows what goes together. It does not prove a cause. |

## When to use it, and when not

- **Yes:** A number has to be predicted, and more of one thing means more of the other
- **Yes:** When people want to understand the answer
- **No:** Clearly bent relations, unless you give the model bent columns too

## Try it yourself

1. What does the best line say about 100 square metres?

   <details><summary>Answer</summary>

   2.61 · 100 + 73 = 334 thousand.

   </details>

2. Why are the mistakes squared, and not just added?

   <details><summary>Answer</summary>

   Mistakes above and below would cancel out. Squares also punish large mistakes more.

   </details>

3. How could you make the line care less about the palace?

   <details><summary>Answer</summary>

   Use the plain size of the mistakes in place of their squares, or leave out what is clearly not a normal flat.

   </details>

## Sources

- Legendre, 1805, and Gauss, 1809, both on the method of least squares.
- The flats are made up.

## The same, written in another way

- [02-linear-regression-v2](../02-linear-regression-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
