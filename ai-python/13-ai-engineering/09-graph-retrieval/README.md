# Graph Retrieval

**Who is the boss of the person who repaired the lift? No note says that. But three notes together do, if you follow the thread from one to the next.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![each note leads on to the next one](docs/images/walk-along-the-threads.svg)

A normal search looks for texts that sound like the question. But some answers are spread over several notes, and the decisive one does not sound like the question at all.

Here, you tie a net out of short notes: whoever occurs in two of them is a knot. Then you walk along the threads, step by step, until all the necessary notes are on the desk of a small real model.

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
| **graph** | knots, and threads between them |
| **entity** | a person, a company, a place: whatever becomes a knot |
| **multi-hop question** | a question that needs several steps from note to note |
| **traversal** | walking along the threads |
| **chain of thought** | writing down the way before answering |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to tie the net from n notes | O(n) | O(n) | O(n) |
| Time to walk s steps, with b threads at each knot | O(s) | O(bˢ) | O(n), if everything is connected |
| Space | O(n) | O(n) | O(n) |

The answers really come from two small open models on a laptop, and are kept in the file answers.json. The names are found by a simple rule here, two words with capital letters. In real texts, a language model often does that.

## The code

From [net.py](net.py):

```python
def answer(question: str, notes: list[str]) -> str:
    """The language model gets the notes that were found, and nothing else. It has to write down the way first, and then the name."""
    papers = "\n".join(notes)
    rules = "Use only the notes. First write down the way from note to note, and then answer with a single name."
    a = text(f"Notes:\n{papers}\n\nQuestion: {question}", rules, 150, FORM)
    return json.loads(a)["answer"] if a.endswith("}") else ""
```

```python
def nearest(question: str, n: int = 3) -> list[str]:
    """The usual way: the notes that sound most like the question."""
    near = places(NOTES) @ places([question])[0]
    return [NOTES[i] for i in near.argsort()[::-1][:n]]
```

```python
def names(note: str) -> set[str]:
    """Names are two words in a row that begin with a capital letter."""
    return set(re.findall(r"[A-Z][a-z]+ [A-Z][a-z]+", note.replace("The ", "the ")))
```

```python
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
```

```python
def walk(self, start: set[str], steps: int = 3) -> list[str]:
    """Begins with the names in the question, reads their notes, finds new names in them, and goes on from there."""
    known, new, read = set(start), set(start), []
    for _ in range(steps):
        fresh = [i for name in sorted(new) for i in self.where.get(name, []) if i not in read]
        read += dict.fromkeys(fresh)
        new = {n for i in fresh for n in names(self.notes[i])} - known
        known |= new
    return [self.notes[i] for i in read]
```

```python
def along_the_threads(question: str, steps: int = 4) -> list[str]:
    return NET.walk(names(question), steps)
```

```python
def score(way, k: int) -> int:
    """How many questions with k + 1 steps are answered correctly?"""
    return sum(end.lower() in answer(q, way(q)).lower() for q, end in QUESTIONS[k])
```

```python
def complete(way, k: int) -> int:
    """For how many of them were all the necessary notes found?"""
    return sum(set(NOTES[start : start + k + 1]) <= set(way(q)) for (q, _), (_, start) in zip(QUESTIONS[k], WORK, strict=True))
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [net.py](net.py) | Questions that need several documents: short notes become a net, and the search walks along its threads. |
| [demo.py](demo.py) | Follows a question that no single note can answer. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_net.py](test_net.py) | Tests of the net. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Walking too far | After a few steps, half the net lies on the desk. Stop as early as possible. |
| Two names for the same person | If one note says O. Winter, and another one Olga Winter, the thread breaks there |
| Letting the model answer at once | With several steps, let it write down the way first |

## When to use it, and when not

- **Yes:** If answers are spread over many documents: people, companies, contracts, investigations
- **No:** If nearly every question can be answered from a single passage. Then the net is only extra work.

## Try it yourself

1. How many notes are needed for the town in which the boss lives?

   <details><summary>Answer</summary>

   Four: who did it, for which company, who the boss is, and where that person lives.

   </details>

2. Why does the usual search miss the note about the company?

   <details><summary>Answer</summary>

   It says nothing about lifts being repaired or about the house, so it does not sound like the question.

   </details>

3. What happens if you walk only two steps for a question that needs three?

   <details><summary>Answer</summary>

   The last note is missing, and the model has to guess.

   </details>

## Sources

- Yang and others, *HotpotQA*, 2018; Edge and others, *From Local to Global: A Graph RAG Approach*, 2024; Wei and others, *Chain-of-Thought Prompting*, 2022.

---

Building with models. [All projects](../../index.md)
