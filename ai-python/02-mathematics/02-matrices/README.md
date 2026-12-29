# Matrices

**A recipe book is a grid of numbers. Orders go in, and the shopping list comes out.**

![two rows, two columns](docs/images/a-recipe-book-as-a-grid.svg)

A matrix is a grid of numbers, but the best way to think of it is a machine: a list of numbers goes in, and another list comes out. A recipe book is such a machine. Orders go in, and the shopping list comes out.

Every layer of a neural network is a matrix. The recipes are not written by a person there; they are learned. But the calculation is the one of this bakery.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **matrix** | a grid of numbers with rows and columns |
| **matrix product** | each row of the left one meets each column of the right one: multiply place by place, add up |
| **shape** | rows by columns; for a product, the inner two numbers have to be the same |
| **transpose** | the grid turned, so that rows become columns |
| **identity** | the matrix that changes nothing |
| **inverse** | the matrix that undoes another one |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for two n by n matrices | O(n²) if one has mostly zeros | O(n³) | O(n³) |
| Space | O(n²) | O(n²) | O(n²) |
| The way back | columns that say different things: exact | columns that are nearly the same: small errors grow large | the same columns: there is no way back |

There are cleverer ways than O(n³) in theory. In practice the speed comes from doing many multiplications at the same moment, which is what graphics chips are good at.

## The code

From [kitchen.py](kitchen.py):

```python
def times_vector(matrix: Matrix, vector: list[float]) -> list[float]:
    """Each row is multiplied place by place with the vector, and added up. O(rows * columns)."""
    if any(len(row) != len(vector) for row in matrix):
        raise ValueError(f"each row needs {len(vector)} numbers")
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in matrix]
```

```python
def times(a: Matrix, b: Matrix) -> Matrix:
    """The product of two matrices: a's rows meet b's columns. O(rows * middle * columns)."""
    if any(len(row) != len(b) for row in a):
        raise ValueError(f"the left one has {len(a[0])} columns, the right one {len(b)} rows")
    return [[sum(row[k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for row in a]
```

```python
def undo_two_by_two(m: Matrix) -> Matrix:
    """The inverse of a matrix with two rows and two columns. There is none if both columns say the same."""
    (a, b), (c, d) = m
    size = a * d - b * c
    if size == 0:
        raise ValueError("cannot be undone: both columns say the same")
    return [[d / size, -b / size], [-c / size, a / size]]
```

| File | What is in it |
| --- | --- |
| [kitchen.py](kitchen.py) | A matrix as a recipe book: rows of ingredients, columns of cakes, and orders that go in. |
| [demo.py](demo.py) | Follows a small bakery: from the orders of the guests to the shopping list, and back again. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_kitchen.py](test_kitchen.py) | Tests of the products, the turned matrix and the way back. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Multiplying in the wrong order | A times B is not B times A. Say aloud what goes in and what comes out. |
| Using `*` in NumPy for a matrix product | `*` goes place by place; the product is `@` |
| Guessing when shapes do not fit | Write down both shapes. The inner numbers have to be the same. |

## When to use it, and when not

- **Yes:** Many sums of the same kind at once
- **Yes:** Turning, stretching and mixing data
- **Yes:** Every layer of a neural network
- **No:** Grids that are almost all zeros: store only what is there

## Try it yourself

1. How much flour and how many eggs for 3 breads and 2 cakes?

   <details><summary>Answer</summary>

   200 · 3 + 100 · 2 = 800 grams, and 3 · 3 + 5 · 2 = 19 eggs.

   </details>

2. A matrix with 3 rows and 4 columns is multiplied by one with 4 rows and 2 columns. Which shape comes out?

   <details><summary>Answer</summary>

   3 by 2. The 4 in the middle disappears.

   </details>

3. A pie needs 150 grams of flour and 2 eggs. What changes in the recipe book?

   <details><summary>Answer</summary>

   It gets one more column, and every order gets one more number.

   </details>

## Sources

- The recipes are made up. Do not bake them.

---

The mathematics. [All projects](../../index.md)
