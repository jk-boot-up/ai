"""An agent that finds papers, reads them, compares what they say, and writes a report in which every sentence has a source."""

import json
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from model import ask, places

LIBRARY = json.loads((Path(__file__).parent / "library.json").read_text())
TOPIC = "the lighthouse at Cape Morrow"
ASPECTS = {  # what we want to know, and what an answer looks like
    "height": ("How tall is the lighthouse, in metres?", r"\d+ metres"),
    "year": ("In which year was the lighthouse finished or built?", r"1[89]\d\d"),
    "builder": ("Who built the lighthouse? Give the name.", r"[A-Z][a-z]+ [A-Z][a-z]+"),
    "lamp": ("Does the lamp still shine, or was it switched off?", r"switched off|still|every night"),
}
TRUST = {"measured on the spot": 3, "original": 2, "retold": 1}


@dataclass
class Note:
    """What one paper says about one question, with the sentence that proves it."""

    aspect: str
    value: str
    sentence: str
    source: int


@dataclass
class Finding:
    aspect: str
    best: str
    notes: list[Note]
    against: list[Note] = field(default_factory=list)


def find(question: str, n: int = 4) -> list[int]:
    """The papers whose meaning is nearest to the question."""
    near = places([f"{p['title']}. {p['text']}" for p in LIBRARY]) @ places([f"{TOPIC}: {question}"])[0]
    return [int(i) for i in near.argsort()[::-1][:n]]


def lines(i: int) -> list[str]:
    return re.split(r"(?<=[.!]) ", LIBRARY[i]["text"])


def read(aspect: str, i: int) -> Note | None:
    """Reads one paper with one question in mind. The model only points to a sentence, and so it cannot change a single word of it."""
    question, looks_like = ASPECTS[aspect]
    numbered = "\n".join(f"{k}: {s}" for k, s in enumerate(lines(i), 1))
    form = {"type": "object", "properties": {"line": {"enum": list(range(len(lines(i)) + 1))}}, "required": ["line"]}
    rules = "Which line of the paper answers the question? Give the number of the line. If no line answers it, give 0."
    talk = [{"role": "system", "content": rules}, {"role": "user", "content": f"Paper:\n{numbered}\n\nQuestion: {question}"}]
    try:
        k = int(json.loads(ask(talk, 20, form)["message"]["content"])["line"])
    except json.JSONDecodeError, TypeError, KeyError:
        return None
    value = re.search(looks_like, lines(i)[k - 1].replace("Cape Morrow", "")) if k else None
    if not value:  # it has pointed to something that is not an answer at all
        return None
    return Note(aspect, {"still": "still shines", "every night": "still shines"}.get(value.group(), value.group()), lines(i)[k - 1], i)


def compare(notes: list[Note]) -> Finding:
    """Papers may contradict each other. What counts is who was there: measured on the spot before original, original before retold, and then the newer one."""
    groups = defaultdict(list)
    for n in notes:
        groups[n.value].append(n)
    best = max(groups, key=lambda v: max((TRUST[LIBRARY[n.source]["kind"]], LIBRARY[n.source]["year"]) for n in groups[v]))
    return Finding(notes[0].aspect, best, groups[best], [n for v, g in groups.items() if v != best for n in g])


def research(n: int = 4) -> tuple[dict[str, Finding], dict[str, int]]:
    """For each question: find, read, compare. Also counts what was done for it."""
    out, did = {}, {"papers read": 0, "notes": 0}
    for aspect, (question, _) in ASPECTS.items():
        notes = []
        for i in find(question, n):
            did["papers read"] += 1
            if note := read(aspect, i):
                notes.append(note)
        did["notes"] += len(notes)
        if notes:
            out[aspect] = compare(notes)
    return out, did


def write(findings: dict[str, Finding]) -> str:
    """The model writes the report. It only gets the results, each with the number of its source."""
    facts = "\n".join(f"- {f.aspect}: {f.best} [{f.notes[0].source + 1}]" for f in findings.values())
    rules = """Write a report about a lighthouse, one short sentence for each fact, in full sentences.
Put the number of the source in square brackets at the end of each sentence, as given. Add nothing of your own."""
    return ask([{"role": "system", "content": rules}, {"role": "user", "content": f"Facts about {TOPIC}:\n{facts}"}], 200)["message"][
        "content"
    ].strip()


def sentences(report: str) -> list[str]:
    return [s.strip() for s in re.findall(r"[^.\[\]\n]+(?:\[\d+\])?\.?(?:\s*\[\d+\])?", report) if len(s.strip()) > 8]


def check(report: str) -> list[tuple[str, str]]:
    """Does each sentence have a source, and do its numbers and names really stand there?"""
    out = []
    for s in sentences(report):
        m = re.search(r"\[(\d+)\]", s)
        if not m or not 1 <= int(m.group(1)) <= len(LIBRARY):
            out.append((s, "no source"))
            continue
        text = LIBRARY[int(m.group(1)) - 1]["text"]
        facts = re.findall(r"\d[\d,]*|(?<=\s)[A-Z][a-z]+", re.sub(r"\[\d+\]", "", s))
        missing = [f for f in facts if f not in text]
        out.append((s, f"not in the source: {', '.join(missing)}" if missing else "proved"))
    return out


def without_research() -> str:
    """The same question, but without a library."""
    return ask([{"role": "user", "content": f"Write three short sentences about {TOPIC}: how tall is it, when was it built, and by whom?"}], 120)[
        "message"
    ]["content"].strip()
