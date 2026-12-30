# An Agent That Does Research

**One paper says forty-one metres, and another one fifty-two. Who is right? And who notices that the report contains a year that nobody ever wrote?**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![do not count votes, ask who was there](docs/images/compare.svg)

Our help desk knew one place where everything stands. But in real life, papers contradict each other. A travel guide retells something, a hiker has heard something, and an office has measured it.

The agent searches a small library for a lighthouse. It reads each paper with one question in mind, compares what they say, and writes a report in which every sentence has a source. In the end, a simple program checks the report, and finds a mistake that the model had smuggled in.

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
| **source** | the paper in which something stands |
| **primary source** | somebody who was there, or who has measured it |
| **contradiction** | two papers that cannot both be right |
| **citation** | the number of the source, after each sentence |
| **fact check** | looking up whether it really stands there |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Readings for q questions with n papers each | O(q · n) | O(q · n) | O(q · n) |
| Time to compare k notes | O(k) | O(k) | O(k) |
| Space for the notes | O(q · n) | O(q · n) | O(q · n) |

The lighthouse is invented, and so are all the papers. That is why the model cannot know anything about it beforehand, and we can check every answer.

## The code

From [seeker.py](seeker.py):

```python
def find(question: str, n: int = 4) -> list[int]:
    """The papers whose meaning is nearest to the question."""
    near = places([f"{p['title']}. {p['text']}" for p in LIBRARY]) @ places([f"{TOPIC}: {question}"])[0]
    return [int(i) for i in near.argsort()[::-1][:n]]
```

```python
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
```

```python
def compare(notes: list[Note]) -> Finding:
    """Papers may contradict each other. What counts is who was there: measured on the spot before original, original before retold, and then the newer one."""
    groups = defaultdict(list)
    for n in notes:
        groups[n.value].append(n)
    best = max(groups, key=lambda v: max((TRUST[LIBRARY[n.source]["kind"]], LIBRARY[n.source]["year"]) for n in groups[v]))
    return Finding(notes[0].aspect, best, groups[best], [n for v, g in groups.items() if v != best for n in g])
```

```python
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
```

```python
def write(findings: dict[str, Finding]) -> str:
    """The model writes the report. It only gets the results, each with the number of its source."""
    facts = "\n".join(f"- {f.aspect}: {f.best} [{f.notes[0].source + 1}]" for f in findings.values())
    rules = """Write a report about a lighthouse, one short sentence for each fact, in full sentences.
Put the number of the source in square brackets at the end of each sentence, as given. Add nothing of your own."""
    return ask([{"role": "system", "content": rules}, {"role": "user", "content": f"Facts about {TOPIC}:\n{facts}"}], 200)["message"][
        "content"
    ].strip()
```

```python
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
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [seeker.py](seeker.py) | An agent that finds papers, reads them, compares what they say, and writes a report in which every sentence has a source. |
| [demo.py](demo.py) | Follows an agent through a small library, to a lighthouse about which the papers do not agree. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_seeker.py](test_seeker.py) | Tests of the agent in the library. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Counting votes | Ten people who copy from each other are still only one source. Ask who was there. |
| Letting the model copy sentences | It changes small things while copying. Let it point to a line, and take the line yourself. |
| Checking only the notes, and not the report | While writing, new mistakes creep in, such as a year that nobody has written |

## When to use it, and when not

- **Yes:** Comparing products, reading up on a topic, checking claims
- **No:** If the library itself is bad. The best agent cannot find what nobody has written down.

## Try it yourself

1. The office says 41 metres, and the travel guide 52. Why does the office count more?

   <details><summary>Answer</summary>

   It has measured on the spot. The travel guide has only retold it.

   </details>

2. Which line does the model give if the paper says nothing about the question?

   <details><summary>Answer</summary>

   Zero. That is its way of saying: nothing here.

   </details>

3. How did the check find the year 2023?

   <details><summary>Answer</summary>

   It looks up every number of a sentence in the source. This one is not there.

   </details>

## Sources

- Nakano and others, *WebGPT*, 2021; Asai and others, *OpenScholar*, 2024.

---

Putting it together. [All projects](../../index.md)
