# Distributions and Sampling

**A bus never takes the same time twice. But ten thousand trips have a shape, and the shape can be trusted.**

![ten thousand trips in boxes](docs/images/many-trips-have-a-shape.svg)

One single event cannot be predicted. Many of them together can. A distribution says how often each result comes up, and for a surprising number of things it has the same shape: a bell.

This project makes thousands of bus trips, describes them with two numbers, and shows the most useful rule about asking people: to be twice as exact, you need four times as many answers.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 230 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **distribution** | how often each possible result comes up |
| **mean** | the usual average: add everything up, and divide by how many there are |
| **standard deviation** | how far values usually lie from the mean |
| **normal distribution** | the bell curve: many small, independent things added up |
| **sample** | the few that you asked, in place of all |
| **seed** | the starting point of random numbers; the same seed gives the same numbers again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n values | O(n) | O(n) | O(n) |
| Space | O(1), if values are added up one by one | O(n) | O(n) |
| How exact an average is | many answers: very | off by the deviation, divided by the root of n | one single answer: no idea |
| Two deviations cover | a bell: 95% of all | most shapes: about 90 to 95% | any shape at all: at least 75% |

## The code

From [waiting.py](waiting.py):

```python
def trips(n: int, rng: np.random.Generator) -> np.ndarray:
    """Minutes of n bus trips: ten traffic lights, and at each one the bus waits between 0 and 2 minutes, plus 20 minutes of driving."""
    return 20 + rng.uniform(0, 2, size=(n, 10)).sum(axis=1)
```

```python
def summary(values: np.ndarray) -> tuple[float, float]:
    """The mean, and the standard deviation: how far values usually lie from the mean."""
    mean = values.sum() / len(values)
    return float(mean), float(np.sqrt(((values - mean) ** 2).sum() / len(values)))
```

```python
def spread_of_averages(size: int, repeats: int, rng: np.random.Generator) -> float:
    """Asks `size` passengers for their time, takes the average, and repeats. How much do these averages differ?"""
    averages = trips(size * repeats, rng).reshape(repeats, size).mean(axis=1)
    return summary(averages)[1]
```

```python
def draw(chances: dict[str, float], n: int, rng: np.random.Generator) -> dict[str, int]:
    """Draws n times from a list of things with different chances, with the numbers from 0 to 1 laid out as a ruler."""
    names = list(chances)
    ends = np.cumsum([chances[name] for name in names])
    if not np.isclose(ends[-1], 1):
        raise ValueError("the chances have to add up to 1")
    places = np.minimum(np.searchsorted(ends, rng.random(n), side="right"), len(names) - 1)
    return {name: int((places == i).sum()) for i, name in enumerate(names)}
```

| File | What is in it |
| --- | --- |
| [waiting.py](waiting.py) | How long will the bus take? Many trips, their shape, and what a small sample can tell. |
| [demo.py](demo.py) | Follows a passenger who wants to know when to leave the house. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_waiting.py](test_waiting.py) | Tests of the shape, the two numbers that describe it, and the draws. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Planning with the mean alone | Half of the time it takes longer. Add something for the spread. |
| Asking ten friends and speaking about the whole country | Ask enough people, and people who differ |
| Believing that everything is a bell | Incomes, fires and views of videos are not: a few huge values decide there |
| Forgetting the seed | Without it, nobody can repeat your result |

## When to use it, and when not

- **Yes:** Planning with uncertain times or amounts
- **Yes:** Knowing how much a number from a small group can be trusted
- **Yes:** Starting values and noise in neural networks
- **No:** A handful of values: show them all

## Try it yourself

1. How many answers are needed to be off by only 0.09 minutes?

   <details><summary>Answer</summary>

   Half of 0.18, so four times as many as 100: 400.

   </details>

2. There are 20 traffic lights in place of 10. How much larger is the deviation?

   <details><summary>Answer</summary>

   The root of 2 times as large, about 1.4 times: ups and downs partly cancel out.

   </details>

3. How do you draw rain with a chance of 10% using a ruler from 0 to 1?

   <details><summary>Answer</summary>

   Mark the last tenth of the ruler as rain, and draw a random number between 0 and 1.

   </details>

## Sources

- The bus line is made up.

---

The mathematics. [All projects](../../index.md)
