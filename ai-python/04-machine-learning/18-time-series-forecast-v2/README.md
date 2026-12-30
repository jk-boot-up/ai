# Time Series Forecast with pandas and scikit-learn

**Turn the past into columns, and any model can forecast. But never let it peek into the future.**

![whoever shuffles the days peeks into the future](docs/images/too-good-to-be-true.svg)

Models for tables know nothing about time. But if you give each day a few columns that describe its past, they can forecast as well.

That is powerful, and dangerous. There are two ways to cheat without noticing: shuffling the days before the exam, and using a column that nobody could know in time. Both give wonderful marks, and a bad surprise later.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 170 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **lag** | a value from a fixed number of days before |
| **rolling average** | the average of the last days, moving along |
| **leakage** | the model knows something that it could not know in real life |
| **time series split** | each exam lies later than everything that was learned |
| **horizon** | how far ahead you forecast |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to make the columns, n days | O(n) | O(n) for each column | O(n) for each column |
| Time to learn | line: O(n · k²) | trees: O(n · k) for each tree | the same, once for each exam |
| Space | O(n · k) | O(n · k) | O(n · k) |

## The code

From [sales.py](sales.py):

```python
def columns(data: pd.DataFrame, ahead: int = 7) -> pd.DataFrame:
    """Only what is known `ahead` days before: sales of the past, the weekday, and the place in the year."""
    s, year = data["sold"], 2 * np.pi * data.index.day_of_year.to_numpy() / 365.25
    known = s.shift(ahead)
    table = pd.DataFrame({
        "last_known": known, "week_before": s.shift(max(7, ahead)), "average_week": known.rolling(7).mean(), "average_month": known.rolling(28).mean(),
        "weekday": data.index.day_of_week, "year_sin": np.sin(year), "year_cos": np.cos(year), "sold": s,
    }, index=data.index)
    return table.dropna()
```

```python
def exam(model, table: pd.DataFrame, honest: bool = True) -> float:
    """How many ice creams it is wrong by. The honest exam always tests later days than it learned from, with a week in between."""
    X, y = table.drop(columns="sold"), table["sold"]
    split = TimeSeriesSplit(5, test_size=120, gap=7) if honest else KFold(5, shuffle=True, random_state=0)
    return float(-cross_val_score(model, X, y, cv=split, scoring="neg_mean_absolute_error").mean())
```

```python
def last_week(table: pd.DataFrame) -> float:
    """The simple rival, on the same days as the honest exam."""
    days = np.concatenate([test for _, test in TimeSeriesSplit(5, test_size=120, gap=7).split(table)])
    part = table.iloc[days]
    return float((part["sold"] - part["week_before"]).abs().mean())
```

```python
def line() -> object:
    prepare = make_column_transformer((OneHotEncoder(), ["weekday"]), remainder=StandardScaler())
    return make_pipeline(prepare, Ridge(1.0))
```

```python
def trees() -> object:
    return HistGradientBoostingRegressor(max_iter=150, learning_rate=0.06, max_leaf_nodes=12, random_state=0)
```

| File | What is in it |
| --- | --- |
| [sales.py](sales.py) | Forecasting with pandas and scikit-learn: the past becomes columns, and the exam always lies in the future. |
| [demo.py](demo.py) | Follows the ice cream seller for three years, and catches a forecast that looks into the future. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_sales.py](test_sales.py) | Tests that nothing comes from the future. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Shuffling the days | Use `TimeSeriesSplit` |
| Columns that are not known yet | Ask for each one: do I have this number on the day when I must decide? |
| Trees and growing sales | A tree cannot say more than it has ever seen. A line can. |

## When to use it, and when not

- **Yes:** When other things matter as well, such as holidays, prices or a weather forecast
- **No:** Very short histories: the simple forecaster with a level and a trend is better there

## Try it yourself

1. You must order seven days ahead. May you use the sales of yesterday, counted from the day you forecast?

   <details><summary>Answer</summary>

   No. On the day of the order, that yesterday still lies in the future.

   </details>

2. Why is there a gap of a week between learning and exam?

   <details><summary>Answer</summary>

   Otherwise the last known days would lie closer to the exam than they ever do in real life.

   </details>

3. How could you use the heat after all?

   <details><summary>Answer</summary>

   Use the weather forecast from seven days before, with its mistakes.

   </details>

## Sources

- Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*.
- The sales are made up.

## The same, written in another way

- [18-time-series-forecast-v1](../18-time-series-forecast-v1): by hand

---

Machine learning. [All projects](../../index.md)
