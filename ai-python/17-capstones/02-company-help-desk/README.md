# A Help Desk for the Company

**How many days of holiday do I get? The answer is in one of the papers. But in which one, and is it still true when the machine says it?**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![one knows the words, and the other one the meaning](docs/images/two-ways-of-searching.svg)

Here, everything from three chapters comes together: cutting up papers, finding the right piece, answering with proof, taking an exam, and serving visitors over the network. Every part is small, and you have already built each of them.

A small bicycle company has six papers with rules. Its employees ask questions all day long. The desk answers in one sentence, shows where that stands, and says honestly when the papers do not contain it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 70 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **retrieval-augmented generation** | first find the right paper, and then answer with it |
| **hybrid search** | searching for equal words and for a similar meaning at once |
| **rank fusion** | making one list out of two |
| **proof** | a sentence that is really in the paper, letter by letter |
| **cache** | remembering what has already been answered |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to search n pieces | O(n) | O(n) | O(n) |
| Calls of the model for one question | none, if it is remembered | one | one |
| Space for n pieces | O(n) | O(n) | O(n) |

With six papers, you could simply give all of them to the model. With six thousand, you cannot. The way of working is the same.

## The code

From [desk.py](desk.py):

```python
class Desk:
    """Everything together: the pieces, the search, the answer with its proof, and a memory for questions that have been asked before."""

    def __init__(self, papers: dict[str, str] = PAPERS, by: tuple[str, ...] = ("words", "meaning")) -> None:
        self.by, self.memory, self.calls = by, {}, 0
        self.pieces = [
            (title, " ".join(two)) for title, text in papers.items() for s in [re.split(r"(?<=\.) ", text)] for two in zip(s, s[1:], strict=False)
        ]
        self.bags = [Counter(words(f"{t} {p}")) for t, p in self.pieces]
        self.rare = {w: log(1 + len(self.bags) / sum(w in b for b in self.bags)) for b in self.bags for w in b}
        self.map = places([f"{t}: {p}" for t, p in self.pieces])

    def find(self, question: str, n: int = 3) -> list[tuple[str, str]]:
        """Two searches, one for equal words and one for a similar meaning. Whoever is far ahead in one of the two lists gets many points."""
        lists = {
            "words": np.array([sum(self.rare[w] for w in words(question) if w in b) for b in self.bags]),
            "meaning": self.map @ places([question])[0],
        }
        points = np.zeros(len(self.pieces))
        for name in self.by:
            for place, i in enumerate(np.argsort(-lists[name], kind="stable")):
                points[i] += 1 / (5 + place) * (lists[name][i] > 0)
        return [self.pieces[i] for i in np.argsort(-points, kind="stable")[:n]]

    def answer(self, question: str) -> dict:
        """Searches, lets the model write, and then looks up whether the copied sentence is really there. Without proof, there is no answer."""
        key = " ".join(words(question))
        if key in self.memory:
            return self.memory[key] | {"remembered": True}
        found = self.find(question)
        self.calls += 1
        said = ask(
            [{"role": "system", "content": RULES + "\n\n" + "\n".join(f"[{t}] {p}" for t, p in found)}, {"role": "user", "content": question}],
            160,
            FORM,
        )
        try:
            a = json.loads(said["message"]["content"])
        except json.JSONDecodeError:
            a = {"sentence": "", "answer": ""}
        proof = a["sentence"].strip().rstrip(".").lower()
        source = next((t for t, p in found if len(proof) > 12 and proof in p.lower()), None)
        self.memory[key] = {"answer": a["answer"] if source else SORRY, "source": source, "proof": a["sentence"] if source else None}
        return self.memory[key] | {"remembered": False}
```

```python
def find(self, question: str, n: int = 3) -> list[tuple[str, str]]:
    """Two searches, one for equal words and one for a similar meaning. Whoever is far ahead in one of the two lists gets many points."""
    lists = {
        "words": np.array([sum(self.rare[w] for w in words(question) if w in b) for b in self.bags]),
        "meaning": self.map @ places([question])[0],
    }
    points = np.zeros(len(self.pieces))
    for name in self.by:
        for place, i in enumerate(np.argsort(-lists[name], kind="stable")):
            points[i] += 1 / (5 + place) * (lists[name][i] > 0)
    return [self.pieces[i] for i in np.argsort(-points, kind="stable")[:n]]
```

```python
def answer(self, question: str) -> dict:
    """Searches, lets the model write, and then looks up whether the copied sentence is really there. Without proof, there is no answer."""
    key = " ".join(words(question))
    if key in self.memory:
        return self.memory[key] | {"remembered": True}
    found = self.find(question)
    self.calls += 1
    said = ask(
        [{"role": "system", "content": RULES + "\n\n" + "\n".join(f"[{t}] {p}" for t, p in found)}, {"role": "user", "content": question}],
        160,
        FORM,
    )
    try:
        a = json.loads(said["message"]["content"])
    except json.JSONDecodeError:
        a = {"sentence": "", "answer": ""}
    proof = a["sentence"].strip().rstrip(".").lower()
    source = next((t for t, p in found if len(proof) > 12 and proof in p.lower()), None)
    self.memory[key] = {"answer": a["answer"] if source else SORRY, "source": source, "proof": a["sentence"] if source else None}
    return self.memory[key] | {"remembered": False}
```

```python
def exam(desk: Desk) -> dict[str, int]:
    """Three marks: was the right paper found, was the answer right, and did it keep quiet when nobody could know the answer?"""
    known = [(q, p, a) for q, p, a in EXAM if p]
    return {
        "found": sum(p in [t for t, _ in desk.find(q)] for q, p, _ in known),
        "right": sum(a.lower() in desk.answer(q)["answer"].lower() and desk.answer(q)["source"] == p for q, p, a in known),
        "quiet": sum(desk.answer(q)["source"] is None for q, p, _ in EXAM if not p),
    }
```

```python
def service(desk: Desk) -> FastAPI:
    """The desk as a service, so that every program in the company can ask it."""
    app = FastAPI(title="Help desk")

    @app.post("/ask")
    def ask_(q: Question) -> dict:
        return desk.answer(q.text)

    @app.get("/health")
    def health() -> dict:
        return {"pieces": len(desk.pieces), "answered": len(desk.memory)}

    return app
```

| File | What is in it |
| --- | --- |
| [desk.py](desk.py) | A help desk for a company: it splits its papers, finds the right piece, answers with proof, takes an exam, and serves visitors over the network. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows a help desk from a pile of papers to a service for the whole company. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_desk.py](test_desk.py) | Tests of the help desk. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Starting with the model | Start with the search. If the right piece is not found, the best model cannot help. |
| Showing answers without proof | Then nobody can check them. Always name the paper and the sentence. |
| Trying out three questions, and going live | Write an exam, with questions that nobody can answer as well |

## When to use it, and when not

- **Yes:** Rules, manuals, minutes: wherever people keep on asking the same things
- **No:** If a wrong answer could hurt somebody, and nobody checks it

## Try it yourself

1. Somebody asks about a stolen notebook. Why does the search for words fail?

   <details><summary>Answer</summary>

   The paper says laptop, and lost. There is not a single word in common.

   </details>

2. What happens if the model copies a sentence that is not in the paper?

   <details><summary>Answer</summary>

   The program does not find it, and the desk says that it could not find anything.

   </details>

3. The same question comes twice, once without a question mark. How often is the model asked?

   <details><summary>Answer</summary>

   Once. The second answer comes from the memory.

   </details>

## Sources

- Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Cormack, Clarke and Buettcher, *Reciprocal Rank Fusion*, 2009.

---

Putting it together. [All projects](../../index.md)
