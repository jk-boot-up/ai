"""What did this answer cost? The receipts in the common format that finished tools understand, for a help desk with real models."""

import re
from collections.abc import Sequence

from model import WRITER, ask, places
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, SpanExporter, SpanExportResult

PAGES = {
    "opening": "The library is open from Tuesday to Saturday, from 10 to 18.",
    "loan": "Books can be kept for four weeks, and films for one week.",
    "fines": "A book that is late costs 20 cents a day.",
    "card": "A library card costs 12 euros a year, and is free for children.",
    "history": "The library was founded in 1902 by a teacher. "
    + "It began with three shelves in a school, moved to the town hall, burned down, and was built again by the citizens. " * 12,
}
QUESTIONS = [
    "When are you open?",
    "How long may I keep a film?",
    "What does it cost if my book is late?",
    "Is the card free for my daughter?",
    "Who founded the library, and what happened after that?",
    "My number is 0170 5551234. Can you call me when the book is there?",
]
READ, WRITE = 0.1, 0.5  # an example: thousandths of a cent for each piece


class Drawer(SpanExporter):
    """Collects the finished steps. A real one would send them to a tool with charts."""

    def __init__(self) -> None:
        self.spans: list[ReadableSpan] = []

    def export(self, spans: Sequence[ReadableSpan]) -> SpanExportResult:
        self.spans += [s for s in spans]
        return SpanExportResult.SUCCESS


def without_numbers(text: str) -> str:
    """A receipt must not give away anybody. Telephone numbers and addresses are blacked out before anything is written down."""
    return re.sub(r"\S+@\S+|\b\d[\d ]{6,}\d\b", "[hidden]", text)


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


def cents(s: ReadableSpan) -> float:
    a = s.attributes
    return (a.get("gen_ai.usage.input_tokens", 0) * READ + a.get("gen_ai.usage.output_tokens", 0) * WRITE) / 1000


def receipt(spans: list[ReadableSpan], number: int) -> list[ReadableSpan]:
    """All the steps that belong to one question. They share a number, even if they ran on different computers."""
    return [s for s in spans if s.context.trace_id == number]


def by_step(spans: list[ReadableSpan]) -> dict[str, tuple[int, int, float]]:
    """For each kind of step: read, written, and what it cost."""
    out: dict[str, tuple[int, int, float]] = {}
    for s in spans:
        if "gen_ai.request.model" in s.attributes:
            r, w, c = out.get(s.name, (0, 0, 0.0))
            out[s.name] = (r + s.attributes["gen_ai.usage.input_tokens"], w + s.attributes["gen_ai.usage.output_tokens"], c + cents(s))
    return out


def questions(spans: list[ReadableSpan]) -> list[tuple[float, str, ReadableSpan]]:
    """The questions with their price, the most expensive one first."""
    return sorted(
        ((sum(map(cents, receipt(spans, s.context.trace_id))), s.attributes["text"], s) for s in spans if s.name == "question"), key=lambda q: -q[0]
    )
