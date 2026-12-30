# Graph Network

**Tell me who your friends are, and I will tell you what you like.**

![first listen, then think](docs/images/listen-to-your-friends.svg)

So far, every example stood alone. But people have friends, streets have crossings, and atoms have neighbours. A graph network uses these connections.

The idea is charming: before each layer, everybody listens to their friends. Twelve answers are enough to guess the interests of a whole school.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **graph** | points with connections between them |
| **node** | a point, here a pupil |
| **edge** | a connection, here a friendship |
| **message passing** | everybody hears what the neighbours say |
| **semi-supervised** | only a few answers are known, but all examples help |
| **over-smoothing** | after listening too often, all of them are the same |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one layer, n people, e friendships | O(e) with a list | O(e) | O(n²) with a full table, as here |
| Space | O(n + e) | O(n + e) | O(n²) with a full table |
| Help from friends | friends are alike: great | some are alike: a little | chosen by chance: it harms |

## The code

From [friends.py](friends.py):

```python
def listening(A: np.ndarray) -> np.ndarray:
    """Who listens to whom, and how much. Everybody hears themselves, too, and people with many friends count less for each of them."""
    A = A + np.eye(len(A))
    d = 1 / np.sqrt(A.sum(axis=1))
    return A * d[:, None] * d[None]
```

```python
@dataclass
class GraphNet:
    """Listen, weigh, bend, listen again, weigh. With S = the unit table, nobody listens, and it is an ordinary network."""

    S: np.ndarray
    hidden: int = 16
    seed: int = 0
    W: list[np.ndarray] = field(default_factory=list)

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.heard = self.S @ X
        self.H = np.maximum(self.heard @ self.W[0], 0)
        self.again = self.S @ self.H
        return softmax(self.again @ self.W[1])

    def slopes(self, X: np.ndarray, y: np.ndarray, known: np.ndarray) -> list[np.ndarray]:
        """Blame comes only from pupils whose interest is known. But it walks back along the friendships, and so everybody helps."""
        blame = self.forward(X) - np.eye(3)[y]
        blame[~known] = 0
        blame /= known.sum()
        back = (self.S.T @ (blame @ self.W[1].T)) * (self.H > 0)
        return [self.heard.T @ back, self.again.T @ blame]

    def fit(self, X: np.ndarray, y: np.ndarray, known: np.ndarray, rounds: int = 200, rate: float = 0.3, small: float = 0.005) -> GraphNet:
        rng = np.random.default_rng(self.seed)
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in ((X.shape[1], self.hidden), (self.hidden, 3))]
        for _ in range(rounds):
            for w, s in zip(self.W, self.slopes(X, y, known), strict=True):
                w -= rate * (s + small * w)
        return self
```

```python
def ask_a_few(y: np.ndarray, each: int = 4, seed: int = 0) -> np.ndarray:
    """Asks a few pupils of each kind about their interest."""
    rng = np.random.default_rng(seed)
    known = np.zeros(len(y), bool)
    for k in range(3):
        known[rng.choice(np.flatnonzero(y == k), each, replace=False)] = True
    return known
```

```python
def spread(X: np.ndarray, S: np.ndarray, times: int) -> float:
    """How different the pupils still are from each other after listening several times, compared with before."""
    def different(Z: np.ndarray) -> float:
        Z = Z / (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-12)
        return float(1 - (Z @ Z.T).mean())
    Z = X
    for _ in range(times):
        Z = S @ Z
    return different(Z) / different(X)
```

| File | What is in it |
| --- | --- |
| [friends.py](friends.py) | A graph network by hand: everybody listens to their friends, and then learns from what was heard. |
| [demo.py](demo.py) | Follows a new teacher who guesses the interests of 150 pupils from their friendships. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_friends.py](test_friends.py) | Tests of the graph network. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting that everybody also hears themselves | Otherwise your own hints are lost |
| Too many layers | Two or three are enough. After that, everybody sounds the same. |
| Friends that say nothing | Check first whether connected points are really alike |

## When to use it, and when not

- **Yes:** Friends, streets, molecules, web pages, payments between accounts
- **No:** When the connections have nothing to do with the question

## Try it yourself

1. After two layers, whom has a pupil heard?

   <details><summary>Answer</summary>

   Themselves, their friends, and the friends of their friends.

   </details>

2. Why does a popular pupil count less for each friend?

   <details><summary>Answer</summary>

   Otherwise a few popular ones would drown out everybody else.

   </details>

3. How does somebody help whose interest is not known?

   <details><summary>Answer</summary>

   They pass on hints, and the blame walks back through them.

   </details>

## Sources

- Kipf and Welling, *Semi-Supervised Classification with Graph Convolutional Networks*, 2017.

## The same, written in another way

- [10-graph-network-v2](../10-graph-network-v2): with the usual library

---

Neural networks. [All projects](../../index.md)
