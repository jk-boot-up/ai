# Embedding Search

**A finished model has read far more than we could ever tell it. It knows that a cold calls for tea. Or does it?**

> **Needs a bigger machine.** The small model needs only about 45 MB, and runs on any computer. Better ones with a few hundred million weights need 1 to 2 GB.

![the neighbours decide what a word means](docs/images/bank-and-bank.svg)

In the version by hand, the computer learned from our own few sentences. A finished model has learned from millions of pairs of texts. It also understands words in a sentence, and questions that nobody has foreseen.

Here, a small real model searches twelve recipes. It is impressive, but not perfect, and you will see exactly where it goes wrong, and what helps.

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
| **sentence embedding** | one place on the map for a whole sentence |
| **cosine similarity** | how much two directions agree |
| **top k** | taking the first few results, and not only the first one |
| **polysemy** | one word with several meanings, such as bank |
| **out of domain** | a question that has nothing to do with the collection |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for the place of a text with n pieces | O(n²) | O(n²) | O(n²), but n is limited |
| Time to search r recipes with d numbers | O(r · d) | O(r · d) | O(r · d) |
| Space | O(r · d) | O(r · d) | O(r · d) |

The places really come from a small open model with 23 million weights. They are kept in the file places.json, so the project also runs without the model.

## The code

From [pantry.py](pantry.py):

```python
def places(texts: list[str]) -> np.ndarray:
    """A place for each text: 384 numbers, a direction of length one. What is already on the tape is not asked again."""
    new = [t for t in dict.fromkeys(texts) if t not in known or os.environ.get("LIVE") == "1"]
    if new:
        body = json.dumps({"model": NAME, "input": new}).encode()
        with urllib.request.urlopen(urllib.request.Request(ADDRESS, body, {"Content-Type": "application/json"}), timeout=120) as r:
            known.update({t: [round(v, 4) for v in e] for t, e in zip(new, json.load(r)["embeddings"], strict=True)})
        TAPE.write_text(json.dumps(known))
    x = np.array([known[t] for t in texts])
    return x / np.linalg.norm(x, axis=1, keepdims=True)
```

```python
def alike(a: str, b: str) -> float:
    x, y = places([a, b])
    return float(x @ y)
```

```python
class Shelf:
    """All recipes with their places. They are worked out together, and only once."""

    def __init__(self, recipes: dict[str, str]) -> None:
        self.names = list(recipes)
        self.table = places([f"{n}: {t}" for n, t in recipes.items()])

    def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
        near = self.table @ places([question])[0]
        return [(self.names[i], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]
```

```python
def search(self, question: str, best: int = 3) -> list[tuple[str, float]]:
    near = self.table @ places([question])[0]
    return [(self.names[i], float(near[i])) for i in np.argsort(-near, kind="stable")[:best]]
```

```python
def score(shelf: Shelf, best: int = 1) -> int:
    """For how many questions is something fitting among the first few?"""
    return sum(bool({n for n, _ in shelf.search(q, best)} & fits) for q, fits in QUESTIONS)
```

| File | What is in it |
| --- | --- |
| [pantry.py](pantry.py) | Finding a recipe by meaning, with a finished model that has read far more than we could ever tell it. |
| [demo.py](demo.py) | Follows the questions of hungry people to a model that has read a great deal. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pantry.py](test_pantry.py) | Tests of the pantry. They use the recorded places. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only taking the first result | Here, the first one is often wrong, but something good is always among the first three |
| Believing that a high number means it is right | The numbers can only be compared with each other, and each model has its own scale |
| Comparing places from two models | Each model has its own map. Never mix them. |

## When to use it, and when not

- **Yes:** If people ask in their own words, and you have no data of your own to learn from
- **No:** For names, numbers and strict conditions. Combine it with a search for words there.

## Try it yourself

1. A recipe has 384 numbers of 4 bytes each. How much room do a million recipes need?

   <details><summary>Answer</summary>

   About 1.5 GB.

   </details>

2. Why does the question about the tyre get a recipe at all?

   <details><summary>Answer</summary>

   Something is always the nearest. Only the low number shows that it does not fit.

   </details>

3. Why does the word bank get different places here?

   <details><summary>Answer</summary>

   The model reads the whole sentence, and the neighbours decide the meaning.

   </details>

## Sources

- Reimers and Gurevych, *Sentence-BERT*, 2019; Wang and others, *MiniLM*, 2020.

## The same, written in another way

- [04-embedding-search-v1](../04-embedding-search-v1): by hand

---

Building with models. [All projects](../../index.md)
