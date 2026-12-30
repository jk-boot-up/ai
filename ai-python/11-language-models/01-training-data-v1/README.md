# Training Data

**A language model becomes what it reads. So before it reads anything, somebody has to tidy up the pile.**

![little, but good](docs/images/what-is-left.svg)

Large language models read a good part of the internet. But the internet is full of adverts, repetitions and private things. If you put rubbish in, you get rubbish out.

So most of the work happens before the training. Here, you see each step of this great laundry with ten small pages, and with nothing but simple rules.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **corpus** | the pile of texts from which a model learns |
| **filtering** | throwing away what is of no use |
| **deduplication** | keeping only one of several almost equal texts |
| **contamination** | the exam questions are already in the training texts |
| **personal data** | names, addresses, telephone numbers |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to clean n pages of length m | O(n · m) | O(n · m) | O(n · m) |
| Time to find twins | O(n · m), if there are none left to compare | O(n² · m) | O(n² · m): everybody with everybody |
| Space | O(n · m) | O(n · m) | O(n · m) |

## The code

From [clean.py](clean.py):

```python
def text_of(page: str) -> str:
    """Throws away programs, menus and everything in angle brackets."""
    page = re.sub(r"<(script|style|nav|footer)>.*?</\1>", " ", page, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)).strip()
```

```python
def complaint(text: str) -> str | None:
    """The first reason to throw a text away, or None if it is good."""
    w = words(text)
    if len(w) < 15:
        return "too short, or hardly any words"
    if sum(c.isupper() for c in text) > 0.3 * sum(c.isalpha() for c in text):
        return "it shouts"
    if len(zlib.compress(text.encode())) < 0.35 * len(text):
        return "always the same"                          # what can be packed very small says little
    if sum(x in COMMON for x in w) < 0.15 * len(w):
        return "another language, or no sentences"
    return None
```

```python
def pieces(text: str, n: int = 4) -> set[tuple[str, ...]]:
    """All groups of four words in a row."""
    w = words(text)
    return {tuple(w[i : i + n]) for i in range(len(w) - n + 1)}
```

```python
def alike(a: str, b: str) -> float:
    """The share of word groups that both have in common."""
    p, q = pieces(a), pieces(b)
    return len(p & q) / max(len(p | q), 1)
```

```python
def without_private(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]*\w", "[mail]", text)
    return re.sub(r"\b\d[\d /-]{6,}\d\b", "[phone]", text)
```

```python
def clean(pages: dict[str, str], secret: list[str], too_alike: float = 0.5) -> tuple[dict[str, str], dict[str, str]]:
    """The whole washing line. Returns what is good, and why the others were thrown away."""
    good: dict[str, str] = {}
    away: dict[str, str] = {}
    for name, page in pages.items():
        t = text_of(page)
        why = complaint(t)
        if not why and any(len(pieces(t) & pieces(s)) > 3 for s in secret):
            why = "it gives the exam away"
        if not why:
            twin = next((n for n, g in good.items() if alike(t, g) > too_alike), None)
            why = f"almost the same as {twin}" if twin else None
        if why:
            away[name] = why
        else:
            good[name] = without_private(t)
    return good, away
```

| File | What is in it |
| --- | --- |
| [clean.py](clean.py) | Cleans a pile of web pages, by hand: take the text out, throw away rubbish and repetitions, and black out private things. |
| [demo.py](demo.py) | Follows ten web pages through a washing line. |
| [test_clean.py](test_clean.py) | Tests of the washing line. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Rules that are too strict | They also throw away poems, lists and slang. Look at what is being thrown away. |
| Only removing exact copies | Most copies are slightly changed. Compare groups of words. |
| Forgetting the exam | If the questions were in the training texts, a good mark means nothing |

## When to use it, and when not

- **Yes:** Before every training, also before a small one
- **No:** Collecting texts that you are not allowed to use. Ask about the rights first.

## Try it yourself

1. The text is: a b c d e. How many groups of four words does it have?

   <details><summary>Answer</summary>

   Two: a b c d, and b c d e.

   </details>

2. Two texts share 3 groups, and together they have 6 different ones. How alike are they?

   <details><summary>Answer</summary>

   50%.

   </details>

3. Why can a text that packs very small be a bad one?

   <details><summary>Answer</summary>

   It repeats itself. There is little in it.

   </details>

## Sources

- Penedo and others, *The FineWeb Datasets*, 2024; Lee and others, *Deduplicating Training Data Makes Language Models Better*, 2022.

## The same, written in another way

- [01-training-data-v2](../01-training-data-v2): with the usual library

---

Large language models. [All projects](../../index.md)
