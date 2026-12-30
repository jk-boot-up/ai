# Text to Numbers with scikit-learn

**Hundreds of articles, and terrible typing mistakes. Pieces of words help where whole words fail.**

![one swapped letter, and the word is unknown](docs/images/terrible-typing-mistakes.svg)

In a large office, nobody counts by hand any more. The library builds the table, and stores only what is not zero.

Then the real world comes in: typing mistakes, words in pairs, and the wish to find topics without anybody telling them. Each of these takes only one or two lines.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **sparse table** | only what is not zero is stored |
| **n-gram** | n words, or n letters, in a row |
| **character n-gram** | pieces of words, for example three letters long |
| **latent semantic analysis** | presses the many columns into a few hidden topics |
| **pipeline** | all steps in a row, as one |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to turn n words into numbers | O(n) | O(n · piece lengths) | O(n · piece lengths) |
| Space for m articles | O(words that occur) | the same | O(m · vocabulary) if you make it a full table |
| Finding k topics | O(k · entries) | O(k · entries) | O(k · entries) |

## The code

From [articles.py](articles.py):

```python
def newspaper(n: int, seed: int) -> tuple[list[str], list[str]]:
    """Articles put together from pieces. One in five also borrows a piece from another page, as real articles do."""
    r = random.Random(seed)
    texts, kinds = [], []
    for i in range(n):
        kind = list(PARTS)[i % 3]
        parts = [r.choice(p) for p in PARTS[kind]] + [r.choice(EXTRAS)]
        if r.random() < 0.2:
            parts[r.randrange(3)] = r.choice(PARTS[r.choice([k for k in PARTS if k != kind])][r.randrange(3)])
        texts.append(" ".join(parts))
        kinds.append(kind)
    return texts, kinds
```

```python
def sorter(pieces: bool = False) -> Pipeline:
    """Whole words, or pieces of three to five letters."""
    turn = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)) if pieces else TfidfVectorizer()
    return make_pipeline(turn, LogisticRegression(alpha=0.1))
```

```python
def typos(text: str, r: random.Random, share: float = 1.0) -> str:
    """Swaps two letters in every longer word."""
    out = []
    for w in text.split():
        if len(w) > 3 and r.random() < share:
            i = r.randrange(len(w) - 1)
            w = w[:i] + w[i + 1] + w[i] + w[i + 2 :]
        out.append(w)
    return " ".join(out)
```

```python
def topics(texts: list[str], n: int = 3) -> np.ndarray:
    """Hidden topics: every article as only n numbers, found without knowing any page."""
    return make_pipeline(TfidfVectorizer(stop_words="english"), TruncatedSVD(n, random_state=0), Normalizer()).fit_transform(texts)
```

```python
def pairs(text: str) -> list[str]:
    """The word pairs of a text: a little of the order is kept."""
    return list(map(str, CountVectorizer(ngram_range=(2, 2)).fit([text]).get_feature_names_out()))
```

| File | What is in it |
| --- | --- |
| [articles.py](articles.py) | Text to numbers with scikit-learn: sparse tables, pairs of words, pieces of words against typing mistakes, and hidden topics. |
| [demo.py](demo.py) | Follows a large newspaper office with thousands of articles and many typing mistakes. |
| [test_articles.py](test_articles.py) | Tests of the library form. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Turning the sparse table into a full one | With many texts, the memory is full at once |
| Pieces of words from the start | They need ten times as many columns. Try whole words first. |
| Judging by texts made from the same pieces | Our articles are simple. With real ones, 100% would be suspicious. |

## When to use it, and when not

- **Yes:** Sorting mail, reviews and tickets, also with many typing mistakes
- **No:** When the meaning matters more than the words

## Try it yourself

1. Which pieces of three letters does "storm" have?

   <details><summary>Answer</summary>

   sto, tor and orm, and with the edges also " st" and "rm ".

   </details>

2. Why do pieces survive a typing mistake?

   <details><summary>Answer</summary>

   Only the pieces around the mistake change. The others are still right.

   </details>

3. The table is 91% empty. How much does the sparse form save?

   <details><summary>Answer</summary>

   Almost as much: it stores the 9%, and where they are.

   </details>

## Sources

- Deerwester and others, *Indexing by Latent Semantic Analysis*, 1990.

## The same, written in another way

- [01-text-to-numbers-v1](../01-text-to-numbers-v1): by hand

---

Words and sequences. [All projects](../../index.md)
