# Positions

**The dog bites the man, or the man bites the dog? The same words, but in another order. So every word needs a place.**

![fast hands and slow hands](docs/images/the-hands-of-many-clocks.svg)

Self-attention looks at who is there, but not at where they stand. For it, a sentence is a bag full of words.

There are two beautiful ideas to repair that, and both of them have to do with clocks: give every place the hands of several clocks, or turn the words themselves.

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
| **position** | the place of a word in the text |
| **sinusoidal encoding** | every place gets the hands of several clocks |
| **rotary encoding** | the words themselves are turned, further and further |
| **relative position** | how far apart two words are, no matter where |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n · d) | O(n · d) | O(n · d) |
| Space | O(1), if it is calculated when needed | O(n · d) | O(n · d) |
| Weights to learn | 0 | 0 | 0 |

## The code

From [places.py](places.py):

```python
def clocks(places: int, size: int = 16, slowest: float = 100.0) -> np.ndarray:
    """Every place gets the hands of size / 2 clocks. The first one turns fast, and each further one more slowly."""
    speed = slowest ** (-np.arange(size // 2) / (size // 2))
    angle = np.arange(places)[:, None] * speed
    out = np.empty((places, size))
    out[:, 0::2], out[:, 1::2] = np.sin(angle), np.cos(angle)
    return out
```

```python
def turn(X: np.ndarray, places: np.ndarray, slowest: float = 100.0) -> np.ndarray:
    """Rotary positions: takes the numbers in pairs, and turns each pair like a hand. The further back in the text, the further it is turned."""
    half = X.shape[1] // 2
    angle = places[:, None] * slowest ** (-np.arange(half) / half)
    a, b = X[:, 0::2], X[:, 1::2]
    out = np.empty_like(X)
    out[:, 0::2], out[:, 1::2] = a * np.cos(angle) - b * np.sin(angle), a * np.sin(angle) + b * np.cos(angle)
    return out
```

```python
def points(X: np.ndarray, kind: str = "none", start: int = 0) -> np.ndarray:
    """How much each word looks at each other one, with and without places. `start` is where the text begins."""
    places = np.arange(start, start + len(X))
    if kind == "clocks":
        X = X + clocks(start + len(X))[start:]
    if kind == "turned":
        X = turn(X, places)
    return X @ X.T / np.sqrt(X.shape[1])
```

```python
def meaning(sentence: str, kind: str) -> np.ndarray:
    """What the word bites has seen after one round of looking."""
    words = sentence.split()
    X = np.array([WORDS[w] for w in words])
    p = points(X, kind)
    s = np.exp(p - p.max(axis=1, keepdims=True))
    s /= s.sum(axis=1, keepdims=True)
    seen = X + clocks(len(words)) if kind == "clocks" else X
    return (s @ seen)[words.index("bites")]
```

| File | What is in it |
| --- | --- |
| [places.py](places.py) | Who bites whom? Words need a place. By hand: the hands of many clocks, and turning the words themselves. |
| [demo.py](demo.py) | Follows a dog, a man and a bite, and the question of who did what to whom. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_places.py](test_places.py) | Tests of the places. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Simply adding the number of the place | Large numbers drown out the meaning of the word |
| All clocks at the same speed | Then the places repeat after one turn |
| Turning the content as well | Only turn the question and the label. The content stays as it is. |

## When to use it, and when not

- **Yes:** Turning in nearly all new language models
- **No:** If the order really does not matter, for example for a bag of ingredients

## Try it yourself

1. What does the first place (0) get from every clock?

   <details><summary>Answer</summary>

   0 and 1: all hands stand at the start.

   </details>

2. A word is turned by 30 degrees for each place. How far apart are the turns of places 5 and 8?

   <details><summary>Answer</summary>

   90 degrees, just as for places 105 and 108.

   </details>

3. Why does turning not change how long a word is?

   <details><summary>Answer</summary>

   A hand does not get longer or shorter when it turns.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017, for the clocks; Su and others, *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021, for turning.

## The same, written in another way

- [04-positions-v2](../04-positions-v2): with the usual library

---

Transformers. [All projects](../../index.md)
