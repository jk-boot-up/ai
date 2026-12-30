# Convolution

**A small window slides over a photo and asks the same question everywhere: is there an edge here?**

![smaller, but the edges are still there](docs/images/keep-only-the-strongest.svg)

For a computer, a photo is only a large table of numbers. How can it find an eye, a wheel or an edge in it?

With a tiny window that slides over the photo. At every place it multiplies, adds up, and moves on. This one idea is behind face recognition, X-ray diagnosis and self-driving cars.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **pixel** | one point of a photo, as a number for its brightness |
| **kernel, or filter** | the small window with its weights |
| **feature map** | all answers of a window, again as a picture |
| **stride** | how far the window moves in each step |
| **padding** | a border of zeros, so that the result stays as large as the photo |
| **pooling** | making it smaller, by keeping only the strongest answer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, photo with n points, window with k | O(n · k) | O(n · k) | O(n · k) |
| With large steps s | O(n · k / s²) | O(n · k / s²) | O(n · k) |
| Space | O(n) | O(n) | O(n) |

In mathematics, a convolution turns the window upside down first. In deep learning, nobody does, because the weights are learned anyway.

## The code

From [window.py](window.py):

```python
def slide(picture: np.ndarray, window: np.ndarray, stride: int = 1, edge: int = 0) -> np.ndarray:
    """Puts the window on every place, multiplies point by point, and adds up. O(places · window)."""
    if edge:
        picture = np.pad(picture, edge)
    h, w = window.shape
    rows, cols = (picture.shape[0] - h) // stride + 1, (picture.shape[1] - w) // stride + 1
    out = np.empty((rows, cols))
    for r in range(rows):
        for c in range(cols):
            place = picture[r * stride : r * stride + h, c * stride : c * stride + w]
            out[r, c] = (place * window).sum()
    return out
```

```python
def edges(picture: np.ndarray) -> np.ndarray:
    """How strong the edge is at every place, whichever way it runs."""
    return np.hypot(slide(picture, UPRIGHT), slide(picture, LYING))
```

```python
def strongest(picture: np.ndarray, size: int = 2) -> np.ndarray:
    """Max pooling: of every little square, only the largest number is kept."""
    h, w = (s // size * size for s in picture.shape)
    return picture[:h, :w].reshape(h // size, size, w // size, size).max(axis=(1, 3))
```

```python
def find(picture: np.ndarray, pattern: np.ndarray) -> tuple[int, int]:
    """Where in the picture is this pattern? A window that looks like the pattern answers loudest there."""
    window = pattern - pattern.mean()
    answer = slide(picture, window)
    # bright places are loud anyway, so each answer is divided by how lively its place is
    ones = np.ones_like(window)
    lively = slide(picture**2, ones) - slide(picture, ones) ** 2 / window.size
    r, c = np.unravel_index(int((answer / np.sqrt(lively + 1e-9)).argmax()), answer.shape)
    return int(r), int(c)
```

| File | What is in it |
| --- | --- |
| [window.py](window.py) | A small window slides over a photo, and at every place it asks one question. |
| [demo.py](demo.py) | Follows a small window that slides over the photo of a palace. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_window.py](test_window.py) | Tests of the sliding window. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The result is smaller than expected | A window of 3 has no place at the border. Add a border of one. |
| The numbers suddenly go below zero | That is right: dark to bright and bright to dark have opposite signs |
| Searching for a pattern without taking the average away | Then bright places always win |

## When to use it, and when not

- **Yes:** Photos, sounds, and everything in which neighbours belong together
- **No:** Tables in which the order of the columns means nothing

## Try it yourself

1. A photo has 100 by 100 points, and the window is 5 by 5. How large is the result?

   <details><summary>Answer</summary>

   96 by 96.

   </details>

2. What does a window do that has a 1 in the middle and zeros around it?

   <details><summary>Answer</summary>

   Nothing: the photo stays as it is.

   </details>

3. How do you find edges that run at an angle?

   <details><summary>Answer</summary>

   Take both windows, and combine their answers as in Pythagoras. That is what `edges` does.

   </details>

## Sources

- The photo "China" is by the user ultraorange_raf, licence CC BY 2.0, and comes with scikit-learn.
- Sobel and Feldman, 1968, for the window that finds edges; Fukushima, *Neocognitron*, 1980.

## The same, written in another way

- [01-convolution-v2](../01-convolution-v2): with the usual library

---

Seeing. [All projects](../../index.md)
