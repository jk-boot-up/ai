# Recommender

**Which film will Anna like? Ask those who have the same taste, or discover the hidden tastes behind all the stars.**

![stars, and many holes](docs/images/what-shall-we-watch.svg)

You know nothing about the films, and nothing about the people. You only know who gave how many stars to what. And still you can guess quite well what somebody will like.

One way is to ask people with a similar taste. The other, more powerful one gives every person and every film a few hidden numbers, and learns them until they explain all the known stars. The same trick, a list of learned numbers for each thing, is behind every language model.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **collaborative filtering** | recommending with the help of what others liked |
| **similarity** | how alike two people judge the films both have seen |
| **matrix factorisation** | explaining a large table by two small ones: people and films |
| **hidden, or latent, factors** | the learned numbers of a person or a film |
| **embedding** | another word for such a learned list of numbers |
| **regularisation** | a price for large numbers, so that nothing is learned by heart |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one guess with friends, p people, f films | O(p) | O(p · f) | O(p · f) |
| Time to learn tastes, s known stars, t tastes | O(s · t²) for each round | O(s · t² + (p + f) · t³) | times the number of rounds |
| Time for one guess with tastes | O(t) | O(t) | O(t) |
| Space | O((p + f) · t) | O((p + f) · t) | O(p · f), as in the simple table here |

## The code

From [films.py](films.py):

```python
def similar(a: np.ndarray, b: np.ndarray) -> float:
    """How alike two people judge the films that both have seen: 1 the same taste, -1 the opposite. Stars are compared with each one's own average."""
    both = ~np.isnan(a) & ~np.isnan(b)
    if both.sum() < 2:
        return 0.0
    x, y = a[both] - np.nanmean(a), b[both] - np.nanmean(b)
    size = np.linalg.norm(x) * np.linalg.norm(y)
    return float(x @ y / size) if size else 0.0
```

```python
def by_friends(R: np.ndarray, person: int, film: int) -> float:
    """The own average, moved by what people with a similar taste thought of the film. O(people * films)."""
    others = [(similar(R[person], R[q]), R[q, film] - np.nanmean(R[q])) for q in range(len(R)) if q != person and not np.isnan(R[q, film])]
    weight = sum(abs(w) for w, _ in others)
    moved = sum(w * d for w, d in others) / weight if weight else 0
    return float(np.clip(np.nanmean(R[person]) + moved, 1, 5))
```

```python
@dataclass
class Tastes:
    """Every person and every film gets a few hidden numbers. How well they match gives the stars (matrix factorisation)."""

    size: int = 2
    price: float = 0.05
    seed: int = 0

    def fit(self, R: np.ndarray, rounds: int = 60) -> Tastes:
        """Takes turns: with fixed films, find the best person; with fixed people, find the best film. O(rounds * known stars * size²)."""
        rng = np.random.default_rng(self.seed)
        self.average = float(np.nanmean(R))
        self.people = rng.normal(0, 0.1, (R.shape[0], self.size + 2))
        self.films = rng.normal(0, 0.1, (R.shape[1], self.size + 2))
        self.people[:, 0], self.films[:, 1] = 1, 1          # so that each film and each person also has a plain "usually better or worse"
        Z = R - self.average
        for _ in range(rounds):
            self._best(self.people, self.films, Z, fixed=0)
            self._best(self.films, self.people, Z.T, fixed=1)
        return self

    def _best(self, mine: np.ndarray, others: np.ndarray, Z: np.ndarray, fixed: int) -> None:
        free = [c for c in range(self.size + 2) if c != fixed]
        for i, row in enumerate(Z):
            known = ~np.isnan(row)
            A, b = others[known][:, free], row[known] - others[known, fixed]
            mine[i, free] = np.linalg.solve(A.T @ A + self.price * max(1, known.sum()) * np.eye(len(free)), A.T @ b)

    def stars(self) -> np.ndarray:
        return (self.average + self.people @ self.films.T).clip(1, 5)
```

| File | What is in it |
| --- | --- |
| [films.py](films.py) | Recommending films: people with the same taste, and hidden tastes that explain all stars. |
| [demo.py](demo.py) | Follows a film evening: what should Anna watch, whom nobody has asked about space films yet? |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_films.py](test_films.py) | Tests of both ways. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Comparing the plain stars | Strict people give fewer stars for the same joy. Compare with each one's own average. |
| Filling the holes with zero | Not seen is not the same as bad |
| Too many hidden tastes | Then the known stars are learned by heart, and the guesses get worse |

## When to use it, and when not

- **Yes:** Many people, many things, and a few opinions from each
- **No:** New people and new films, about which nothing is known yet (cold start)

## Try it yourself

1. Clara has the opposite taste to Anna. Is she of any use?

   <details><summary>Answer</summary>

   Yes! What Clara does not like, Anna will probably like.

   </details>

2. How many numbers do 300 people and 60 films with two tastes need?

   <details><summary>Answer</summary>

   About 360 · 3, and not 18,000 stars.

   </details>

3. Everybody only watches what is recommended. What happens after some years?

   <details><summary>Answer</summary>

   The program only learns about its own suggestions, and the choice gets narrower and narrower.

   </details>

## Sources

- Resnick and others, *GroupLens*, 1994; Koren, Bell and Volinsky, *Matrix Factorization Techniques for Recommender Systems*, 2009.
- The films, people and stars are made up.

## The same, written in another way

- [17-recommender-v2](../17-recommender-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
