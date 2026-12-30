# Agent Memory

**The guest once mentioned that coriander tastes like soap. A week later, the assistant still knows it, although nobody asks for coriander.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![found, without a single common word](docs/images/one-week-later.svg)

Our diary by hand only understood fixed sentences. Real people talk differently: they grumble, tell stories, and mention the important things in passing.

Now a real model decides what is worth keeping, a small database keeps it, and a search by meaning finds it again. Along the way, you learn why the original words of the guest are better than a nice summary.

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
| **memory extraction** | deciding what is worth remembering |
| **vector memory** | notes with a place on the map of meanings |
| **recall** | finding the right note for a question |
| **consolidation** | clearing out what is no longer true |
| **namespace** | a drawer for each person or each topic |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to keep a sentence | O(1) and a call of the model | O(1) | O(1) |
| Time to find something among n notes | O(n) | O(n) | O(n), or less with an index |
| Space | O(n) | O(n) | O(n) |

The answers really come from two small open models on a laptop, and are kept in the file answers.json.

## The code

From [memory.py](memory.py):

```python
def take_note(sentence: str) -> tuple[str, str] | None:
    """Has the model choose a drawer. The words of the guest stay as they are, and what belongs to nothing is not kept."""
    rules = "You keep a file about a guest. Which topic does a sentence belong to?\n" + "\n".join(f"{k}: {v}" for k, v in TOPICS.items())
    topic = json.loads(text(f'The guest says: "{sentence}"', rules, 20, FORM))["topic"]
    return None if topic == "nothing" else (topic, sentence)
```

```python
class Memory:
    """Notes with their places on the map of meanings, in a small database that survives a restart."""

    def __init__(self, file: Path | str) -> None:
        self.db = sqlite3.connect(file)
        self.db.execute("create table if not exists notes (id integer primary key, day text, topic text, note text, place blob)")

    def add(self, topic: str, note: str, day: str) -> list[str]:
        """Writes a note into its drawer. Returns the notes that are no longer true because of it."""
        old = self.db.execute("select note from notes where topic = ?", (topic,)).fetchall() if topic in ONLY_ONE else []
        if old:
            self.db.execute("delete from notes where topic = ?", (topic,))
        self.db.execute("insert into notes (day, topic, note, place) values (?, ?, ?, ?)", (day, topic, note, places([note])[0].tobytes()))
        self.db.commit()
        return [n for (n,) in old]

    def hear(self, sentence: str, day: str) -> list[str]:
        """Listens to a sentence, and keeps it if it is worth it."""
        note = take_note(sentence)
        return self.add(*note, day) if note else []

    def all(self) -> list[tuple[str, str]]:
        return self.db.execute("select topic, note from notes order by id").fetchall()

    def search(self, question: str, n: int = 3) -> list[tuple[float, int, str]]:
        """The notes that fit the question best."""
        rows = self.db.execute("select id, note, place from notes order by id").fetchall()
        if not rows:
            return []
        near = np.array([np.frombuffer(p) for _, _, p in rows]) @ places([question])[0]
        return [(float(near[i]), rows[i][0], rows[i][1]) for i in near.argsort(kind="stable")[::-1][:n]]
```

```python
def add(self, topic: str, note: str, day: str) -> list[str]:
    """Writes a note into its drawer. Returns the notes that are no longer true because of it."""
    old = self.db.execute("select note from notes where topic = ?", (topic,)).fetchall() if topic in ONLY_ONE else []
    if old:
        self.db.execute("delete from notes where topic = ?", (topic,))
    self.db.execute("insert into notes (day, topic, note, place) values (?, ?, ?, ?)", (day, topic, note, places([note])[0].tobytes()))
    self.db.commit()
    return [n for (n,) in old]
```

```python
def hear(self, sentence: str, day: str) -> list[str]:
    """Listens to a sentence, and keeps it if it is worth it."""
    note = take_note(sentence)
    return self.add(*note, day) if note else []
```

```python
def search(self, question: str, n: int = 3) -> list[tuple[float, int, str]]:
    """The notes that fit the question best."""
    rows = self.db.execute("select id, note, place from notes order by id").fetchall()
    if not rows:
        return []
    near = np.array([np.frombuffer(p) for _, _, p in rows]) @ places([question])[0]
    return [(float(near[i]), rows[i][0], rows[i][1]) for i in near.argsort(kind="stable")[::-1][:n]]
```

```python
def answer(question: str, notes: list[str]) -> str:
    papers = "\n".join(notes) or "nothing"
    return text(
        f"What the guest has told you:\n{papers}\n\nQuestion: {question}",
        "Answer in one short sentence. Use only the notes. If they do not say it, answer: I do not know.",
        50,
    )
```

```python
def score(memory: Memory, n: int = 3) -> int:
    got = [(answer(q, [t for _, _, t in memory.search(q, n)]).lower(), want) for q, want in QUESTIONS]
    return sum(any(w in a.split("i do not know")[0] for w in want) for a, want in got)
```

| File | What is in it |
| --- | --- |
| [memory.py](memory.py) | An assistant that remembers last week: a real model writes the notes, a database keeps them, and a search by meaning finds them again. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows a guest who comes back after a week. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_memory.py](test_memory.py) | Tests of the memory. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the model rewrite the notes | A small model adds things, and draws conclusions of its own. Keep the original words. |
| Asking whether something is important | Everything seems important to it. Ask for the drawer, and make one of them nothing. |
| Mixing up different people | Each guest needs a memory of their own. Nothing is more embarrassing than an allergy that belongs to somebody else. |

## When to use it, and when not

- **Yes:** For assistants that meet the same person again and again, and are allowed to remember
- **No:** Without asking. People have to know what is written down about them, and be able to delete it.

## Try it yourself

1. Which word in the question about the herb also occurs in the note?

   <details><summary>Answer</summary>

   None that matters. The search has to understand that coriander is a herb.

   </details>

2. Why does the drawer called home replace the old note, and the one called family does not?

   <details><summary>Answer</summary>

   You usually have one home, but there can be several people and pets in a family.

   </details>

3. Tiredness was put under health. What harm can it do?

   <details><summary>Answer</summary>

   In a week, the assistant might still believe that the guest is tired.

   </details>

## Sources

- Packer and others, *MemGPT: Towards LLMs as Operating Systems*, 2023; Chhikara and others, *Mem0*, 2025.

## The same, written in another way

- [03-agent-memory-v1](../03-agent-memory-v1): by hand

---

Agents. [All projects](../../index.md)
