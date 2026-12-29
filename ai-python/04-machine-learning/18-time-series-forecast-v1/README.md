# Time Series Forecast

**How many ice creams next week? Remember a level, a trend, and what each day of the week is like.**

![forecast and truth](docs/images/the-next-week.svg)

Some data have an order: yesterday comes before today. You may not shuffle them, and in the exam you may not look into the future.

This project builds a famous forecaster by hand. It remembers only nine numbers: the level, the trend, and one addition for each day of the week. After each day, it corrects them a little. That is enough to beat many complicated models.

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
| **time series** | values with an order in time |
| **level** | how much is sold at the moment, without the whims of the days |
| **trend** | how the level changes from day to day |
| **seasonality** | a pattern that repeats, here every week |
| **exponential smoothing** | new = old + a part of the mistake |
| **rolling exam** | standing at many days in the past, and forecasting from each of them |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, n days | O(n) | O(n) | O(n) |
| Time for one new day | O(1) | O(1) | O(1) |
| Space | O(week) | O(week): nine numbers | O(week) |
| Quality | a steady pattern | a pattern that changes slowly | a sudden break, such as a new competitor next door |

## The code

From [sales.py](sales.py):

```python
def smooth(sales: np.ndarray, trust: float) -> np.ndarray:
    """After each day, the level moves a part of the way towards what really happened."""
    level = [float(sales[0])]
    for value in sales[1:]:
        level.append(level[-1] + trust * (value - level[-1]))
    return np.array(level)
```

```python
@dataclass
class Forecaster:
    """Remembers a level, a trend for each day, and seven additions for the days of the week. All three are smoothed. O(1) work for each new day."""

    level_trust: float = 0.2
    trend_trust: float = 0.05
    week_trust: float = 0.2

    def fit(self, sales: np.ndarray) -> Forecaster:
        first, second = sales[:WEEK], sales[WEEK : 2 * WEEK]
        self.level = float(first.mean())
        self.trend = float((second.mean() - first.mean()) / WEEK)
        self.week = [float(v - self.level) for v in first]
        self.day = 0
        self.said = []
        for value in sales:
            self.said.append(self.ahead(1))
            self.learn(float(value))
        return self

    def learn(self, value: float) -> None:
        """One new day: correct the level, the trend, and this day of the week."""
        d = self.day % WEEK
        before = self.level
        self.level = self.level_trust * (value - self.week[d]) + (1 - self.level_trust) * (self.level + self.trend)
        self.trend = self.trend_trust * (self.level - before) + (1 - self.trend_trust) * self.trend
        self.week[d] = self.week_trust * (value - self.level) + (1 - self.week_trust) * self.week[d]
        self.day += 1

    def ahead(self, days: int) -> float:
        """The forecast for this many days ahead."""
        return self.level + days * self.trend + self.week[(self.day + days - 1) % WEEK]
```

```python
def rolling_exam(sales: np.ndarray, forecast, start: int, days: int = WEEK) -> float:
    """Stands at many days in the past, only knows what came before, and forecasts the next days each time."""
    marks = [wrong_by(forecast(sales[:t], days), sales[t : t + days]) for t in range(start, len(sales) - days + 1, days)]
    return float(np.mean(marks))
```

```python
def same_as_last_week(sales: np.ndarray, days: int) -> np.ndarray:
    """The simplest good forecast: each day is like the same day a week ago."""
    return np.array([sales[len(sales) - WEEK + d % WEEK] for d in range(days)], dtype=float)
```

| File | What is in it |
| --- | --- |
| [sales.py](sales.py) | Forecasting by hand: yesterday, the same day last week, and a smoothed level, trend and week (Holt-Winters). |
| [demo.py](demo.py) | Follows an ice cream seller who has to order milk on Sunday for the whole next week. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_sales.py](test_sales.py) | Tests of the forecasts. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Shuffling the days before the exam | Then the model knows tomorrow. Always test on later days. |
| No simple rival | "Like last week" is hard to beat. Always compare with it. |
| Continuing the trend for ever | In half a year it is autumn |

## When to use it, and when not

- **Yes:** Stable patterns with a level, a trend and a season
- **Yes:** Thousands of products at once, because it is so cheap
- **No:** When something from outside decides, such as the weather or a sale

## Try it yourself

1. The level is 100, today 120 were sold, and the trust is 0.2. What is the new level?

   <details><summary>Answer</summary>

   100 + 0.2 · 20 = 104.

   </details>

2. What does a trust of 1 mean?

   <details><summary>Answer</summary>

   The level is always the last value. Nothing is smoothed.

   </details>

3. Why is the average of all days so bad here?

   <details><summary>Answer</summary>

   The sales grow. The average is always far behind.

   </details>

## Sources

- Holt, 1957; Winters, *Forecasting Sales by Exponentially Weighted Moving Averages*, 1960.
- The sales are made up.

## The same, written in another way

- [18-time-series-forecast-v2](../18-time-series-forecast-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
