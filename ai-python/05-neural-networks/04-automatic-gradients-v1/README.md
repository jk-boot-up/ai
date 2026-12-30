# Automatic Gradients

**Give every number a memory, and it can tell you by itself what would change if it were a little larger.**

![every number knows where it comes from](docs/images/a-number-with-a-memory.svg)

Walking back with the blame is a fine idea, but nobody wants to write it again for each new network. So we teach the numbers to do it themselves.

Each number remembers what it was made from. When the result is known, you say one word, and the slopes run back through everything. The whole engine has about a hundred lines, and the great libraries work in exactly the same way.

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
| **computation graph** | the memory: which number was made from which |
| **autograd** | short for automatic gradients |
| **slope, or gradient** | how much the result changes if this number grows a little |
| **local rule** | each kind of sum knows only its own small rule |
| **topological order** | nobody sends the blame on before all their own blame has arrived |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time forwards, n small sums | O(n) | O(n) | O(n) |
| Time backwards | O(n) | O(n) | O(n) |
| Space | O(n) | O(n): every number is remembered | O(n) |

## The code

From [engine.py](engine.py):

```python
class Number:
    """A number with a memory. `slope` says how much the end result changes if this number grows by a little."""

    def __init__(self, value: float, made_from: tuple[Number, ...] = (), how: str = "") -> None:
        self.value, self.made_from, self.how = float(value), made_from, how
        self.slope = 0.0
        self.send_back: Callable[[], None] = lambda: None

    def __add__(self, other: Number | float) -> Number:
        other = other if isinstance(other, Number) else Number(other)
        out = Number(self.value + other.value, (self, other), "+")

        def send_back() -> None:
            self.slope += out.slope
            other.slope += out.slope
        out.send_back = send_back
        return out

    def __mul__(self, other: Number | float) -> Number:
        other = other if isinstance(other, Number) else Number(other)
        out = Number(self.value * other.value, (self, other), "*")

        def send_back() -> None:
            self.slope += other.value * out.slope
            other.slope += self.value * out.slope
        out.send_back = send_back
        return out

    def __pow__(self, power: float) -> Number:
        out = Number(self.value**power, (self,), f"^{power:g}")

        def send_back() -> None:
            self.slope += power * self.value ** (power - 1) * out.slope
        out.send_back = send_back
        return out

    def tanh(self) -> Number:
        """Bends the number into the space between -1 and 1."""
        out = Number(math.tanh(self.value), (self,), "tanh")

        def send_back() -> None:
            self.slope += (1 - out.value**2) * out.slope
        out.send_back = send_back
        return out

    __radd__, __rmul__ = __add__, __mul__

    def __neg__(self) -> Number:
        return self * -1

    def __sub__(self, other: Number | float) -> Number:
        return self + (-other)

    def __rsub__(self, other: float) -> Number:
        return -self + other

    def __truediv__(self, other: Number | float) -> Number:
        return self * (other**-1 if isinstance(other, Number) else 1 / other)

    def history(self) -> list[Number]:
        """All numbers that this one is made from, each one after its own parts. O(numbers)."""
        order, seen, waiting = [], set(), [(self, False)]
        while waiting:
            n, ready = waiting.pop()
            if ready:
                order.append(n)
            elif id(n) not in seen:
                seen.add(id(n))
                waiting.append((n, True))
                waiting.extend((part, False) for part in n.made_from)
        return order

    def backward(self) -> None:
        """Works out all slopes in one walk back. Each number waits until everybody who used it has sent its share."""
        order = self.history()
        for n in order:
            n.slope = 0.0
        self.slope = 1.0
        for n in reversed(order):
            n.send_back()
```

```python
def neuron(weights: list[Number], inputs: list[float]) -> Number:
    """The last weight is the bias."""
    return (sum((w * x for w, x in zip(weights[:-1], inputs, strict=True)), Number(0)) + weights[-1]).tanh()
```

| File | What is in it |
| --- | --- |
| [engine.py](engine.py) | A small engine for slopes: every number remembers how it was made, and can send its blame back. |
| [demo.py](demo.py) | Follows a lemonade stand that asks what would raise its profit, and lets the numbers answer by themselves. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_engine.py](test_engine.py) | Tests of every rule, compared with trying it out. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Overwriting the slope when a number is used twice | Add the shares. Both ways count. |
| Forgetting to set the slopes back to zero | Otherwise the last round is still inside |
| Sending blame on too early | First wait for everybody who used the number |

## When to use it, and when not

- **Yes:** To understand what the libraries do
- **Yes:** Small formulas whose slopes you do not want to work out by hand
- **No:** Real training: each single number is an object here, and that is thousands of times slower than whole tables

## Try it yourself

1. y = x · x · x. What does the engine say for x = 2?

   <details><summary>Answer</summary>

   12, because 4 comes back along each of three ways.

   </details>

2. What does the rule for division look like?

   <details><summary>Answer</summary>

   It needs none of its own: a / b is a · b⁻¹.

   </details>

3. Add a new bend: below zero becomes zero. What is its rule?

   <details><summary>Answer</summary>

   Pass the slope on if the number is above zero, otherwise pass on nothing.

   </details>

## Sources

- Wengert, 1964; Karpathy, *micrograd*, 2020, is the model for this small form.

## The same, written in another way

- 04-automatic-gradients-v2: with the usual library, not written yet

---

Neural networks. [All projects](../../index.md)
