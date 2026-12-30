# Answers from Documents

**Which day is the garbage collected? On Mondays, says the model, in a friendly voice. It has made that up. With the folder in front of it, it says Tuesday.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the right page, at the right moment](docs/images/and-only-then-answer.svg)

A language model talks nicely, but it does not know your documents. A search finds the right page, but it cannot talk. Together, they make a help desk that answers in its own words, and names its source.

Here, two small real models do that for a holiday home. You see how much the papers help, and also which mistakes remain, even if every quotation is genuine.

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
| **RAG** | retrieval-augmented generation: look it up first, and then answer |
| **retrieval** | finding the right pages |
| **generation** | writing the answer |
| **grounding** | everything that is said rests on a passage in the papers |
| **hallucination** | an invented answer that sounds sure |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to find a page among n | O(n) | O(n) | O(n) |
| Time to answer with p pieces of text | O(p) | O(p) | O(p) |
| Space | O(n) | O(n) | O(n) |

The answers really come from two small open models on a laptop, and are kept in the file answers.json. Larger models make fewer mistakes when reading, but the same kinds.

## The code

From [helper.py](helper.py):

```python
def without_papers(question: str) -> str:
    """Only asks the model. It has read a great deal, but never this folder."""
    return text(question, "You answer guests of our holiday home. Answer in one short sentence.", 60)
```

```python
def look_up(question: str, best: int = 2) -> list[str]:
    """The pages that are closest in meaning."""
    near = places([f"{k}: {v}" for k, v in HOUSE.items()]) @ places([question])[0]
    return [list(HOUSE)[i] for i in near.argsort()[::-1][:best]]
```

```python
def with_papers(question: str, best: int = 2) -> dict:
    """Puts the pages in front of the question. The model has to quote first, and only then to answer."""
    papers = "\n\n".join(f"[{k}] {HOUSE[k]}" for k in look_up(question, best))
    talk = [{"role": "system", "content": RULES}, {"role": "user", "content": f"Papers:\n{papers}\n\nQuestion: {question}"}]
    return json.loads(ask(talk, 160, FORM)["message"]["content"])
```

```python
def page_of(quote: str) -> str:
    """On which page does this quotation really stand? The program looks for itself, and does not rely on what the model says."""
    q = " ".join(quote.split()).strip(' "[].').lower()
    return next((k for k, v in HOUSE.items() if len(q) > 8 and q in v.lower()), "none")
```

```python
def checked(question: str, best: int = 2) -> dict:
    """What cannot be proven is not said. And the source is the page on which the quotation was found."""
    a = with_papers(question, best)
    a["source"] = page_of(a["quote"])
    return a if a["source"] != "none" and NO.lower() not in a["answer"].lower() else {"quote": "", "source": "none", "answer": NO}
```

```python
def right(answer: str, needed: list[str]) -> bool:
    return any(n in answer.lower() for n in needed)
```

```python
def silent(answer: str) -> bool:
    return NO.lower() in answer.lower()
```

| File | What is in it |
| --- | --- |
| [helper.py](helper.py) | A help desk that quotes its source: first look it up by meaning, and then let a language model do the talking. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows the guests of a holiday home to a help desk that can talk, and that quotes its source. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_helper.py](test_helper.py) | Tests of the help desk. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Asking the model without any papers | It answers all the same, and invents something |
| Believing the source that the model names | Look for the quotation yourself. The program is more reliable there. |
| Thinking that a genuine quotation proves the answer | The sentence may stand there, and still say something different |

## When to use it, and when not

- **Yes:** For questions about your own documents, in the words of the people who ask
- **No:** If a mistake would be dangerous. Then show the page, and let people read it themselves.

## Try it yourself

1. Why does the model have to quote first, and only then to answer?

   <details><summary>Answer</summary>

   So it has to look for a passage before it makes up its mind.

   </details>

2. The source named by the model was wrong, but the quotation was right. What does the program do?

   <details><summary>Answer</summary>

   It looks for the quotation on all pages, and names the page on which it stands.

   </details>

3. Where do bottles go, and what did the model say?

   <details><summary>Answer</summary>

   Into the green bin. It said the blue one, although it quoted a genuine sentence.

   </details>

## Sources

- Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Gao and others, *Enabling Large Language Models to Generate Text with Citations*, 2023.

## The same, written in another way

- [07-answers-from-documents-v1](../07-answers-from-documents-v1): by hand

---

Building with models. [All projects](../../index.md)
