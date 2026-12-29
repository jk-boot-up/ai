# Python Basics

**A small shop's sales: lines of text become data, and data becomes an answer.**

![each amount goes into the box with its name](docs/images/one-box-for-each-item.svg)

Every AI program begins in the same way: something arrives as text, it is turned into data, wrong lines are put aside, and the rest is added up. This project does exactly that with one morning in a small shop, and shows the parts of Python that all later projects use: functions, a class for data, lists, dictionaries and errors.

If you know another language, you will recognise everything here. Python only writes it with fewer signs: blocks are made by moving the text to the right, and a type is a hint for the reader and for tools.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **list** | values in a row, in order: `[3, 8, 5]` |
| **dictionary** | boxes with names: `{"apple": 250}`. Python goes straight to the right box, without searching. |
| **dataclass** | a class that only holds data; Python writes the usual parts of it |
| **exception** | how a function says that it cannot go on; the caller may catch it |
| **type hint** | `count: int` says what is expected. Python itself does not check it. |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, with a dictionary | O(n) | O(n) | O(n) in practice |
| Time, searching a list of names | O(n), always the same item | O(n · k), k different items | O(n²), all items different |
| Space | O(1), one item | O(k) | O(n), all items different |
| Quality of the data | all lines can be read | a few are put aside and shown | most are wrong: then the answer means little |

`n` is the number of sales. The demo counts it: for 10,000 sales, searching a list takes about ten thousand comparisons at best and about fifty million at worst. In theory a dictionary can also have a very bad day, when all names fall into the same place, but Python makes that very unlikely.

## The code

From [sales.py](sales.py):

```python
@dataclass(frozen=True)
class Sale:
    """One line of the till: what was sold, how many, and the price of one in cents."""

    item: str
    count: int
    cents: int

    @property
    def total(self) -> int:
        return self.count * self.cents
```

```python
def read_sale(line: str) -> Sale:
    """Turns a line such as "apple, 3, 0.50" into a Sale. Raises ValueError for a line that makes no sense."""
    parts = [part.strip() for part in line.split(",")]
    if len(parts) != 3:
        raise ValueError(f"needs three parts, has {len(parts)}: {line!r}")
    item, count, price = parts
    sale = Sale(item.lower(), int(count), round(float(price) * 100))
    if not item or sale.count <= 0 or sale.cents < 0:
        raise ValueError(f"makes no sense: {line!r}")
    return sale
```

```python
def read_all(lines: list[str]) -> tuple[list[Sale], list[str]]:
    """The good sales, and the lines that could not be read. One bad line does not stop the others."""
    sales, bad = [], []
    for line in lines:
        try:
            sales.append(read_sale(line))
        except ValueError:
            bad.append(line)
    return sales, bad
```

```python
def income_by_item(sales: list[Sale]) -> dict[str, int]:
    """Adds up the cents of each item. One walk through the list: O(n) time, one entry for each item."""
    income: dict[str, int] = defaultdict(int)
    for sale in sales:
        income[sale.item] += sale.total
    return dict(income)
```

| File | What is in it |
| --- | --- |
| [sales.py](sales.py) | Reads a small shop's sales from text, adds them up, and says what sold best. |
| [demo.py](demo.py) | Follows one morning in a small shop, from lines of text to the answer: what brings in the most money? |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_sales.py](test_sales.py) | Tests of reading, adding up and sorting sales. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Counting money with decimal numbers, so that three times 0.10 is not exactly 0.30 | Count whole cents |
| Stopping the whole program at the first bad line | Put the line aside, go on, and say at the end how many there were |
| Throwing bad lines away without a word | Always show them: if half of them are gone, the answer is wrong |
| Writing `except:` for every error | Catch only the error that you expect, here `ValueError` |

## When to use it, and when not

- **Yes:** Small amounts of data, up to about a million lines
- **Yes:** When you want to see and understand every step
- **No:** Big tables with many columns: the pandas project does that with less code
- **No:** Long calculations with numbers: NumPy is much faster

## Try it yourself

1. Which item was sold the most often, whatever its price?

   <details><summary>Answer</summary>

   Add up `sale.count` in place of `sale.total`. For this morning it is the apple, with 5.

   </details>

2. The line `milk, two, 1.20` is lost. How could it be saved?

   <details><summary>Answer</summary>

   A small dictionary `{"one": 1, "two": 2}` can be asked first. But decide carefully: guessing what somebody meant can also put wrong data into the answer.

   </details>

3. How many comparisons does the list need for 20,000 items that are all different?

   <details><summary>Answer</summary>

   About four times as many as for 10,000, almost 200 million: twice the data, four times the work.

   </details>

## Sources

- The sales are made up for this project.

---

Python for AI. [All projects](../../index.md)
