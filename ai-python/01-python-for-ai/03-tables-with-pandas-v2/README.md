# Tables with pandas

**A whole year of weather records: looked at, cleaned in three sentences, and answered month by month.**

![the average of each month in degrees](docs/images/one-answer-for-each-month.svg)

pandas is the library that Python uses for tables. You say what you want for a whole column, and pandas does it for every row. This project takes a year of weather records, with the usual troubles in them, and ends with one small table: an answer for each month.

The decisions are the same as in the form written by hand. pandas saves the typing, not the thinking.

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
| **DataFrame** | a table in pandas: columns with names, and rows |
| **Series** | one column of it |
| **NaN** | how pandas writes a gap: not a number |
| **mask** | a column of yes and no, used to choose rows |
| **groupby** | split the rows into groups, calculate for each, put together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n rows | O(n) | O(n) to group with few groups | O(n log n) where rows have to be sorted |
| Space | O(n) | O(n) | often two or three times the file, because steps make copies |
| Quality | all days there | 15 gaps of 365 days: the averages hardly move | a month with one single value: its average says little, so always show the count |

## The code

From [weather.py](weather.py):

```python
def troubles(table: pd.DataFrame) -> dict[str, int]:
    """What to look at before anything else."""
    return {"rows": len(table), "double rows": int(table.duplicated().sum()), "gaps": int(table["degrees"].isna().sum()),
            "impossible": int((table["degrees"].abs() > 60).sum())}
```

```python
def clean(table: pd.DataFrame) -> pd.DataFrame:
    """Drops double rows, turns impossible values into gaps, and adds the name of the month."""
    table = table.drop_duplicates().reset_index(drop=True)
    table["degrees"] = table["degrees"].where(table["degrees"].abs() <= 60)
    table["month"] = pd.Categorical(table["date"].dt.month_name().str[:3], categories=MONTHS, ordered=True)
    return table
```

```python
def by_month(table: pd.DataFrame) -> pd.DataFrame:
    """Split by month, calculate four things, put them together. Gaps are left out by pandas itself."""
    return table.groupby("month", observed=True)["degrees"].agg(["count", "mean", "min", "max"])
```

| File | What is in it |
| --- | --- |
| [weather.py](weather.py) | A year of weather records with pandas: made, cleaned, and grouped by month. |
| [demo.py](demo.py) | Follows a whole year of weather records from a file to one small table with an answer for each month. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_weather.py](test_weather.py) | Tests of the year of weather, also against the same sums done by hand. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Showing only the average | Show the number of values too: an average of one day is no average |
| Filling gaps with `fillna(0)` out of habit | Leave them: pandas leaves gaps out of sums and averages by itself |
| Months in the order of the alphabet, beginning with April | Give the column an order, as `pd.Categorical` does |
| Going through the rows with a loop | Say it for the whole column |

## When to use it, and when not

- **Yes:** Tables that fit into the memory, up to some millions of rows
- **Yes:** Dates, names, gaps, files of other programs
- **No:** Pure number work: NumPy is simpler and faster
- **No:** Data much larger than the memory: use a database, or read it in pieces

## Try it yourself

1. How many days were warmer than 20 degrees?

   <details><summary>Answer</summary>

   `(table["degrees"] > 20).sum()`

   </details>

2. Which month had the greatest difference between its warmest and coldest day?

   <details><summary>Answer</summary>

   `(answer["max"] - answer["min"]).idxmax()`

   </details>

3. How would you fill each gap with the average of its month?

   <details><summary>Answer</summary>

   `table["degrees"].fillna(table.groupby("month", observed=True)["degrees"].transform("mean"))`

   </details>

## Sources

- McKinney, *Data Structures for Statistical Computing in Python*, 2010.
- The records are made up for this project.

## The same, written in another way

- [03-tables-with-pandas-v1](../03-tables-with-pandas-v1): by hand

---

Python for AI. [All projects](../../index.md)
