# Agent Memory

**On Monday, you tell your assistant about your allergy. A week later, it suggests a nut cake. Unless it has kept a diary.**

![the talker forgets, but the diary does not](docs/images/one-week-later.svg)

A language model remembers nothing. What it seems to know from the conversation is only sent along each time. If the conversation gets too long, or you come back a week later, everything is gone.

Here, you give an assistant two kinds of memory: a short one for the conversation, and a diary in a file. It writes down only what matters, it replaces what has changed, and it can really forget.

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
| **short-term memory** | the last few sentences of the conversation |
| **long-term memory** | notes in a file that are still there next week |
| **extraction** | picking out of a conversation what is worth remembering |
| **update** | something new replaces something old |
| **right to be forgotten** | whoever wants something deleted has a right to it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to hear a sentence, with p patterns | O(p) | O(p) | O(p) |
| Time to look something up | O(1) | O(1) | O(1) |
| Space for n sentences with f facts | O(f) | O(f) | O(f), and not O(n) |

## The code

From [diary.py](diary.py):

```python
class ShortMemory:
    """Only knows the last few sentences. Whoever is talked to for a long time forgets the beginning."""

    def __init__(self, room: int = 4) -> None:
        self.room, self.said = room, []

    def hear(self, sentence: str) -> None:
        self.said = [*self.said, sentence][-self.room :]

    def knows(self, topic: str) -> str | None:
        return next((v for s in reversed(self.said) for t, v in notice(s) if t == topic), None)
```

```python
def notice(sentence: str) -> list[tuple[str, str]]:
    """Picks out what is worth remembering. Most sentences contain nothing of the kind."""
    return [(topic, m[1]) for p, topic in PATTERNS if (m := re.search(p, sentence, re.I))]
```

```python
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
```

```python
def write(self, topic: str, value: str, day: str) -> None:
    entries = self.facts.setdefault(topic, [])
    if not entries or entries[-1]["value"] != value:
        entries.append({"value": value, "day": day})
    self.file.write_text(json.dumps(self.facts))
```

```python
def knows(self, topic: str) -> str | None:
    return next((v for s in reversed(self.said) for t, v in notice(s) if t == topic), None)
```

```python
def forget(self, topic: str) -> None:
    """If somebody wants it to be forgotten, it has to be gone completely, and from the file as well."""
    self.facts.pop(topic, None)
    self.file.write_text(json.dumps(self.facts))
```

```python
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
```

```python
def score(a: Assistant) -> int:
    return sum(w in a.answer(q) for q, w in QUESTIONS)
```

| File | What is in it |
| --- | --- |
| [diary.py](diary.py) | An assistant that remembers last week: a short memory for the conversation, and a long one in a file. |
| [demo.py](demo.py) | Follows an assistant through a conversation on Monday, and the same assistant one week later. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_diary.py](test_diary.py) | Tests of the diary. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Keeping everything | Then the important things drown in the weather. Write down what will still matter in a month. |
| Adding, but never replacing | Then it says Bergen and Porto, and the assistant picks one by chance |
| Only marking something as deleted | If somebody wants it to be gone, it also has to disappear from the file |

## When to use it, and when not

- **Yes:** For assistants that meet the same people again: in a practice, at school, at home
- **No:** For things that people would not want to see written down. If in doubt, ask them first.

## Try it yourself

1. The short memory keeps four sentences. Why does it still know the favourite colour in the evening?

   <details><summary>Answer</summary>

   That was the last sentence but one.

   </details>

2. How many notes are made of ten sentences?

   <details><summary>Answer</summary>

   Five. The other five were about rain, trains and slippers.

   </details>

3. Why is the old town kept in the diary?

   <details><summary>Answer</summary>

   So that it is clear when something changed, and a mistake can be corrected.

   </details>

## Sources

- Park and others, *Generative Agents: Interactive Simulacra of Human Behavior*, 2023; Packer and others, *MemGPT*, 2023.

## The same, written in another way

- [03-agent-memory-v2](../03-agent-memory-v2): with the usual library

---

Agents. [All projects](../../index.md)
