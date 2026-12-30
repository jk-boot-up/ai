"""Questions that need several documents: short notes become a net, and the search walks along its threads."""

import json
import re

from model import places, text

NOTES = [
    "Olga Winter repaired the lift in the Rose House.",
    "Olga Winter works for the company Swift Lifts.",
    "The boss of Swift Lifts is Ivan Reed.",
    "Ivan Reed lives in Bergen.",
    "Marta Klein painted the staircase in the Oak House.",
    "Marta Klein works for the company Bright Walls.",
    "The boss of Bright Walls is Paula Stone.",
    "Paula Stone lives in Porto.",
    "Tom Baker replaced the windows in the Hill House.",
    "Tom Baker works for the company Clear View.",
    "The boss of Clear View is Yusuf Hart.",
    "Yusuf Hart lives in Lyon.",
    "Nina Frost planted the hedge at the Lake House.",
    "Nina Frost works for the company Green Thumb.",
    "The boss of Green Thumb is Bruno Lang.",
    "Bruno Lang lives in Turin.",
]
WORK = [
    ("repaired the lift in the Rose House", 0),
    ("painted the staircase in the Oak House", 4),
    ("replaced the windows in the Hill House", 8),
    ("planted the hedge at the Lake House", 12),
]
ENDS = [
    ("Olga", "Swift Lifts", "Ivan", "Bergen"),
    ("Marta", "Bright Walls", "Paula", "Porto"),
    ("Tom", "Clear View", "Yusuf", "Lyon"),
    ("Nina", "Green Thumb", "Bruno", "Turin"),
]
ASK = [
    "Who {}?",
    "For which company does the person work who {}?",
    "Who is the boss of the person who {}?",
    "In which town does the boss of the person live who {}?",
]
QUESTIONS = [[(form.format(work), ends[k]) for (work, _), ends in zip(WORK, ENDS, strict=True)] for k, form in enumerate(ASK)]


FORM = {"type": "object", "properties": {"way": {"type": "string"}, "answer": {"type": "string"}}, "required": ["way", "answer"]}


def answer(question: str, notes: list[str]) -> str:
    """The language model gets the notes that were found, and nothing else. It has to write down the way first, and then the name."""
    papers = "\n".join(notes)
    rules = "Use only the notes. First write down the way from note to note, and then answer with a single name."
    a = text(f"Notes:\n{papers}\n\nQuestion: {question}", rules, 150, FORM)
    return json.loads(a)["answer"] if a.endswith("}") else ""


def nearest(question: str, n: int = 3) -> list[str]:
    """The usual way: the notes that sound most like the question."""
    near = places(NOTES) @ places([question])[0]
    return [NOTES[i] for i in near.argsort()[::-1][:n]]


def names(note: str) -> set[str]:
    """Names are two words in a row that begin with a capital letter."""
    return set(re.findall(r"[A-Z][a-z]+ [A-Z][a-z]+", note.replace("The ", "the ")))


class Net:
    """Remembers for each name in which notes it occurs. Two notes with the same name are neighbours."""

    def __init__(self, notes: list[str]) -> None:
        self.notes, self.where = notes, {}
        for i, n in enumerate(notes):
            for name in names(n):
                self.where.setdefault(name, []).append(i)

    def walk(self, start: set[str], steps: int = 3) -> list[str]:
        """Begins with the names in the question, reads their notes, finds new names in them, and goes on from there."""
        known, new, read = set(start), set(start), []
        for _ in range(steps):
            fresh = [i for name in sorted(new) for i in self.where.get(name, []) if i not in read]
            read += dict.fromkeys(fresh)
            new = {n for i in fresh for n in names(self.notes[i])} - known
            known |= new
        return [self.notes[i] for i in read]


NET = Net(NOTES)


def along_the_threads(question: str, steps: int = 4) -> list[str]:
    return NET.walk(names(question), steps)


def score(way, k: int) -> int:
    """How many questions with k + 1 steps are answered correctly?"""
    return sum(end.lower() in answer(q, way(q)).lower() for q, end in QUESTIONS[k])


def complete(way, k: int) -> int:
    """For how many of them were all the necessary notes found?"""
    return sum(set(NOTES[start : start + k + 1]) <= set(way(q)) for (q, _), (_, start) in zip(QUESTIONS[k], WORK, strict=True))
