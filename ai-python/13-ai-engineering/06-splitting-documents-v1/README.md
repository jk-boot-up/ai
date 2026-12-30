# Splitting Documents

**Before a computer can search a manual, it has to be cut into pieces. If you cut in the wrong place, the answer falls apart.**

![cut where the writer has cut](docs/images/one-topic-one-piece.svg)

A long text is cut into pieces, so that a search can find the right place, and a model does not have to read everything. It sounds like a minor detail, but it decides whether the answer is complete.

Here, you cut the manual of a coffee machine in four ways, and put the same twelve questions to each of them.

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
| **chunk** | one piece of a document |
| **chunking** | cutting a document into pieces |
| **overlap** | a strip that belongs to both neighbours |
| **chunk size** | how long a piece may be |
| **metadata** | what is stored with a piece, such as its heading or its page |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to cut a text of n letters | O(n) | O(n) | O(n) |
| Space with an overlap of v letters in pieces of g | O(n) | O(n · g / (g - v)) | very much, if v is nearly as large as g |
| Quality | each topic has a heading | whole sentences | a table is cut through the middle |

The search that is used here only compares words. A search by meaning has the same trouble with torn pieces.

## The code

From [manual.py](manual.py):

```python
def by_length(text: str, letters: int = 200, overlap: int = 0) -> list[str]:
    """Cuts like a pair of scissors with closed eyes: always after the same number of letters."""
    flat, step = " ".join(text.split()), letters - overlap
    return [flat[i:i + letters] for i in range(0, max(1, len(flat) - overlap), step)]
```

```python
def sentences(text: str) -> list[str]:
    return [s for line in text.splitlines() for s in ([line] if line.startswith("#") else re.split(r"(?<=[.?!]) ", line)) if s]
```

```python
def by_sentences(text: str, letters: int = 200) -> list[str]:
    """Never cuts through a sentence, but does not care where a new topic begins."""
    out = [""]
    for s in sentences(text):
        if out[-1] and len(out[-1]) + len(s) + 1 > letters:
            out.append("")
        out[-1] = f"{out[-1]} {s}".strip()
    return out
```

```python
def by_topic(text: str, letters: int = 400) -> list[str]:
    """One piece for each heading. If it gets too long, it is cut between two sentences, and each part gets the heading again."""
    out = []
    for part in re.split(r"(?m)^# ", text)[1:]:
        heading, body = part.strip().split("\n", 1)
        out += [f"{heading}: {piece}" for piece in by_sentences(body, letters - len(heading) - 2)]
    return out
```

```python
class Search:
    """Finds the piece that shares the most telling words with the question. Rare words count more than common ones."""

    def __init__(self, pieces: list[str]) -> None:
        self.pieces, self.bags = pieces, [Counter(words(p)) for p in pieces]
        seen = Counter(w for b in self.bags for w in b)
        self.rare = {w: math.log(1 + len(pieces) / n) for w, n in seen.items()}
        self.usual = sum(b.total() for b in self.bags) / len(self.bags)

    def score(self, question: str, bag: Counter) -> float:
        long = 0.5 + 0.5 * bag.total() / self.usual
        return sum(self.rare[w] * bag[w] / (bag[w] + long) for w in set(words(question)) if w in bag)

    def best(self, question: str) -> str:
        return max(self.pieces, key=lambda p: self.score(question, self.bags[self.pieces.index(p)]))
```

```python
def complete(piece: str, needed: list[str]) -> bool:
    return all(n.lower() in piece.lower() for n in needed)
```

```python
def grade(pieces: list[str]) -> int:
    """For how many questions is the whole answer in the piece that was found?"""
    s = Search(pieces)
    return sum(complete(s.best(q), needed) for q, needed in QUESTIONS)
```

```python
def to_read(pieces: list[str]) -> float:
    """How many words the model has to read for one question, on average."""
    s = Search(pieces)
    return sum(len(words(s.best(q))) for q, _ in QUESTIONS) / len(QUESTIONS)
```

| File | What is in it |
| --- | --- |
| [manual.py](manual.py) | Cutting a manual into pieces that make sense, in four ways. |
| [demo.py](demo.py) | Follows the manual of a coffee machine under the scissors. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_manual.py](test_manual.py) | Tests of the scissors. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Leaving out the heading | Then a piece says that it takes 30 minutes, but nobody knows what does |
| Cutting tables and lists | A row without its heading is only a row of numbers |
| Never reading the pieces yourself | Print ten of them. If you do not understand a piece, the model will not either. |

## When to use it, and when not

- **Yes:** Before every search in long documents
- **No:** If the whole document is so short that the model can simply read it all

## Try it yourself

1. A text has 1,000 letters. The pieces have 200 letters, and overlap by 100. How many are there?

   <details><summary>Answer</summary>

   Nine.

   </details>

2. Why does each part of a long section get the heading again?

   <details><summary>Answer</summary>

   So that each part says by itself what it is about.

   </details>

3. Why not take pieces that are as large as possible?

   <details><summary>Answer</summary>

   The model has to read more for each question, and pays for it. In a very long text, details also get lost.

   </details>

## Sources

- Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Liu and others, *Lost in the Middle*, 2023.

## The same, written in another way

- 06-splitting-documents-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
