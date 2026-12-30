# Recommender with SciPy and scikit-learn

**The shop has no stars, only a list of who bought what. Which ten things should it show you?**

![hide it, and look for it](docs/images/an-honest-exam.svg)

Hardly anybody gives stars. But every shop knows who has bought what. That is enough for good suggestions, even though nobody has ever said that they did not like something.

The table is huge and almost empty, so it is stored without its zeros. The exam is honest: hide one thing that somebody has bought, and see whether it shows up among ten suggestions.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 150 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **implicit feedback** | what people do, in place of what they say |
| **sparse table** | only the filled boxes are stored |
| **hit rate** | how often the hidden thing is among the suggestions |
| **item-based** | looking for things that are bought by the same people |
| **truncated SVD** | a quick way to find a few hidden tastes |
| **cold start** | somebody new, about whom nothing is known |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, bought together, p people with b things | O(p · b²) | O(p · b²) | O(p · f²), if everybody has bought nearly everything |
| Time, hidden tastes, s purchases, t tastes | O(s · t) | O(s · t) | O(s · t), a few rounds |
| Space | O(s) | O(s + f²) | O(p · f) for the full table of marks, as here |

## The code

From [films.py](films.py):

```python
def hide_one(table: csr_matrix, seed: int = 0) -> tuple[csr_matrix, np.ndarray, np.ndarray]:
    """Takes one thing away from everybody with at least three, to see later whether it is recommended. Returns the rest, the people and their hidden things."""
    rng = np.random.default_rng(seed)
    rest, who, what = table.tolil(copy=True), [], []
    for person in range(table.shape[0]):
        things = table.indices[table.indptr[person] : table.indptr[person + 1]]
        if len(things) >= 3:
            who.append(person)
            what.append(rng.choice(things))
            rest[person, what[-1]] = 0
    return csr_matrix(rest), np.array(who), np.array(what)
```

```python
def popular(table: csr_matrix) -> np.ndarray:
    """The same for everybody: what is bought most."""
    return np.broadcast_to(np.asarray(table.sum(axis=0)).ravel(), table.shape)
```

```python
def bought_together(table: csr_matrix) -> np.ndarray:
    """Things that are often bought by the same people as the things one already has."""
    N = normalize(table, axis=0)
    near = (N.T @ N).tolil()
    near.setdiag(0)
    return np.asarray((table @ near.tocsr()).todense())
```

```python
def hidden_tastes(table: csr_matrix, size: int = 10) -> np.ndarray:
    """A few hidden numbers for each person and thing, with a quick method for sparse tables."""
    N = normalize(table)
    model = TruncatedSVD(size, random_state=0)
    return model.fit_transform(N) @ model.components_
```

```python
def best(score: np.ndarray, table: csr_matrix, n: int = 10) -> np.ndarray:
    """The n best things for everybody, without those that they already have."""
    score = np.where(table.toarray() > 0, -np.inf, score)
    return np.argsort(-score, axis=1, kind="stable")[:, :n]
```

```python
def hit_rate(lists: np.ndarray, who: np.ndarray, what: np.ndarray) -> float:
    """How often the hidden thing is in the list."""
    return float((lists[who] == what[:, None]).any(axis=1).mean())
```

| File | What is in it |
| --- | --- |
| [films.py](films.py) | A recommender for clicks instead of stars, with SciPy's sparse tables, judged by the list that people really see. |
| [demo.py](demo.py) | Follows a shop that shows ten suggestions to everybody, and only knows who has bought what. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_films.py](test_films.py) | Tests of the shop. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking not bought for not liked | Perhaps they have simply never seen it |
| Only suggesting what is popular | Then everybody sees the same twenty things |
| Suggesting what somebody already has | Take those out before you make the list |

## When to use it, and when not

- **Yes:** Shops, music, news: wherever people leave traces
- **No:** Things that people buy only once, such as a washing machine

## Try it yourself

1. Why is the sparse table so much smaller?

   <details><summary>Answer</summary>

   Only 4.3% of the boxes are filled, and only those are stored.

   </details>

2. What do you show somebody who has never bought anything?

   <details><summary>Answer</summary>

   What is popular, or you ask for three favourite things.

   </details>

3. Why are 80 hidden tastes worse than 10?

   <details><summary>Answer</summary>

   The model then remembers exactly what was bought, and gives the hidden thing a zero.

   </details>

## Sources

- Sarwar and others, *Item-based Collaborative Filtering*, 2001; Cremonesi, Koren and Turrin, 2010, for the exam with ten suggestions.
- The shop is made up.

## The same, written in another way

- [17-recommender-v1](../17-recommender-v1): by hand

---

Machine learning. [All projects](../../index.md)
