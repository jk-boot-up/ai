# Better Retrieval

**One shop assistant knows every article number, and the other one understands what you need. And in the back, there is a boss who looks very closely.**

![question and article, side by side](docs/images/the-boss-takes-a-second-look.svg)

A search for words and a search by meaning have opposite weaknesses. Together, they are better than each of them alone. And if somebody takes a second look at the first few results, even a wish such as without a hood is fulfilled.

Here, you build all three by hand, in a small shop for hikers, and measure each step.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hybrid search** | searching for words and by meaning at the same time |
| **reciprocal rank fusion** | joining lists by their ranks, not by their points |
| **reranking** | taking a second, closer look at the best results |
| **candidate** | an article that made it into the shortlist |
| **recall and precision** | first miss nothing, and then sort out carefully |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to search n articles | O(n) | O(n) | O(n · log n), with sorting |
| Time for the second look at k candidates | O(k) | O(k) | O(k), but each one is expensive |
| Space | O(n) | O(n) | O(n) |

The second look here follows rules that are written by hand, and it knows all the extras of the articles. The next version uses a network for this.

## The code

From [shop.py](shop.py):

```python
def shelf() -> list[dict]:
    """72 articles. Each has a number, and two of the four extras of its kind."""
    out = []
    for kind, (things, extras, _) in SHOP.items():
        for thing in things:
            for i, a in enumerate(extras):
                for b in extras[i + 1:]:
                    n = len(out)
                    out.append({"kind": kind, "has": {a, b}, "code": f"kx{(n * 37 + 11) % 97 + 100}", "thing": thing})
    for a in out:
        a["text"] = f"{a['code']} {a['thing']} with {' and '.join(sorted(a['has']))}"
    return out
```

```python
def questions(articles: list[dict], n: int = 40, seed: int = 0) -> dict[str, list[tuple[str, set[int]]]]:
    """Three kinds of questions, each with all the articles that would be right."""
    rng, kinds, out = np.random.default_rng(seed), list(SHOP), {"by number": [], "by meaning": [], "with a wish": []}
    for _ in range(n):
        a = articles[rng.integers(len(articles))]
        out["by number"].append((f"i need the {a['code']}", {i for i, b in enumerate(articles) if b["code"] == a["code"]}))
        k = kinds[rng.integers(len(kinds))]
        x, y = rng.choice(SHOP[k][2], 2, replace=False)
        out["by meaning"].append((f"something for the {x} and {y}", {i for i, b in enumerate(articles) if b["kind"] == k}))
        yes, no = rng.choice(SHOP[k][1], 2, replace=False)
        fits = {i for i, b in enumerate(articles) if b["kind"] == k and yes in b["has"] and no not in b["has"]}
        out["with a wish"].append((f"something for the {x} with {yes} without {no}", fits))
    return out
```

```python
class ByWords:
    """The old search: shared words count, rare ones more than common ones."""

    def __init__(self, texts: list[str]) -> None:
        self.bags = [set(t.split()) for t in texts]
        seen = Counter(w for b in self.bags for w in b)
        self.rare = {w: math.log(1 + len(texts) / n) for w, n in seen.items() if w not in SMALL}

    def scores(self, question: str) -> np.ndarray:
        return np.array([sum(self.rare.get(w, 0) for w in set(question.split()) & b) for b in self.bags])
```

```python
class ByMeaning:
    """The search on a map. The places of the words come from the company they keep in many conversations."""

    def __init__(self, texts: list[str], size: int = 12, n: int = 5000, seed: int = 0) -> None:
        rng, talk = np.random.default_rng(seed), []
        for _ in range(n):
            things, extras, asked = list(SHOP.values())[rng.integers(len(SHOP))]
            talk.append([*rng.choice(things + extras + asked, 4, replace=False), *rng.choice(SMALL, 3)])
        self.number = {w: i for i, w in enumerate(sorted({w for t in talk for w in t}))}
        there = np.zeros((n, len(self.number)))
        for row, t in enumerate(talk):
            there[row, [self.number[w] for w in t]] = 1
        together = there.T @ there
        np.fill_diagonal(together, 0)
        often = together.sum(0)
        with np.errstate(divide="ignore"):
            u, s, _ = np.linalg.svd(np.maximum(np.log(together * often.sum() / np.outer(often, often)), 0))
        self.place = u[:, :size] * np.sqrt(s[:size]) * np.log(n / there.sum(0))[:, None]
        self.table = np.array([self.of(t) for t in texts])

    def of(self, text: str) -> np.ndarray:
        known = [self.number[w] for w in text.split() if w in self.number]
        v = self.place[known].sum(0) if known else np.zeros(self.place.shape[1])
        return v / (np.linalg.norm(v) or 1)

    def scores(self, question: str) -> np.ndarray:
        return self.table @ self.of(question)
```

```python
def ranking(scores: np.ndarray) -> list[int]:
    """The best first. Whoever has nothing at all in common is not on the list."""
    return [i for i in np.argsort(-scores, kind="stable").tolist() if scores[i] > 1e-9]
```

```python
def together(*lists: list[int], calm: int = 10) -> list[int]:
    """Joins several lists without comparing their points: only the rank counts. Being at the top somewhere helps a lot."""
    points: Counter = Counter()
    for ranks in lists:
        for r, i in enumerate(ranks):
            points[i] += 1 / (calm + r)
    return [i for i, _ in points.most_common()]
```

```python
def second_look(question: str, candidates: list[int], articles: list[dict]) -> list[int]:
    """Reads the question and each candidate side by side: what is wanted, and what is not? Too slow for the whole shop."""
    words, points = question.split(), []
    for rank, i in enumerate(candidates):
        p = -0.01 * rank                                                      # if nothing else decides, the old order stays
        for before, w in zip(["", *words[:-1]], words, strict=True):
            if w in articles[i]["has"]:
                p += -2 if before == "without" else 1
        points.append(p)
    return [candidates[j] for j in np.argsort(-np.array(points), kind="stable")]
```

```python
def first_right(rank, asked: list[tuple[str, set[int]]]) -> float:
    """How often is the very first article right?"""
    return sum(bool(r := rank(q)) and r[0] in fits for q, fits in asked) / len(asked)
```

| File | What is in it |
| --- | --- |
| [shop.py](shop.py) | Two kinds of search, and a second look at the results, in a shop for hikers. |
| [demo.py](demo.py) | Follows three customers through a shop with two shop assistants and a boss. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shop.py](test_shop.py) | Tests of the shop. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Adding up the points of two searches | One gives points up to one, and the other one up to twenty. Take the ranks. |
| Having the whole shop looked at closely | The second look is slow. Only give it a shortlist. |
| A shortlist that is too short | What is not on it cannot be rescued by the best second look |

## When to use it, and when not

- **Yes:** Almost every serious search: shops, help desks, company documents
- **No:** If there are only a few dozen texts: then have a close look at all of them at once

## Try it yourself

1. An article is at the top of one list, and missing from the other one. Another one is in the middle of both. Who wins?

   <details><summary>Answer</summary>

   Usually the first one, because being at the very top counts a lot.

   </details>

2. Why does the second look not find everything with one candidate?

   <details><summary>Answer</summary>

   It can only change the order. With one candidate, there is nothing to change.

   </details>

3. Which search do you need for the order number 40718?

   <details><summary>Answer</summary>

   The search for words. A number has no meaning.

   </details>

## Sources

- Cormack and others, *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*, 2009; Nogueira and Cho, *Passage Re-ranking with BERT*, 2019.

## The same, written in another way

- 08-better-retrieval-v2: with the usual library, not written yet

---

Building with models. [All projects](../../index.md)
