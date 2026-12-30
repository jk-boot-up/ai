# Better Retrieval

**Something hot for my cold, please. And a dessert, but without chocolate. A search alone cannot do that. Perhaps a waiter who thinks for a moment can?**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![better than before, but still a trainee](docs/images/the-waiter-takes-a-second-look.svg)

In the version by hand, two searches and a careful boss worked together perfectly, in a tidy little shop. Now we do the same with real models, and with wishes in ordinary language.

The search for words comes from a library, the search by meaning from a real model, and a small language model is the waiter who takes a second look. It helps, but it is far from perfect. That, too, is worth knowing before you rely on it.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hybrid search** | searching for words and by meaning at the same time |
| **TF-IDF** | a word counts more if it is rare in all the texts |
| **reranking** | taking a second look at the shortlist |
| **cross-encoder** | a network that reads question and text together, and is trained for just that |
| **top k** | how long the shortlist is |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to search n dishes | O(n) | O(n) | O(n · log n) |
| Second look at k dishes | O(k) words to read | O(k) | O(k), and a call of the language model |
| Space | O(n) | O(n) | O(n) |

The answers really come from two small open models on a laptop, and are kept in the file answers.json. A larger language model, or a network trained only for this task, makes a much better waiter.

## The code

From [kitchen.py](kitchen.py):

```python
def by_words(question: str) -> list[int]:
    s = (TABLE @ WORDS.transform([question]).T).toarray().ravel()
    return [i for i in np.argsort(-s, kind="stable").tolist() if s[i] > 0]
```

```python
def by_meaning(question: str) -> list[int]:
    return np.argsort(-(places(TEXTS) @ places([question])[0]), kind="stable").tolist()
```

```python
def together(question: str, calm: int = 10) -> list[int]:
    """Joins both lists by rank."""
    points = np.zeros(len(NAMES))
    for ranks in (by_words(question), by_meaning(question)):
        for r, i in enumerate(ranks):
            points[i] += 1 / (calm + r)
    return np.argsort(-points, kind="stable").tolist()
```

```python
def second_look(question: str, candidates: list[int]) -> list[int]:
    """The language model reads the question and the candidates, and chooses one. It can only name what is on the list."""
    names = [NAMES[i] for i in candidates]
    form = {"type": "object", "properties": {"choice": {"enum": names}}, "required": ["choice"]}
    task = f"A guest says: {question}\n\nDishes:\n" + "\n".join(f"- {TEXTS[i]}" for i in candidates) + "\n\nWhich dish fits best?"
    first = json.loads(text(task, "You are a good waiter. Choose the dish that the guest would be happy with.", 30, form))["choice"]
    return sorted(candidates, key=lambda i: NAMES[i] != first)
```

```python
def careful(question: str, n: int = 4) -> list[int]:
    return second_look(question, together(question)[:n])
```

```python
def score(way, asked: list[tuple[str, set[str]]]) -> int:
    """For how many questions does the very first dish fit?"""
    return sum(bool(r := way(q)) and NAMES[r[0]] in fits for q, fits in asked)
```

| File | What is in it |
| --- | --- |
| [kitchen.py](kitchen.py) | Two kinds of search, and a language model that takes a second look at the results. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows the guests of a small restaurant to a waiter who takes a second look. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_kitchen.py](test_kitchen.py) | Tests of the restaurant. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting everyday words count | Words that stand in every text say nothing, and spoil the joined list. Leave them out. |
| Believing that a second look always helps | It is only as good as the one who takes it. Measure before and after. |
| Making the shortlist longer and longer | A small model gets confused by many choices. Here, two dishes are better than eight. |

## When to use it, and when not

- **Yes:** If people ask in both ways, with numbers and with wishes
- **No:** If the second look is slower or more expensive than the gain is worth

## Try it yourself

1. Why does the search for words find every order number, but not a single wish?

   <details><summary>Answer</summary>

   The number stands in the text. The wish is put in quite different words.

   </details>

2. The right dish is not on the shortlist. What can the waiter do?

   <details><summary>Answer</summary>

   Nothing. They can only choose from what is on it.

   </details>

3. Why is a shortlist of two better here than one of eight?

   <details><summary>Answer</summary>

   With eight, there are more ways of choosing something wrong.

   </details>

## Sources

- Robertson and Zaragoza, *The Probabilistic Relevance Framework*, 2009; Cormack and others, *Reciprocal Rank Fusion*, 2009; Sun and others, *Is ChatGPT Good at Search?*, 2023.

## The same, written in another way

- [08-better-retrieval-v1](../08-better-retrieval-v1): by hand

---

Building with models. [All projects](../../index.md)
