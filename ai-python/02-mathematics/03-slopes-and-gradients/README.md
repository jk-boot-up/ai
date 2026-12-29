# Slopes and Gradients

**A walker in thick fog feels how steep the ground is, and knows from that alone where the valley lies.**

![a path that falls and rises again](docs/images/lost-in-the-fog.svg)

How does a computer learn? It makes a mistake, and then it asks for each of its numbers: if I turn this one up a little, does the mistake get larger or smaller? The answer is a slope.

The school word for it is "derivative", and it frightens many people. It should not. A slope says how fast something changes when you change something else a tiny bit. With many numbers there is one slope for each of them, and the list of all slopes is called the gradient. This project measures them, without any rules to learn by heart.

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
| **slope, or derivative** | how much the height changes for each step along, measured with a very small step |
| **gradient** | the list of the slopes in all directions. It points to where it goes up the most. |
| **chain rule** | when one change drives another, the slopes are multiplied |
| **minimum** | the lowest place; there the ground is flat |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to measure n slopes | O(n) calls | O(n) calls | O(n) calls, too slow for millions of numbers |
| Space | O(1) | O(n) | O(n) |
| How exact | a small step to both sides: many digits | a step of 0.1 to one side: off by 0.1 | a far too small step: the computer sees no change at all, and says 0 |

A neural network has millions of numbers, and measuring each one is hopeless. The project about backpropagation finds all slopes in one single pass, with the chain rule.

## The code

From [slopes.py](slopes.py):

```python
def slope(f: Callable[[float], float], x: float, step: float = 1e-5) -> float:
    """Measures how much f changes around x: a tiny step to both sides, up divided by along. Costs two calls of f."""
    return (f(x + step) - f(x - step)) / (2 * step)
```

```python
def gradient(f: Callable[[Point], float], point: Point, step: float = 1e-5) -> Point:
    """One slope for each direction, while all others stand still. Costs two calls of f for each number of the point."""
    out = []
    for i in range(len(point)):
        ahead, behind = list(point), list(point)
        ahead[i] += step
        behind[i] -= step
        out.append((f(ahead) - f(behind)) / (2 * step))
    return out
```

```python
def chain(outer_slope: float, inner_slope: float) -> float:
    """The chain rule: if y changes 3 times as fast as x, and z 2 times as fast as y, then z changes 6 times as fast as x."""
    return outer_slope * inner_slope
```

```python
def hill(x: float) -> float:
    """The height of the path in metres, x hundred metres from the village. Its lowest place is at 3."""
    return (x - 3) ** 2 + 1
```

| File | What is in it |
| --- | --- |
| [slopes.py](slopes.py) | How steep is it here? The slope of a curve, and the gradient of a landscape. |
| [demo.py](demo.py) | Follows a walker in the fog who can only feel how steep the ground is under the feet. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_slopes.py](test_slopes.py) | Tests of the measured slopes against the ones that are known exactly. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A step that is as small as possible | Computers round. Something like 0.00001 to both sides is good. |
| Going in the direction of the gradient to get lower | It points uphill. Go against it. |
| Believing that flat means lowest | The top of a hill is flat too, and so is a small hollow half way down |

## When to use it, and when not

- **Yes:** Checking slopes that were worked out in another way
- **Yes:** Functions with few numbers
- **No:** Training a network by measuring: use backpropagation

## Try it yourself

1. What is the slope of the path at 4?

   <details><summary>Answer</summary>

   2. The slope there is twice the distance from the lowest place, which is at 3.

   </details>

2. At which place is the slope 10?

   <details><summary>Answer</summary>

   At 8.

   </details>

3. A tap fills 3 cups in a minute, and a cup has 2 decilitres. How many decilitres in a minute?

   <details><summary>Answer</summary>

   3 times 2 is 6. That is the chain rule.

   </details>

---

The mathematics. [All projects](../../index.md)
