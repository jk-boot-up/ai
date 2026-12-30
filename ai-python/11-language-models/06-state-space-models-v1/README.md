# State-Space Models

**One reader leafs back for every word. Another has only a small note in their hand. Who is quicker?**

![first roughly, then finer and finer](docs/images/the-whole-past-in-a-few-numbers.svg)

A transformer looks back at the whole text for every new word. The longer the text, the slower it gets.

There is another way. You carry one small note with you, and change it a little with every word. Its size never changes. But what do you have to write down, so that a few numbers hold the whole past?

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
| **state** | the note: all that is remembered |
| **state-space model** | a reader that only has a note and changes it with each word |
| **decay** | fading: how fast the old disappears |
| **convolution** | all echoes of all words, added up |
| **HiPPO** | a table with which the note describes the past as well as possible |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the next word, note of s numbers | O(s) | O(s²) | O(s²) |
| Time for n words at once | O(n · log n) | O(n · log n) | O(n · log n) |
| Space | O(s), however long the text is | O(s) | O(s) |

## The code

From [notes.py](notes.py):

```python
def fading(x: np.ndarray, keep: float) -> np.ndarray:
    """The simplest note: one number. With every word, the old fades a little, and the new comes in."""
    h, out = 0.0, np.empty(len(x))
    for t, v in enumerate(x):
        h = keep * h + (1 - keep) * v
        out[t] = h
    return out
```

```python
def all_at_once(x: np.ndarray, keep: float) -> np.ndarray:
    """The same, but for all words at the same time: every word leaves an echo that gets weaker, and all are added up (with the fast Fourier transform)."""
    n = len(x)
    echo = (1 - keep) * keep ** np.arange(n)
    return np.fft.irfft(np.fft.rfft(x, 2 * n) * np.fft.rfft(echo, 2 * n), 2 * n)[:n]
```

```python
def clever_table(size: int) -> tuple[np.ndarray, np.ndarray]:
    """The table of the HiPPO method. With it, the note always describes the whole past as well as `size` numbers can: as a sum of ever finer waves."""
    n = np.arange(size)
    A = -np.where(n[:, None] > n, np.sqrt((2 * n[:, None] + 1) * (2 * n + 1)), 0.0) - np.diag(n + 1.0)
    return A, np.sqrt(2 * n + 1.0)
```

```python
def take_notes(x: np.ndarray, size: int) -> np.ndarray:
    """Reads the words one after the other. The note always has the same size, however long the text is. O(size²) for each word."""
    A, b = clever_table(size)
    h, one = np.zeros(size), np.eye(size)
    for t, v in enumerate(x, start=1):
        h = np.linalg.solve(one - A / (2 * t), (one + A / (2 * t)) @ h + b * v / t)
    return h
```

```python
def read_back(h: np.ndarray, places: np.ndarray) -> np.ndarray:
    """Turns the note back into the past: what was at these places (0 is the beginning, 1 is now)?"""
    z = 2 * places - 1
    waves = np.polynomial.legendre.legvander(z, len(h) - 1) * np.sqrt(2 * np.arange(len(h)) + 1)
    return waves @ h
```

```python
def melody(n: int) -> np.ndarray:
    """A smooth curve that goes up and down."""
    t = np.linspace(0, 1, n)
    return np.sin(5 * t * np.pi) + 0.6 * np.sin(11 * t * np.pi + 1) + 0.5 * t
```

```python
def work(n: int, d: int, note: int) -> tuple[int, int]:
    """The number of multiplications for the next word: looking back at n words, or only updating the note."""
    return n * d, note * note
```

| File | What is in it |
| --- | --- |
| [notes.py](notes.py) | A reader that needs no looking back, by hand: it keeps only a small note, and changes it with every word. |
| [demo.py](demo.py) | Follows a reader who carries only a small note, and never leafs back. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_notes.py](test_notes.py) | Tests of the notes. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Expecting a note to hold everything | If there is no order in the text, a few numbers cannot replace it |
| Letting everything fade equally fast | Take several speeds: some for just now, and some for long ago |
| Working through it word by word in the training | It can be calculated for all words at the same time |

## When to use it, and when not

- **Yes:** Very long rows: sound, sensors, genes, long texts
- **No:** If exact words from far back are needed: looking back is better at that

## Try it yourself

1. A note keeps 50% each time. How much is left of an event after 3 words?

   <details><summary>Answer</summary>

   One eighth, so 12.5%.

   </details>

2. The note has 16 numbers. How many multiplications does the next word cost after a million words?

   <details><summary>Answer</summary>

   16 · 16 = 256, always the same.

   </details>

3. Why can a note not hold 1,000 random numbers?

   <details><summary>Answer</summary>

   There is no pattern that could be described more briefly.

   </details>

## Sources

- Gu and others, *HiPPO: Recurrent Memory with Optimal Polynomial Projections*, 2020; Gu, Goel and Ré, *Efficiently Modeling Long Sequences with Structured State Spaces*, 2022.

## The same, written in another way

- [06-state-space-models-v2](../06-state-space-models-v2): with the usual library

---

Large language models. [All projects](../../index.md)
