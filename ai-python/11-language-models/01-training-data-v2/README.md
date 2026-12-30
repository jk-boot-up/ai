# Training Data with Libraries

**Three thousand pages, and more than four million possible pairs. Fingerprints and drawers find the twins in a moment.**

![a long text becomes a tiny card](docs/images/a-fingerprint-for-texts.svg)

With ten pages, simple rules were enough, and we could compare everybody with everybody. With thousands or billions, neither works.

So a small model learns to smell good texts. And a very beautiful trick finds copies without comparing them: fingerprints and drawers.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 160 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **classifier** | the nose: sorts texts into good and bad |
| **MinHash** | a fingerprint of a text: similar texts have similar ones |
| **locality-sensitive hashing** | drawers: what is similar lands in the same one |
| **hashing** | turning words into numbers without keeping a list |
| **recall** | how many of the copies were found |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the fingerprints, n texts of length m, k numbers | O(n · m · k) | the same | the same |
| Comparisons | O(n) | O(n + pairs of twins) | O(n²), if all are alike |
| Space | O(n · k) | O(n · k) | O(n · k) |

## The code

From [clean.py](clean.py):

```python
def text_of(page: str) -> str:
    r = Reader()
    r.feed(page)
    return " ".join(r.parts)
```

```python
def pile(n: int, seed: int = 0) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Invents web pages. Returns them, which ones are good, and from which other page each one was copied (-1: from none)."""
    r, pages, good, source = random.Random(seed), [], [], []
    for i in range(n):
        if i > 20 and r.random() < 0.25:
            j = r.randrange(i)
            while source[j] >= 0:
                j = source[j]
            t = text_of(pages[j]).split()
            for _ in range(r.randrange(3)):
                t[r.randrange(len(t))] = r.choice(["really", "very", "some"])
            pages.append(f"<html><nav>Copy | Paste</nav><p>{' '.join(t)}</p></html>")
            good.append(good[j])
            source.append(j)
            continue
        ok = r.random() < 0.5
        words = r.choice(list(THINGS.values()))
        lines = []
        for line in r.choices(GOOD if ok else BAD, k=r.randint(6, 9)):
            a, b = r.sample(words, 2)
            lines.append(line.format(a=a, b=b, n=r.randint(3, 1999)))
        pages.append(f"<html><nav>Home | Shop</nav><p>{' '.join(lines)}</p><footer>Cookies</footer></html>")
        good.append(ok)
        source.append(-1)
    return pages, np.array(good), np.array(source)
```

```python
def nose(texts: list[str], good: np.ndarray) -> Pipeline:
    """Learns from a few pages that people have judged, what a good text looks like."""
    return make_pipeline(HashingVectorizer(n_features=2**14, ngram_range=(1, 2)), LogisticRegression(max_iter=500)).fit(texts, good)
```

```python
def prints(texts: list[str], n: int = 64, group: int = 3, seed: int = 0) -> np.ndarray:
    """A fingerprint of 64 numbers for each text (MinHash). The more word groups two texts share, the more numbers are the same."""
    r, prime = np.random.default_rng(seed), 2**31 - 1
    a, b = r.integers(1, prime, n, dtype=np.int64), r.integers(0, prime, n, dtype=np.int64)
    out = np.empty((len(texts), n), np.int64)
    number: dict[tuple[str, ...], int] = {}
    for i, t in enumerate(texts):
        w = t.lower().split()
        ids = np.array([number.setdefault(tuple(w[k : k + group]), len(number) + 1) for k in range(max(len(w) - group + 1, 1))], np.int64)
        out[i] = ((ids[:, None] * a + b) % prime).min(0)
    return out
```

```python
def twins(marks: np.ndarray, bands: int = 16, at_least: float = 0.6) -> tuple[list[tuple[int, int]], int]:
    """Puts texts whose fingerprints agree in one of the 16 parts into the same drawer, and only compares those in a drawer.
    Returns the pairs, and how many comparisons were needed."""
    drawers: dict[tuple, list[int]] = {}
    per, pairs = marks.shape[1] // bands, set()
    for i, m in enumerate(marks):
        for k in range(bands):
            drawer = drawers.setdefault((k, *m[k * per : (k + 1) * per].tolist()), [])
            pairs.update((j, i) for j in drawer)
            drawer.append(i)
    return sorted((i, j) for i, j in pairs if (marks[i] == marks[j]).mean() >= at_least), len(pairs)
```

```python
def without_twins(n: int, pairs: list[tuple[int, int]]) -> np.ndarray:
    """Keeps only the first one of each group."""
    keep = np.ones(n, bool)
    for i, j in pairs:
        if keep[i]:
            keep[j] = False
    return keep
```

| File | What is in it |
| --- | --- |
| [clean.py](clean.py) | Cleans a large pile of web pages with libraries: a learned nose for good texts, and twins found without comparing everybody with everybody. |
| [demo.py](demo.py) | Follows three thousand web pages through the washing line. |
| [test_clean.py](test_clean.py) | Tests of the library form. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Judging the nose with the pages from which it has learned | Always test it with others |
| Drawers that are too narrow | Then slightly changed copies are missed. Several parts of the fingerprint give several chances. |
| The nose only likes one kind of text | It learns the taste of those who judged. Let different people do it. |

## When to use it, and when not

- **Yes:** For all large collections: texts, pictures, customer data
- **No:** A few hundred texts: there, comparing everybody with everybody is fast enough

## Try it yourself

1. How many pairs are there among 3,000 pages?

   <details><summary>Answer</summary>

   3,000 · 2,999 / 2 = 4,498,500.

   </details>

2. Two texts share 75% of their word groups. How many of 64 numbers are the same, on average?

   <details><summary>Answer</summary>

   48.

   </details>

3. Why are there 16 drawers for each text, and not only one?

   <details><summary>Answer</summary>

   If one part of the fingerprint is different, another one may still be the same.

   </details>

## Sources

- Broder, *On the Resemblance and Containment of Documents*, 1997; Penedo and others, *The FineWeb Datasets*, 2024.

## The same, written in another way

- [01-training-data-v1](../01-training-data-v1): by hand

---

Large language models. [All projects](../../index.md)
