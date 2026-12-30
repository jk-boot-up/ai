"""An assistant that remembers last week: a short memory for the conversation, and a long one in a file."""

import json
import re
from pathlib import Path

PATTERNS = [  # what is worth remembering, and under which heading
    (r"my name is (\w+)", "name"),
    (r"i live in (\w+)", "town"),
    (r"i (?:now )?moved to (\w+)", "town"),
    (r"my (?:dog|cat) is called (\w+)", "pet"),
    (r"i am allergic to (\w+)", "allergy"),
    (r"my favourite colour is (\w+)", "colour"),
    (r"i work as an? (\w+)", "work"),
]
ASKS = {
    "name": ["name", "who am i"],
    "town": ["town", "where do i live", "weather"],
    "pet": ["pet", "dog", "cat"],
    "allergy": ["eat", "cook", "allergic", "cake"],
    "colour": ["colour"],
    "work": ["work", "job"],
}
SAY = {
    "name": "You are {}.",
    "town": "You live in {}.",
    "pet": "Your pet is called {}.",
    "allergy": "Careful, you cannot have {}.",
    "colour": "You like {}.",
    "work": "You work as a {}.",
}


class ShortMemory:
    """Only knows the last few sentences. Whoever is talked to for a long time forgets the beginning."""

    def __init__(self, room: int = 4) -> None:
        self.room, self.said = room, []

    def hear(self, sentence: str) -> None:
        self.said = [*self.said, sentence][-self.room :]

    def knows(self, topic: str) -> str | None:
        return next((v for s in reversed(self.said) for t, v in notice(s) if t == topic), None)


def notice(sentence: str) -> list[tuple[str, str]]:
    """Picks out what is worth remembering. Most sentences contain nothing of the kind."""
    return [(topic, m[1]) for p, topic in PATTERNS if (m := re.search(p, sentence, re.I))]


class Diary:
    """The long memory: a file with one entry for each topic. New things replace old ones, but the old ones are not lost."""

    def __init__(self, file: Path) -> None:
        self.file = file
        self.facts: dict[str, list[dict]] = json.loads(file.read_text()) if file.exists() else {}

    def write(self, topic: str, value: str, day: str) -> None:
        entries = self.facts.setdefault(topic, [])
        if not entries or entries[-1]["value"] != value:
            entries.append({"value": value, "day": day})
        self.file.write_text(json.dumps(self.facts))

    def knows(self, topic: str) -> str | None:
        return self.facts[topic][-1]["value"] if self.facts.get(topic) else None

    def forget(self, topic: str) -> None:
        """If somebody wants it to be forgotten, it has to be gone completely, and from the file as well."""
        self.facts.pop(topic, None)
        self.file.write_text(json.dumps(self.facts))


class Assistant:
    """Listens, writes down what is important, and looks it up when it is needed."""

    def __init__(self, diary: Diary | None = None, room: int = 4) -> None:
        self.short, self.diary = ShortMemory(room), diary

    def hear(self, sentence: str, day: str = "Monday") -> None:
        self.short.hear(sentence)
        if self.diary:
            for topic, value in notice(sentence):
                self.diary.write(topic, value, day)

    def answer(self, question: str) -> str:
        topic = next((t for t, words in ASKS.items() if any(w in question.lower() for w in words)), None)
        value = topic and (self.short.knows(topic) or (self.diary and self.diary.knows(topic)))
        return SAY[topic].format(value) if value else "I do not know that."


MONDAY = [
    "Hello, my name is Nora.",
    "I am allergic to nuts.",
    "I live in Bergen.",
    "It was raining all day.",
    "My dog is called Milo.",
    "He ate my slipper.",
    "The train was late again.",
    "I have a lot to do.",
    "My favourite colour is green.",
    "Good night, see you soon.",
]
QUESTIONS = [
    ("What is my name?", "Nora"),
    ("What cake can I eat?", "nuts"),
    ("Where do I live?", "Bergen"),
    ("What is my dog called?", "Milo"),
    ("Which colour do I like?", "green"),
]


def score(a: Assistant) -> int:
    return sum(w in a.answer(q) for q, w in QUESTIONS)
