# What Did This Answer Cost?

**Six questions to a library, twenty-four steps, and a receipt for each of them. One question is far more expensive than the others.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![one long page makes it expensive](docs/images/the-most-expensive-question.svg)

We wrote our first receipts in our own way, and nobody else could have read them. There is a common format for them, called OpenTelemetry. Programs in all languages write it, and many finished tools draw charts from it.

A help desk with real models searches, writes and checks, and leaves a receipt for every step. You find out who reads the most, which question was the most expensive one, and why you should not trust a check only because it says yes.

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
| **span** | one step, with its beginning, its end, and some notes |
| **trace** | all the steps that belong to one question |
| **attribute** | a note on a step, such as the number of pieces read |
| **exporter** | takes the finished steps to a tool with charts |
| **redaction** | blacking out private things before they are written down |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Extra time for each step | O(1) | O(1) | O(1), next to the model itself |
| Space for q questions with s steps | O(q · s) | O(q · s) | O(q · s), so often only a part of them is kept |
| Time to find all the steps of a question | O(s), with an index | O(n) | O(n), if you look through all of them |

The prices are an example. Your own computer costs nothing for each piece, but the words that are read and written cost time there, too.

## The code

From [desk.py](desk.py):

```python
class Desk:
    """A help desk that writes a receipt for every step."""

    def __init__(self) -> None:
        self.drawer = Drawer()
        provider = TracerProvider(resource=Resource.create({"service.name": "library-desk"}))
        provider.add_span_processor(SimpleSpanProcessor(self.drawer))
        self.tracer = provider.get_tracer("desk")

    def model(self, name: str, rules: str, question: str, most: int = 80) -> str:
        """One call of the model, with what it has read and written. The names of the fields are agreed upon all over the world."""
        with self.tracer.start_as_current_span(name) as s:
            a = ask([{"role": "system", "content": rules}, {"role": "user", "content": question}], most)
            s.set_attribute("gen_ai.request.model", WRITER)
            s.set_attribute("gen_ai.usage.input_tokens", a["read"])
            s.set_attribute("gen_ai.usage.output_tokens", a["wrote"])
            return a["message"]["content"].strip()

    def search(self, question: str, n: int) -> list[str]:
        with self.tracer.start_as_current_span("search") as s:
            near = places(list(PAGES.values())) @ places([question])[0]
            found = [list(PAGES)[i] for i in near.argsort()[::-1][:n]]
            s.set_attribute("pages", found)
            return found

    def answer(self, question: str, n: int = 2) -> str:
        with self.tracer.start_as_current_span("question") as s:
            s.set_attribute("text", without_numbers(question))
            papers = "\n".join(PAGES[p] for p in self.search(question, n))
            said = self.model(
                "write",
                f"Answer in one short sentence, and only with these papers. If they do not say it, say that you do not know.\n{papers}",
                question,
            )
            ok = self.model(
                "check", "Answer with yes or no only.", f"Papers:\n{papers}\n\nQuestion: {question}\nAnswer: {said}\nDo the papers say that?", 5
            )
            s.set_attribute("checked", ok.lower().startswith("yes"))
            return said
```

```python
def model(self, name: str, rules: str, question: str, most: int = 80) -> str:
    """One call of the model, with what it has read and written. The names of the fields are agreed upon all over the world."""
    with self.tracer.start_as_current_span(name) as s:
        a = ask([{"role": "system", "content": rules}, {"role": "user", "content": question}], most)
        s.set_attribute("gen_ai.request.model", WRITER)
        s.set_attribute("gen_ai.usage.input_tokens", a["read"])
        s.set_attribute("gen_ai.usage.output_tokens", a["wrote"])
        return a["message"]["content"].strip()
```

```python
def search(self, question: str, n: int) -> list[str]:
    with self.tracer.start_as_current_span("search") as s:
        near = places(list(PAGES.values())) @ places([question])[0]
        found = [list(PAGES)[i] for i in near.argsort()[::-1][:n]]
        s.set_attribute("pages", found)
        return found
```

```python
def answer(self, question: str, n: int = 2) -> str:
    with self.tracer.start_as_current_span("question") as s:
        s.set_attribute("text", without_numbers(question))
        papers = "\n".join(PAGES[p] for p in self.search(question, n))
        said = self.model(
            "write",
            f"Answer in one short sentence, and only with these papers. If they do not say it, say that you do not know.\n{papers}",
            question,
        )
        ok = self.model(
            "check", "Answer with yes or no only.", f"Papers:\n{papers}\n\nQuestion: {question}\nAnswer: {said}\nDo the papers say that?", 5
        )
        s.set_attribute("checked", ok.lower().startswith("yes"))
        return said
```

```python
class Drawer(SpanExporter):
    """Collects the finished steps. A real one would send them to a tool with charts."""

    def __init__(self) -> None:
        self.spans: list[ReadableSpan] = []

    def export(self, spans: Sequence[ReadableSpan]) -> SpanExportResult:
        self.spans += [s for s in spans]
        return SpanExportResult.SUCCESS
```

```python
def receipt(spans: list[ReadableSpan], number: int) -> list[ReadableSpan]:
    """All the steps that belong to one question. They share a number, even if they ran on different computers."""
    return [s for s in spans if s.context.trace_id == number]
```

```python
def by_step(spans: list[ReadableSpan]) -> dict[str, tuple[int, int, float]]:
    """For each kind of step: read, written, and what it cost."""
    out: dict[str, tuple[int, int, float]] = {}
    for s in spans:
        if "gen_ai.request.model" in s.attributes:
            r, w, c = out.get(s.name, (0, 0, 0.0))
            out[s.name] = (r + s.attributes["gen_ai.usage.input_tokens"], w + s.attributes["gen_ai.usage.output_tokens"], c + cents(s))
    return out
```

```python
def without_numbers(text: str) -> str:
    """A receipt must not give away anybody. Telephone numbers and addresses are blacked out before anything is written down."""
    return re.sub(r"\S+@\S+|\b\d[\d ]{6,}\d\b", "[hidden]", text)
```

| File | What is in it |
| --- | --- |
| [desk.py](desk.py) | What did this answer cost? The receipts in the common format that finished tools understand, for a help desk with real models. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows six questions through a help desk that writes a receipt for every step. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_desk.py](test_desk.py) | Tests of the receipts. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Inventing your own names for the fields | Use the agreed ones, and finished tools will understand them straight away |
| Writing down whole letters from customers | Receipts are read by many people. Black out what is private before it is written, not afterwards. |
| Believing a check that always says yes | Give it a few wrong answers now and then. If it still says yes, it is of no use. |

## When to use it, and when not

- **Yes:** For every assistant that takes more than one step before it answers
- **No:** For a small experiment on your own table, where you can simply print what happens

## Try it yourself

1. The question about the founder costs 0.109 cents, and the one about the opening hours 0.029. Why?

   <details><summary>Answer</summary>

   The search found the long page about the history, and it was read twice: for writing, and for checking.

   </details>

2. How do you know which steps belong to the same question?

   <details><summary>Answer</summary>

   They all have the same number, the one of the trace.

   </details>

3. The check confirmed all six answers. Is everything all right, then?

   <details><summary>Answer</summary>

   No. One of them only said that it depends. The check says yes too easily.

   </details>

## Sources

- The OpenTelemetry semantic conventions for generative AI; Sigelman and others, *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure*, 2010.

## The same, written in another way

- [06-tracing-and-cost-v1](../06-tracing-and-cost-v1): by hand

---

Running AI for real. [All projects](../../index.md)
