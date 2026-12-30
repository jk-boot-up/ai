# Answers from Documents

**Where is the key? When are the bins emptied? A good help desk does not guess. It looks it up, reads it out, and tells you on which page it is written.**

![the sentence, and where it comes from](docs/images/find-it-and-quote-it.svg)

A model only knows what it has learned, and if it does not know something, it likes to invent an answer. There is a way out: first look it up in your own documents, and only then answer.

Here, you build the core of it by hand: finding the passage, quoting it, naming the source, and honestly saying, that is not in my papers. There is no language model in it yet. You will see that most of the work is done before.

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
| **RAG** | retrieval-augmented generation: first look it up, and then answer |
| **grounding** | every answer rests on a passage in the documents |
| **citation** | naming the source, so that everybody can check it |
| **abstention** | rather no answer than an invented one |
| **threshold** | how sure it has to be before it answers |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a question, s sentences | O(s) | O(s) | O(s) |
| Space | O(s) | O(s) | O(s) |
| Quality | the question uses the words of the text | some words are the same | completely different words: it finds nothing |

This desk gives whole sentences from the papers. The next version lets a language model put them into its own words.

## The code

From [desk.py](desk.py):

```python
def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]+", text.lower()) if w not in SMALL]
```

```python
class Desk:
    """Looks for the sentence that covers most of the question. If too little is covered, it says so."""

    def __init__(self, house: dict[str, str], least: float = 0.5) -> None:
        self.house, self.least = dict(house), least
        self.lines = [(page, s) for page, text in house.items() for s in re.split(r"(?<=\.) ", text)]
        seen = Counter(w for page, s in self.lines for w in set(words(page + " " + s)))
        self.rare = {w: math.log(1 + len(self.lines) / n) for w, n in seen.items()}
        self.unknown = math.log(1 + len(self.lines))                                  # a word that is nowhere to be found is very telling

    def covers(self, question: str, page: str, sentence: str) -> float:
        """What share of the question is found in this sentence, or at least in its heading?"""
        asked, there = set(words(question)), set(words(page + " " + sentence))
        total = sum(self.rare.get(w, self.unknown) for w in asked)
        return sum(self.rare[w] for w in asked & there) / total if total else 0

    def find(self, question: str) -> tuple[float, str, str]:
        return max(((self.covers(question, p, s), p, s) for p, s in self.lines), key=lambda t: t[0])

    def answer(self, question: str) -> dict:
        sure, page, sentence = self.find(question)
        return {"text": sentence, "source": page, "sure": sure} if sure >= self.least else {"text": "that is not in my papers", "source": None, "sure": sure}
```

```python
def covers(self, question: str, page: str, sentence: str) -> float:
    """What share of the question is found in this sentence, or at least in its heading?"""
    asked, there = set(words(question)), set(words(page + " " + sentence))
    total = sum(self.rare.get(w, self.unknown) for w in asked)
    return sum(self.rare[w] for w in asked & there) / total if total else 0
```

```python
def find(self, question: str) -> tuple[float, str, str]:
    return max(((self.covers(question, p, s), p, s) for p, s in self.lines), key=lambda t: t[0])
```

```python
def answer(self, question: str) -> dict:
    sure, page, sentence = self.find(question)
    return {"text": sentence, "source": page, "sure": sure} if sure >= self.least else {"text": "that is not in my papers", "source": None, "sure": sure}
```

```python
def really_there(answer: dict, house: dict[str, str]) -> bool:
    """The most important check: does the quotation stand in the source, word for word?"""
    return answer["source"] in house and answer["text"] in house[answer["source"]]
```

```python
def grade(desk: Desk) -> tuple[int, int, int]:
    """Right answers, wrong answers to questions that could be answered, and inventions where nothing is written."""
    got = [(desk.answer(q)["source"], page) for q, page in ASKED]
    return sum(a == b for a, b in got), sum(a not in (b, None) for a, b in got), sum(desk.answer(q)["source"] is not None for q in FOREIGN)
```

| File | What is in it |
| --- | --- |
| [desk.py](desk.py) | A help desk that only says what is written down, and quotes its source. |
| [demo.py](demo.py) | Follows the guests of a holiday home to a help desk that only believes its papers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_desk.py](test_desk.py) | Tests of the help desk. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Answering at any price | Without a limit, it answers every question, even those about which nothing is written |
| Naming a source without checking it | The page may exist, although the sentence is not on it. Compare word for word. |
| Forgetting old papers | If an outdated page stays in the folder, it goes on being quoted |

## When to use it, and when not

- **Yes:** Holiday homes, manuals, company rules: wherever the answer is written down somewhere
- **No:** If the answer is not in any document, but has to be thought out or calculated

## Try it yourself

1. Why does an unknown word in the question count so much?

   <details><summary>Answer</summary>

   It is nowhere in the papers. That is a strong sign that the question is about something else.

   </details>

2. You raise the limit from 50% to 90%. What do you win, and what do you lose?

   <details><summary>Answer</summary>

   Nothing is invented any more, but one question that could be answered stays open.

   </details>

3. Why can the desk answer the question about the pool without any training?

   <details><summary>Answer</summary>

   The knowledge is in the papers, not in the program. A new page is enough.

   </details>

## Sources

- Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Rajpurkar and others, *Know What You Don't Know*, 2018.

## The same, written in another way

- 07-answers-from-documents-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
