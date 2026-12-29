# Gradient Descent

**The best price for lemonade is found by small steps downhill. Almost every AI model learns in just this way.**

![each step is shorter than the one before](docs/images/one-step-after-another.svg)

Gradient descent is the way almost every model in this course learns, from a line through a few points to the largest language model. It is one sentence: feel the slope, take a small step downhill, and repeat.

The only thing that you choose is the length of the steps, the learning rate. Most of the trouble with training comes from it, so this project tries five of them.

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
| **loss** | a number that says how bad things are. Learning means making it smaller. |
| **learning rate** | how long the steps are, compared with the slope |
| **step, or update** | new place = old place - learning rate · slope |
| **converge** | to settle down: the steps become so small that nothing changes any more |
| **local minimum** | a valley that is lower than everything around it, but perhaps not the lowest of all |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Steps | 1, with the perfect step length | a few dozen | never arrives: the steps are far too small, or it runs away |
| Time of one step | O(n) for n numbers | O(n) | O(n), times the number of examples |
| Space | O(n), only the place | O(n) | O(n) |
| Quality | one valley: always the best place | several valleys: a good one | it ends in a poor valley, because of the start |

## The code

From [descent.py](descent.py):

```python
def descend(slope: Callable[[float], float], start: float, rate: float, most: int = 1000, flat: float = 1e-3) -> Walk:
    """Goes against the slope: new place = old place - rate * slope. Stops where it is flat, or after `most` steps."""
    places = [start]
    for _ in range(most):
        s = slope(places[-1])
        if abs(s) < flat:
            return Walk(places, "arrived")
        places.append(places[-1] - rate * s)
        if abs(places[-1]) > 1e6:
            return Walk(places, "ran away")
    return Walk(places, "too slow")
```

```python
def profit(price: float) -> float:
    """The profit of a day at the lemonade stand: 100 - 20 * price cups are sold, and each costs 1 to make."""
    return (price - 1) * (100 - 20 * price)
```

```python
def loss_slope(price: float) -> float:
    """The slope of the loss. The loss is the profit with a minus sign, so its lowest place is the best price."""
    return 40 * price - 120
```

| File | What is in it |
| --- | --- |
| [descent.py](descent.py) | Walking downhill step by step, until the ground is flat. |
| [demo.py](demo.py) | Follows a child who sells lemonade and looks for the best price, one small change after another. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_descent.py](test_descent.py) | Tests of the walk downhill. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A learning rate that is too large: the loss jumps up and down, or grows without end | Divide it by ten and try again |
| A learning rate that is too small: nothing seems to happen | Multiply it by three until the loss falls clearly |
| Going along the slope and not against it | Minus, not plus. If the loss grows from the very first step, look here. |

## When to use it, and when not

- **Yes:** Any model with a smooth loss, above all with many numbers
- **No:** A problem with an exact formula, or with three numbers: just work it out, or try them all

## Try it yourself

1. Each cup now costs 2 to make. What is the best price?

   <details><summary>Answer</summary>

   The profit is (p - 2)(100 - 20p), the slope of the loss is 40p - 140, and the best price is 3.5.

   </details>

2. Why does the rate 0.025 arrive in one single step?

   <details><summary>Answer</summary>

   The slope changes by 40 for each unit of the price, and 1 / 40 is 0.025. For real models nobody knows this number.

   </details>

3. How could you find the better of the two valleys?

   <details><summary>Answer</summary>

   Start from several places, and keep the lowest end.

   </details>

## Sources

- Cauchy described the method in 1847.

---

The mathematics. [All projects](../../index.md)
