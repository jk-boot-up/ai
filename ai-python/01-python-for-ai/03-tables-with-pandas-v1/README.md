# Tables, by Hand

**Weather records with a gap, a double row and a broken thermometer: cleaned, and then grouped by month.**

![one pile of cards for each month](docs/images/split-calculate-put-together.svg)

Most data in the world comes as a table: rows and columns. And most tables have mistakes in them. This project cleans a small table of temperatures, and answers one question with it: how warm is each month on average?

Everything is written out without a library, so that each decision can be seen. The second form of this project does the same with pandas, the library that everybody uses for tables.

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
| **row, column** | a row is one record, here one day; a column is one kind of value, here the temperature |
| **missing value** | a place in the table where nothing is known. It is not the same as zero. |
| **outlier** | a value far away from all others. It may be a mistake, or the most interesting value of all. |
| **group by** | split the rows into groups, calculate something for each group, and put the answers together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n rows | O(n) | O(n) | O(n) |
| Space | O(n) | O(n) | O(n): a set of all rows to find doubles |
| Quality | clean data: the answer is right | a few gaps: slightly off | one wild value: July becomes 221 degrees |

## The code

From [weather.py](weather.py):

```python
def read_table(text: str) -> list[Day]:
    """Reads lines such as "Jan,3,-2.5". An empty last field is a gap in the data."""
    rows = []
    for line in text.strip().split("\n")[1:]:
        month, day, degrees = line.split(",")
        rows.append(Day(month, int(day), float(degrees) if degrees else GAP))
    return rows
```

```python
def drop_doubles(rows: list[Day]) -> list[Day]:
    """Keeps the first of all rows that are exactly the same. O(n) time, with a set of the rows already seen."""
    seen: set[Day] = set()
    return [row for row in rows if not (row in seen or seen.add(row))]
```

```python
def drop_impossible(rows: list[Day], low: float = -60, high: float = 60) -> list[Day]:
    """Turns temperatures that cannot be true into gaps. The day itself stays in the table."""
    return [row if row.degrees is None or low <= row.degrees <= high else Day(row.month, row.day, GAP) for row in rows]
```

```python
def group_by_month(rows: list[Day]) -> dict[str, list[float]]:
    """Split: one list of temperatures for each month. Gaps are left out."""
    groups: dict[str, list[float]] = {}
    for row in rows:
        values = groups.setdefault(row.month, [])
        if row.degrees is not None:
            values.append(row.degrees)
    return groups
```

```python
def averages(groups: dict[str, list[float]]) -> dict[str, float | None]:
    """Apply and combine: one number for each month, or None for a month without any temperature."""
    return {month: sum(values) / len(values) if values else None for month, values in groups.items()}
```

| File | What is in it |
| --- | --- |
| [weather.py](weather.py) | A table of weather records without any library: read it, clean it, group it by month. |
| [demo.py](demo.py) | Follows a small table of weather records with the usual troubles: a gap, a double row and a broken thermometer. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_weather.py](test_weather.py) | Tests of reading, cleaning and grouping the table. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Filling gaps with zero | Leave them out, or fill them with something sensible, such as the average, and say so |
| Deleting every value that looks odd | Only what cannot be true. A very hot day may be real. |
| Cleaning in the original file | Keep the original, and clean with a program that can run again |

## When to use it, and when not

- **Yes:** Learning what a library does for you
- **Yes:** Small tables where every rule matters
- **No:** Real work with large tables: use pandas, as in the second form

## Try it yourself

1. What is the warmest day of each month?

   <details><summary>Answer</summary>

   Use `max(values)` in place of the average: 5 in January and 28 in July.

   </details>

2. The gap on January 2 could be filled with the average of the two days beside it. What would it be?

   <details><summary>Answer</summary>

   (2 + -4) / 2 = -1 degree.

   </details>

3. How do you notice a 999 without knowing that it is there?

   <details><summary>Answer</summary>

   Always look at the smallest and the largest value of each column first.

   </details>

## Sources

- The records are made up for this project.

## The same, written in another way

- [03-tables-with-pandas-v2](../03-tables-with-pandas-v2): with the usual library

---

Python for AI. [All projects](../../index.md)
