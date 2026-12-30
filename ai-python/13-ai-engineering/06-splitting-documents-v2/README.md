# Splitting Documents

**Real documents have chapters, sections and tables. Finished scissors know that, if you tell them what to look for.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![every piece knows where it comes from](docs/images/the-headings-go-along.svg)

In the version by hand, you learned where to cut. A library brings scissors for many kinds of documents: for texts with headings, for tables, and even for programs.

Here, you cut a manual with a table in three ways. The search is done by a real model that looks for meaning. You will see that the headings make all the difference.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 60 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **text splitter** | finished scissors from a library |
| **recursive splitting** | first try a good place for cutting, and only if necessary a worse one |
| **metadata** | what goes along with a piece, here the path of its headings |
| **Markdown** | a simple way of writing headings and tables with plain signs |
| **chunk size** | how long a piece may be |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to cut a text of n letters | O(n) | O(n) | O(n · l), with l kinds of places to try |
| Time to search p pieces | O(p) | O(p) | O(p) |
| Space | O(n) | O(n) | O(n), and the headings again for each piece |

The places on the map come from a real small model. They are kept in the file answers.json, so the project also runs without it.

## The code

From [scissors.py](scissors.py):

```python
def blind(text: str, letters: int = 160) -> list[str]:
    return [text[i : i + letters] for i in range(0, len(text), letters)]
```

```python
def gentle(text: str, letters: int = 160) -> list[str]:
    """Tries to cut at an empty line first, then at the end of a line, then between two sentences, and only then between two words."""
    return RecursiveCharacterTextSplitter(chunk_size=letters, chunk_overlap=0, separators=["\n\n", "\n", ". ", " "], keep_separator="end").split_text(
        text
    )
```

```python
def by_headings(text: str) -> list[str]:
    """Cuts at the headings, and writes the whole path of headings in front of each piece."""
    parts = MarkdownHeaderTextSplitter([("#", "chapter"), ("##", "section")]).split_text(text)
    return [f"{p.metadata['chapter']}, {p.metadata['section']}: {p.page_content}" for p in parts]
```

```python
def programs(text: str, letters: int = 160) -> list[str]:
    """Knows where a function begins, and does not cut through it if it can be avoided."""
    return RecursiveCharacterTextSplitter.from_language(Language.PYTHON, chunk_size=letters, chunk_overlap=0).split_text(text)
```

```python
def best(pieces: list[str], questions: list[str]) -> list[str]:
    """The nearest piece for each question, found by meaning."""
    near = places(questions) @ places(pieces).T
    return [pieces[i] for i in near.argmax(1)]
```

```python
def complete(piece: str, needed: list[str]) -> bool:
    flat = re.sub(r"\s+", " ", piece).lower()
    return all(n.lower() in flat for n in needed)
```

```python
def grade(pieces: list[str]) -> int:
    found = best(pieces, [q for q, _ in QUESTIONS])
    return sum(complete(p, needed) for p, (_, needed) in zip(found, QUESTIONS, strict=True))
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [scissors.py](scissors.py) | Finished scissors from a library: for headings, for long texts and for programs. |
| [demo.py](demo.py) | Follows a manual with a table under finished scissors. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_scissors.py](test_scissors.py) | Tests of the finished scissors. They use the recorded places. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking the settings from an example on the internet | The right size depends on your documents. Measure it with your own questions. |
| Cutting a table like a text | A row without the first line is only a row of words |
| Leaving the headings only in the metadata | The search by meaning cannot see them there. Write them in front of the piece. |

## When to use it, and when not

- **Yes:** For documents with a clear structure: manuals, contracts, web pages, programs
- **No:** If scanned pages have no headings at all. There, somebody first has to recognise what is what.

## Try it yourself

1. Why does the piece begin with: Trouble, Lamps?

   <details><summary>Answer</summary>

   It is the path of headings, so that the piece says by itself what it is about.

   </details>

2. Gentle scissors look for four kinds of places. In which order?

   <details><summary>Answer</summary>

   Empty lines, ends of lines, ends of sentences, and gaps between words.

   </details>

3. Why should a function not be cut in the middle?

   <details><summary>Answer</summary>

   One half does not say what it is called, and the other half does not say what it does.

   </details>

## Sources

- The documentation of LangChain about text splitters; Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020.

## The same, written in another way

- [06-splitting-documents-v1](../06-splitting-documents-v1): by hand

---

Building with models. [All projects](../../index.md)
