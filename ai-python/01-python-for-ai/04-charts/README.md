# Charts

**The same numbers as a line, as bars and as a histogram, and how a picture can mislead without one wrong number.**

![twelve numbers, and their message is hidden](docs/images/numbers-hide-their-message.svg)

People do not read tables; they look at pictures. A good chart answers a question in a second. A bad one answers it wrongly, even when every number in it is right. This project chooses the right chart for three questions about the weather, and then shows the most common trick: cutting off the axis.

The charts are drawn with Matplotlib. In all later chapters, a chart is the first way to see whether a model is learning.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 80 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **axis** | the ruler beside a chart, with its numbers and its unit |
| **line chart** | for something that changes over time |
| **bar chart** | to compare a few things |
| **histogram** | how often values fall into each of several boxes |
| **scatter plot** | one dot for each pair of values, to see whether they belong together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| What the reader sees | axis from zero, clear title: the truth in a second | right numbers, no unit: the reader has to guess | axis cut off: a small difference looks huge |
| Time to draw n points | O(n) | O(n) | O(n), and with millions of points nothing can be seen any more: count them in boxes first |
| Space | O(number of boxes) | O(n) | O(n) |

## The code

From [charts.py](charts.py):

```python
def exaggeration(small: float, large: float, axis_start: float) -> float:
    """How many times larger the difference looks than it is. 1 is honest: that is the case for an axis from zero."""
    low, high = bar_heights([small, large], axis_start)
    if low <= 0:
        return float("inf")
    return (high / low) / (large / small)
```

```python
def histogram(values: list[float], start: float, width: float, count: int) -> list[int]:
    """How many values fall into each box. A value on a border belongs to the box above it; others outside are not counted."""
    boxes = [0] * count
    for value in values:
        box = int((value - start) // width)
        if 0 <= box < count:
            boxes[box] += 1
    return boxes
```

```python
def save_line(months: list[str], degrees: list[float], path: Path) -> None:
    """A line for something that changes over time, with a title, names for both axes and the unit."""
    figure, axes = plt.subplots(figsize=(7, 4))
    axes.plot(months, degrees, marker="o")
    axes.set(title="Warm summers, cold winters", xlabel="month", ylabel="average temperature in degrees Celsius")
    axes.axhline(0, linewidth=0.8, color="grey")
    figure.tight_layout()
    figure.savefig(path)
    plt.close(figure)
```

| File | What is in it |
| --- | --- |
| [charts.py](charts.py) | Draws charts of the weather, and works out how honest a bar chart is. |
| [demo.py](demo.py) | Follows one year of weather through the charts that explain it, and through one that misleads. |
| [test_charts.py](test_charts.py) | Tests of the honesty of bars, of the boxes of a histogram, and of the files. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A bar chart whose axis does not begin at zero | Bars are read by their length, so always begin at zero. A line may begin elsewhere, if the axis says so clearly. |
| No unit on the axis | Write what is measured, and in what |
| Showing only an average | Look at the histogram first |
| Ten colours and a shadow | One message, one colour that stands out |

## When to use it, and when not

- **Yes:** Before every analysis, to see what the data looks like
- **Yes:** After every training, to see how it went
- **No:** One or two numbers: a sentence is better

## Try it yourself

1. Which chart would you choose for the size and the price of a hundred flats?

   <details><summary>Answer</summary>

   A scatter plot: one dot for each flat. The next chapters begin with exactly this picture.

   </details>

2. The axis begins at 149. How large does the difference between 150 and 156 look?

   <details><summary>Answer</summary>

   The bars are 1 and 7 long, so one looks seven times as long as the other.

   </details>

3. What happens to the histogram with very narrow boxes?

   <details><summary>Answer</summary>

   Almost every box has one value or none, and the shape disappears. With very wide boxes it disappears too.

   </details>

## Sources

- Huff, *How to Lie with Statistics*, 1954.
- The numbers are made up for this project.

---

Python for AI. [All projects](../../index.md)
