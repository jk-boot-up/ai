# Long Texts

**Twice as long a text means four times as much work. How do you read a whole book, then?**

![from neighbour to neighbour](docs/images/hand-it-on.svg)

In a transformer, every word looks at all the words before it. With a letter, that is quick. With a whole novel, it is billions of looks.

There are several ways out: work in portions, look only at the neighbours, hand news on from floor to floor, and keep a notice board. You see all of them here, with a needle in a haystack.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 680 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **context window** | how much text a model can look at at once |
| **sliding window attention** | everybody looks only at the last few words |
| **receptive field** | how far news can travel over all floors |
| **global tokens** | a notice board that everybody can see |
| **needle in a haystack** | a test: is one single sentence found in a long text? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n words, everybody looks at everybody | O(n²) | O(n²) | O(n²) |
| Time with a window of w | O(n · w) | O(n · w) | O(n · w) |
| Space for the shares, in portions of p | O(p · n) | O(p · n) | O(n²), if everything is one portion |

## The code

From [book.py](book.py):

```python
def full(q: np.ndarray, k: np.ndarray, v: np.ndarray) -> tuple[np.ndarray, int]:
    """Everybody looks at everybody before them. Returns the result, and the largest number of shares that lay on the table at once."""
    n = len(q)
    points = np.where(np.tri(n, dtype=bool), q @ k.T, -np.inf)
    return softmax(points) @ v, n * n
```

```python
def in_portions(q: np.ndarray, k: np.ndarray, v: np.ndarray, portion: int) -> tuple[np.ndarray, int]:
    """Exactly the same result, but the questions are worked off in portions. The table never gets larger than portion · n."""
    out = np.empty_like(v)
    for a in range(0, len(q), portion):
        b = min(a + portion, len(q))
        points = np.where(np.tri(b - a, b, a, dtype=bool), q[a:b] @ k[:b].T, -np.inf)
        out[a:b] = softmax(points) @ v[:b]
    return out, portion * len(q)
```

```python
def window(q: np.ndarray, k: np.ndarray, v: np.ndarray, back: int, always: int = 0) -> tuple[np.ndarray, int]:
    """Everybody looks only at the last `back` words, and at the first `always` words of the text, which serve as a notice board."""
    out = np.empty_like(v)
    looks = 0
    for i in range(len(q)):
        near = np.arange(max(0, i - back + 1), i + 1)
        who = np.union1d(near, np.arange(min(always, i + 1)))
        out[i] = softmax(q[i] @ k[who].T) @ v[who]
        looks += len(who)
    return out, looks
```

```python
def looks(n: int) -> int:
    return n * (n + 1) // 2
```

```python
def reach(floors: int, back: int) -> int:
    """How far back can news travel, if on every floor it is handed on by up to `back` - 1 words?"""
    return floors * (back - 1)
```

```python
def telegraph(n: int, floors: int, back: int) -> int:
    """Tries it out: puts a message on the first word, and lets it be handed on. Returns the last word that has heard of it."""
    knows = np.zeros(n)
    knows[0] = 1
    for _ in range(floors):
        knows = np.array([knows[max(0, i - back + 1) : i + 1].max() for i in range(n)])
    return int(np.flatnonzero(knows)[-1])
```

```python
def haystack(n: int, at: int, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """A long text of random words. At place `at` stands a needle, and the last word asks for it. The needle has the content 1, all others 0."""
    r = np.random.default_rng(seed)
    k = r.normal(size=(n, 32)) * 0.7
    q, v = r.normal(size=(n, 32)) * 0.5, np.zeros((n, 1))
    q[-1] = k[at] * 0.9
    v[at] = 1
    return q, k, v
```

| File | What is in it |
| --- | --- |
| [book.py](book.py) | Reading a whole book at once, by hand: do not look at everything, or at least do not write everything down. |
| [demo.py](demo.py) | Follows a question at the end of a very long text, and its answer somewhere far in front. |
| [test_book.py](test_book.py) | Tests of reading long texts. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Thinking that portions make it faster | They only save memory. The number of looks stays the same. |
| A window without a notice board | The task often stands at the very beginning, and is then forgotten |
| Believing that a long window means good reading | The longer the text, the more the attention is spread. Test it with needles. |

## When to use it, and when not

- **Yes:** For books, long conversations and large programs
- **No:** If only a few places matter: then look for these first, and read only them

## Try it yourself

1. A text gets three times as long. How many times as many looks are there?

   <details><summary>Answer</summary>

   Nine times.

   </details>

2. There are 5 floors, with windows of 11 words. How far does news travel?

   <details><summary>Answer</summary>

   5 · 10 = 50 words.

   </details>

3. What does a notice board with 10 places cost, for a text of 2,000 words?

   <details><summary>Answer</summary>

   At most 20,000 looks more.

   </details>

## Sources

- Beltagy, Peters and Cohan, *Longformer*, 2020; Dao and others, *FlashAttention*, 2022.

## The same, written in another way

- [05-long-texts-v2](../05-long-texts-v2): with the usual library

---

Large language models. [All projects](../../index.md)
