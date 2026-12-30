# Diffusion

**Making something unclear is easy. But if you can take away a little fog at a time, a picture appears from nothing.**

![order comes out of pure chance](docs/images/out-of-the-fog.svg)

The best painting machines of today do not begin with an empty page. They begin with pure noise, and take a little of it away, again and again, until a picture is left.

Here, you see the whole idea without any network: with points on a sheet of paper, and with an answer that we can calculate exactly.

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
| **diffusion** | slowly dissolving something in noise, and going back |
| **noise level** | how thick the fog is |
| **denoiser** | guesses what is behind the fog |
| **reverse process** | the way back, from the noise to the picture |
| **sampling step** | guess, and go a part of the way |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one step, n known points | O(n) | O(n) | O(n) for each new point |
| Time for a new point, k steps | O(k · n) | O(k · n) | O(k · n) |
| Space | O(n) | O(n) | O(n) |

## The code

From [fog.py](fog.py):

```python
def fog(x: np.ndarray, much: float, r: np.random.Generator) -> np.ndarray:
    """Pushes every point somewhere by chance. `much` is how far on average."""
    return x + much * r.normal(size=x.shape)
```

```python
def guess(z: np.ndarray, much: float, known: np.ndarray) -> np.ndarray:
    """Where did a foggy point probably come from? The average of all known points; those from which it could easily have come count most.
    This is the best possible answer. A network has to learn it, but here we can calculate it."""
    d = ((z[:, None] - known[None]) ** 2).sum(2) / (2 * much**2)
    w = np.exp(-(d - d.min(1, keepdims=True)))
    return w @ known / w.sum(1, keepdims=True)
```

```python
def levels(steps: int, most: float = 3.0, least: float = 0.004) -> np.ndarray:
    """From thick fog to a clear view: each level is thinner than the last by the same factor, and at the end there is none."""
    return np.append(np.geomspace(most, least, steps), 0.0)
```

```python
def clear_up(z: np.ndarray, known: np.ndarray, steps: int, r: np.random.Generator | None = None) -> list[np.ndarray]:
    """Begins with pure fog. Each time: guess where it came from, and go only a part of the way there, until the fog is as thin as the next level.
    With `r`, a little new fog is added at each step, and taken away again."""
    much, way = levels(steps), [z]
    for a, b in zip(much, much[1:], strict=False):
        home = guess(z, a, known)
        if r is None or b == 0:
            z = home + b / a * (z - home)
        else:
            fresh = b * np.sqrt(1 - (b / a) ** 2)
            z = home + np.sqrt(b**2 - fresh**2) / a * (z - home) + fresh * r.normal(size=z.shape)
        way.append(z)
    return way
```

```python
def distance(a: np.ndarray, b: np.ndarray) -> float:
    """How far points are from the pattern on average: the distance to the nearest known point."""
    return float(np.sqrt(((a[:, None] - b[None]) ** 2).sum(2)).min(1).mean())
```

| File | What is in it |
| --- | --- |
| [fog.py](fog.py) | Takes noise away, a little at a time. By hand, with points on a sheet of paper, and without any network. |
| [demo.py](demo.py) | Follows points that get lost in the fog, and finds the way back. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_fog.py](test_fog.py) | Tests of the fog. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Going all the way to the first guess | In thick fog, the guess is only the average of everything. Go a part of the way, and guess again. |
| Equal steps from thick to thin | Most happens in thin fog. Make each level thinner by the same factor. |
| Believing that a perfect guess is the goal | Then only copies come out. A network that has to generalise invents something new. |

## When to use it, and when not

- **Yes:** To understand painting machines, before a network comes into it
- **No:** Real pictures: there, nobody can calculate the guess, and a network has to learn it

## Try it yourself

1. There are two known points, at 0 and at 2, and the foggy point is at 1. Where did it come from?

   <details><summary>Answer</summary>

   The best guess is 1: both are equally likely.

   </details>

2. The fog is halved at each of 3 steps, starting at 4. How thick is it afterwards?

   <details><summary>Answer</summary>

   0.5.

   </details>

3. Why does the guess in thick fog point to the middle?

   <details><summary>Answer</summary>

   It could have come from anywhere, so the average is the best answer.

   </details>

## Sources

- Sohl-Dickstein and others, *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*, 2015; Karras and others, *Elucidating the Design Space of Diffusion-Based Generative Models*, 2022.

## The same, written in another way

- [04-diffusion-v2](../04-diffusion-v2): with the usual library

---

Making pictures. [All projects](../../index.md)
