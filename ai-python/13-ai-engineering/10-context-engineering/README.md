# Context Engineering

**A model can only work with what lies on its desk. If something is missing, it guesses. And if something wrong lies there, it believes that.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![do not warn, but take it away](docs/images/one-wrong-card.svg)

Whatever a model gets to read before it answers is called its context: rules, papers, the conversation so far. Everything else, it does not know. So the art is to put the right things there, and nothing else.

Here, you ask a small real model for rooms in a large office, with an empty, an overloaded and a tidy desk. Then a single outdated card ruins everything. And a forgotten allergy shows why a long conversation needs good notes.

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
| **context** | everything the model gets to read before it answers |
| **context window** | how much fits onto the desk at most |
| **context rot** | old or wrong papers lead the model astray |
| **compaction** | making short notes out of a long conversation |
| **distractor** | something that looks as if it fits, but does not |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a question with p pieces on the desk | O(p) | O(p) | O(p²), for very long texts |
| Cost of a chat with n messages | O(n), with notes | O(n²), if everything is sent along | O(n²) |
| Space | O(p) | O(p) | O(p) |

The answers really come from two small open models on a laptop, and are kept in the file answers.json. Larger models get along better with a contradiction, but the same advice holds for them.

## The code

From [desk.py](desk.py):

```python
def card(i: int, old: bool = False) -> str:
    """What is known about one person. An old card has a different room on it."""
    room = 100 + (i * 37 + 11) % 97 + (200 if old else 0)
    note = "They are friendly and like to help." if not old else "This card is from last year."
    return f"{PEOPLE[i]} looks after {WORK[i]}. Room {room}. {note}"
```

```python
def ask_for(i: int, papers: list[str], warning: str = "") -> tuple[str, int]:
    """Asks for a room, and says how much had to be read for it."""
    talk = [
        {"role": "system", "content": f"Answer only with the number of the room.{warning}"},
        {"role": "user", "content": "Papers:\n" + "\n".join(papers) + f"\n\nIn which room do I find the person who looks after {WORK[i]}?"},
    ]
    a = ask(talk, 12)
    return a["message"]["content"], a["read"]
```

```python
def nearest(i: int, papers: list[str], n: int) -> list[str]:
    """Only the papers that are closest to the question."""
    near = places(papers) @ places([f"the person who looks after {WORK[i]}"])[0]
    return [papers[k] for k in near.argsort()[::-1][:n]]
```

```python
def exam(way, asked: range = range(0, 24, 2), warning: str = "") -> tuple[int, float]:
    """How many rooms are right, and how much is read for one question on average?"""
    got = [ask_for(i, way(i), warning) for i in asked]
    return sum(room(i) in a for i, (a, _) in zip(asked, got, strict=True)), sum(n for _, n in got) / len(got)
```

```python
def whole() -> dict:
    return ask([{"role": "system", "content": BAKER}, *lines(CHAT), {"role": "user", "content": LAST}], 60)
```

```python
def only_the_end(n: int = 2) -> dict:
    """Cuts off the beginning of the conversation."""
    return ask([{"role": "system", "content": BAKER}, *lines(CHAT[-n:]), {"role": "user", "content": LAST}], 60)
```

```python
def notes(form: dict | None = FIELDS) -> str:
    """Has the model write down what matters for the order: freely, or in fixed fields, so that nothing important is forgotten."""
    said = "\n".join(f"Customer: {q}\nBaker: {a}" for q, a in CHAT)
    return text(f"{said}\n\nWrite down in one short line what the baker has to know to make this cake.", "", 60, form)
```

```python
def with_notes(n: int = 2) -> dict:
    """The end of the conversation, and the notes about everything before."""
    return ask(
        [{"role": "system", "content": f"{BAKER} Notes about this customer: {notes()}"}, *lines(CHAT[-n:]), {"role": "user", "content": LAST}], 60
    )
```

| File | What is in it |
| --- | --- |
| [desk.py](desk.py) | What to put in front of the model, and what to leave out: a desk with one page, or with a mountain of paper. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows a question to a desk that is first empty, then overloaded, and at last tidy. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_desk.py](test_desk.py) | Tests of the desk. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Putting everything there, just to be on the safe side | You pay for every word, each time, and with very long texts, details get lost |
| Leaving outdated papers in the folder | One old card was enough to make every answer wrong |
| Relying on a warning | Asking the model to ignore something hardly helped. Take it away yourself. |

## When to use it, and when not

- **Yes:** Every time you ask a model anything
- **No:** Nothing speaks against it. But first measure whether something is really missing or in the way.

## Try it yourself

1. The full desk has 558 pieces, and the tidy one 110. How much is saved with 1,000 questions?

   <details><summary>Answer</summary>

   448,000 pieces.

   </details>

2. Why did the model suggest hazelnuts to a family with an allergy?

   <details><summary>Answer</summary>

   The allergy was mentioned at the beginning, and that had been cut off.

   </details>

3. Why do notes with fixed fields work better than free ones?

   <details><summary>Answer</summary>

   The field asks for what must not be in it. In the free notes, the model only wrote that there was something about diet.

   </details>

## Sources

- Liu and others, *Lost in the Middle: How Language Models Use Long Contexts*, 2023; Shi and others, *Large Language Models Can Be Easily Distracted by Irrelevant Context*, 2023.

---

Building with models. [All projects](../../index.md)
