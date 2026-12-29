# Arrays with NumPy

**A photo is a grid of numbers. Change them all at once, cut a piece out, ask every dot a question.**

![40 is dark, 200 is bright](docs/images/what-does-a-computer-see.svg)

For a computer a photo is a grid of numbers: one for each dot, from 0 for black to 255 for white. NumPy is the library that Python uses for such grids. It calls them arrays, and it calculates with all their numbers at once.

This matters far beyond photos. Texts, sounds, tables and whole neural networks are grids of numbers too, and everything in the later chapters is built from the five moves of this project: change all, cut out, ask each one, sum up along rows or columns, and compare shapes.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 50 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **array** | a grid of numbers of the same kind |
| **shape** | how many rows and columns an array has: `(4, 6)` |
| **axis** | the direction in which numbers are summed up: 0 goes down the rows, 1 goes along the columns |
| **slice** | a piece of an array: `photo[1:3, 2:5]`. The end is not part of it. |
| **view** | a piece that shares its numbers with the whole |
| **broadcasting** | one number, or one row, is used for the whole grid, as if it were repeated |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to change n dots | O(n) | O(n) | O(n), but far slower with a loop |
| Time to cut out a piece | O(1), a view | O(1) | O(k) if its k dots are copied |
| Space | O(1) for a view | O(n) for a new photo | 8 bytes for each number instead of 1 |

Both ways are O(n). The loop is slower because Python has to look at each number again; NumPy does the same work in fast, compiled code.

## The code

From [photo.py](photo.py):

```python
def small_photo() -> Photo:
    """A photo of 4 by 6 dots: a dark sky, and a bright window in the middle."""
    photo = np.full((4, 6), 40)
    photo[1:3, 2:5] = 200
    return photo
```

```python
def brighter_with_loops(photo: Photo, more: int) -> Photo:
    """Adds the same amount to every dot, one dot after another."""
    out = photo.copy()
    for row in range(photo.shape[0]):
        for column in range(photo.shape[1]):
            out[row, column] = min(max(int(photo[row, column]) + more, 0), 255)
    return out
```

```python
def brighter(photo: Photo, more: int) -> Photo:
    """The same in one go: the sum is made for all dots, and kept between black and white."""
    return np.clip(photo.astype(int) + more, 0, 255)
```

```python
def crop(photo: Photo, top: int, bottom: int, left: int, right: int) -> Photo:
    """The rows from top up to, but without, bottom, and the same for the columns. It is a view: no dot is copied."""
    return photo[top:bottom, left:right]
```

```python
def even_out(photo: Photo) -> np.ndarray:
    """Stretches each row so that its darkest dot becomes 0 and its brightest 1. A row of one shade becomes 0."""
    low = photo.min(axis=1, keepdims=True)
    spread = photo.max(axis=1, keepdims=True) - low
    return (photo - low) / np.where(spread == 0, 1, spread)
```

| File | What is in it |
| --- | --- |
| [photo.py](photo.py) | A black and white photo as a grid of numbers, and what can be done to it without a loop. |
| [demo.py](demo.py) | Follows one tiny photo: read as numbers, made brighter, cropped, and asked questions. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_photo.py](test_photo.py) | Tests of the photo as a grid of numbers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Adding to small whole numbers, where 250 plus 20 runs over and becomes 14 | Change to larger numbers first, then limit the result |
| Changing a piece, and wondering why the whole photo changed | A slice is a view. Use `.copy()` for a piece of its own |
| Thinking that `photo[1:3]` has three rows | The end is left out: it has rows 1 and 2 |
| Mixing up the axes | `axis=1` gives one answer for each row, `axis=0` one for each column |

## When to use it, and when not

- **Yes:** Any calculation with many numbers of one kind
- **Yes:** Pictures, sounds, measurements, weights of a network
- **No:** Tables with names, dates and gaps: pandas is made for them
- **No:** A handful of numbers: a plain list is simpler and quick enough

## Try it yourself

1. How do you turn the photo upside down?

   <details><summary>Answer</summary>

   `photo[::-1]`: all rows, from the last to the first.

   </details>

2. How do you make a negative, where dark becomes bright?

   <details><summary>Answer</summary>

   `255 - photo`. The one number 255 is used for every dot.

   </details>

3. A colour photo has three numbers for each dot. What is its shape if it is 600 high and 800 wide?

   <details><summary>Answer</summary>

   `(600, 800, 3)`, so 1,440,000 numbers.

   </details>

## Sources

- Harris and others, *Array programming with NumPy*, Nature, 2020.
- The photo is made up for this project.

---

Python for AI. [All projects](../../index.md)
