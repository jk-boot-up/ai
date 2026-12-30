# Many Heads

**Several readers go through the same sentence, and each looks for something else. Together, they see more.**

![each reader has one simple task](docs/images/three-readers.svg)

One word often wants to know several things at the same time: what stands before me, which thing do I belong to, and what is happening here? A single look cannot do that well.

So the numbers are cut into parts, and each part looks for itself. That costs nothing extra, and it is used in every large model.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **head** | one reader with its own question |
| **multi-head attention** | several readers at the same time |
| **split** | each head gets its own part of the numbers |
| **output projection** | the table at the end that mixes everything together again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n² · d) | O(n² · d) | O(n² · d), however many heads |
| Space, h heads | O(n² · h) | O(n² · h) | O(n² · h) |
| Weights | 4 · d² | 4 · d² | 4 · d², however many heads |

## The code

From [readers.py](readers.py):

```python
def many_heads(X: np.ndarray, Q: np.ndarray, K: np.ndarray, V: np.ndarray, O: np.ndarray, heads: int) -> tuple[np.ndarray, np.ndarray]:
    """Splits the numbers into `heads` equal parts. Each head looks with its own part, and at the end everything is put together again and mixed."""
    n, size = len(X), Q.shape[1] // heads

    def split(T: np.ndarray) -> np.ndarray:
        return (X @ T).reshape(n, heads, size).transpose(1, 0, 2)
    q, k, v = split(Q), split(K), split(V)
    shares = softmax(q @ k.transpose(0, 2, 1) / np.sqrt(size))
    return (shares @ v).transpose(1, 0, 2).reshape(n, heads * size) @ O, shares
```

```python
def three_readers(places: int = 12, sharp: float = 12.0) -> tuple[np.ndarray, np.ndarray]:
    """Question and label tables, set by hand. One reader looks at the word before, one at the next noun-like word around it, and one at the verb."""
    kinds, size = len(ORDER), places
    Q, K = np.zeros((kinds + places, 3 * size)), np.zeros((kinds + places, 3 * size))
    for p in range(places):                             # the neighbour: ask for place p - 1, and show your own place
        Q[kinds + p, max(p - 1, 0)] = sharp
        K[kinds + p, p] = sharp / 3
    noun, verb = ORDER.index("noun"), ORDER.index("verb")
    Q[:kinds, size] = sharp                             # the thing: everybody asks for nouns ...
    K[noun, size] = sharp / 3
    for p in range(places):                             # ... and rather for those that are close by, and not behind
        for o in range(places):
            Q[kinds + p, size + 1 + o % (size - 1)] += sharp / 4 * np.exp(-abs(o - p - 0.6))
        K[kinds + p, size + 1 + p % (size - 1)] = sharp / 4
    Q[:kinds, 2 * size] = sharp                         # the action: everybody asks for the verb
    K[verb, 2 * size] = sharp / 3
    return Q, K
```

```python
def describe(sentence: str, places: int = 12) -> np.ndarray:
    """Each word as numbers: which kind of word it is, and at which place it stands."""
    words = sentence.split()
    return np.concatenate([np.eye(len(ORDER))[[ORDER.index(KINDS[w]) for w in words]], np.eye(places)[: len(words)]], axis=1)
```

```python
def weights(size: int, heads: int) -> dict[str, int]:
    """Four tables, however many heads there are."""
    assert size % heads == 0
    return {"question": size * size, "label": size * size, "content": size * size, "mix": size * size}
```

| File | What is in it |
| --- | --- |
| [readers.py](readers.py) | Several readers look at the same sentence, each of them for something else. By hand. |
| [demo.py](demo.py) | Follows three readers who go through the same sentence, each with their own question. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_readers.py](test_readers.py) | Tests of several readers, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The size cannot be divided by the number of heads | Then the parts are not equally large. Choose, for example, 48 numbers and 12 heads. |
| Mixing up the axes when cutting | First cut into heads, and only then swap words and heads |
| Leaving out the table at the end | Then what the readers have found is never brought together |

## When to use it, and when not

- **Yes:** In every transformer
- **No:** So many heads that each one has only two or three numbers left

## Try it yourself

1. There are 48 numbers and 4 heads. How many does each head get?

   <details><summary>Answer</summary>

   12.

   </details>

2. How many weights do 8 heads have in place of 4?

   <details><summary>Answer</summary>

   Just as many. Only the cut is different.

   </details>

3. Why does the first word look at itself when it asks for the word before?

   <details><summary>Answer</summary>

   There is none before it. The shares still have to make 100%.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017.

## The same, written in another way

- [03-many-heads-v2](../03-many-heads-v2): with the usual library

---

Transformers. [All projects](../../index.md)
