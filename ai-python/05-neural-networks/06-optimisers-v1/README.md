# Optimisers

**Four hikers go down the same valley in the fog. One zigzags, one rolls like a ball, and one is called Adam.**

![zigzag, or rolling on](docs/images/a-rolling-ball.svg)

Backpropagation says which way is down. But how large should the step be? And is it wise to follow every turn of the ground?

This project builds the four most important ways by hand, in a few lines each: plain steps, a rolling ball, own step sizes for every weight, and Adam, which combines the last two and trains most networks today.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **learning rate** | how large the steps are |
| **momentum** | the ball rolls on, and the slope only changes its speed |
| **RMSprop** | every weight gets its own step size |
| **Adam** | a rolling ball with own step sizes |
| **stochastic gradient** | a slope that was only measured on a few examples, and so is a bit wrong |
| **learning rate schedule** | a plan for how the steps get smaller |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one step, w weights | O(w) | O(w) | O(w) |
| Extra space | plain: none | ball, own steps: w numbers | Adam: 2 · w numbers |
| Steps in a valley that is k times steeper across | round valley: one | ball: about √k | plain: about k; too large a step flies out |

## The code

From [downhill.py](downhill.py):

```python
@dataclass
class Plain:
    """Takes a step against the slope. O(weights), and remembers nothing."""

    rate: float

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        return w - self.rate * slope
```

```python
@dataclass
class Ball:
    """Momentum: rolls on, and the slope only changes its speed."""

    rate: float
    keep: float = 0.9
    speed: np.ndarray | float = 0.0

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.speed = self.keep * self.speed + slope
        return w - self.rate * self.speed
```

```python
@dataclass
class OwnSteps:
    """RMSprop: every weight gets its own step size. Where it is usually steep, the steps are small."""

    rate: float
    keep: float = 0.99
    steep: np.ndarray | float = 0.0

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.steep = self.keep * self.steep + (1 - self.keep) * slope**2
        return w - self.rate * slope / (np.sqrt(self.steep) + 1e-8)
```

```python
@dataclass
class Adam:
    """A rolling ball with its own step size for every weight. At the beginning, both memories are still empty, and that is corrected."""

    rate: float
    keep: float = 0.9
    keep_steep: float = 0.999
    speed: np.ndarray | float = 0.0
    steep: np.ndarray | float = 0.0
    count: int = field(default=0)

    def step(self, w: np.ndarray, slope: np.ndarray) -> np.ndarray:
        self.count += 1
        self.speed = self.keep * self.speed + (1 - self.keep) * slope
        self.steep = self.keep_steep * self.steep + (1 - self.keep_steep) * slope**2
        speed, steep = self.speed / (1 - self.keep**self.count), self.steep / (1 - self.keep_steep**self.count)
        return w - self.rate * speed / (np.sqrt(steep) + 1e-8)
```

| File | What is in it |
| --- | --- |
| [downhill.py](downhill.py) | Different ways down the same hill: plain steps, a rolling ball, own step sizes, and Adam, which does both. |
| [demo.py](demo.py) | Follows four hikers who go down the same valley in the fog, each in their own way. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_downhill.py](test_downhill.py) | Tests of all four ways, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A step size that is a little too large | The numbers explode. Make it ten times smaller, and try again. |
| The same step size for all methods | Adam usually needs a much smaller one than plain steps |
| Large steps until the end | Near the bottom, you jump back and forth. Make them smaller and smaller. |

## When to use it, and when not

- **Yes:** Adam as the first choice
- **Yes:** The ball for networks with pictures, if you have time to find a good step size
- **No:** Plain steps in narrow valleys

## Try it yourself

1. The slope is 50 across. How far does a plain step with 0.035 go?

   <details><summary>Answer</summary>

   50 · 0.035 = 1.75. That is over to the other side of the valley.

   </details>

2. Why does Adam move by exactly 0.3 in both directions at the first step?

   <details><summary>Answer</summary>

   It divides the slope by its own size, so only the direction is left.

   </details>

3. What happens to the ball at the bottom?

   <details><summary>Answer</summary>

   It rolls a bit too far, and comes back.

   </details>

## Sources

- Polyak, 1964, for the ball; Tieleman and Hinton, 2012, for own steps; Kingma and Ba, *Adam*, 2015.

## The same, written in another way

- [06-optimisers-v2](../06-optimisers-v2): with the usual library

---

Neural networks. [All projects](../../index.md)
