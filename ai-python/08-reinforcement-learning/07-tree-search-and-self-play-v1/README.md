# Tree Search and Self-Play

**It knows only the rules. Then it plays against itself, twenty thousand times, and nobody can beat it any more.**

![most tries go to where it wins](docs/images/think-ahead-by-trying.svg)

Where do you find a good teacher, if you want to become better than everybody? In yourself. If you play against yourself, your opponent is always just as good as you are.

There is a second idea here: thinking ahead by trying. Before each move, the player plays hundreds of quick games in its head, and looks at where they lead.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 6 seconds and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **self-play** | the opponent is a copy of yourself |
| **value table** | how good each position is, for the one who has just moved |
| **Monte Carlo tree search** | thinking ahead by trying out many games |
| **rollout** | a quick random game to the end |
| **UCT** | goes where it looks good, or where it has hardly been |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a move from the table, m moves | O(m) | O(m) | O(m) |
| Time for thinking, k tries, length n | O(k · n) | O(k · n · m) | O(k · n · m) |
| Space | table: O(positions) | tree: O(k) | the table explodes in larger games |

## The code

From [game.py](game.py):

```python
class Learner:
    """Remembers how good each position is for the one who has just moved: 1 is won, 0 is lost."""

    def __init__(self, seed: int = 0) -> None:
        self.value: dict[str, float] = {}
        self.r = random.Random(seed)

    def of(self, b: str) -> float:
        w = winner(b)
        if w:
            return 0.5 if w == "draw" else 1.0            # whoever has just moved has won
        return self.value.get(b, 0.5)

    def choose(self, b: str, curious: float = 0.0) -> int:
        if self.r.random() < curious:
            return self.r.choice(moves(b))
        best = max(self.of(put(b, i)) for i in moves(b))
        return self.r.choice([i for i in moves(b) if self.of(put(b, i)) == best])

    def play_against_yourself(self, games: int, curious: float = 0.2, step: float = 0.2) -> None:
        """Both sides are played by the same learner. A position is as good as the best answer to it is bad."""
        for _ in range(games):
            b = EMPTY
            while not winner(b):
                b = put(b, self.choose(b, curious))
                if not winner(b):
                    answer = max(self.of(put(b, i)) for i in moves(b))
                    self.value[b] = self.of(b) + step * (1 - answer - self.of(b))
```

```python
def think(b: str, tries: int, r: random.Random, bold: float = 1.0) -> tuple[int, dict[int, int]]:
    """Monte Carlo tree search. Again and again: walk down where it looks promising, add one position, play to the end at random,
    and tell everybody on the way who has won. In the end it takes the move that was visited most."""
    root = Node(b)
    for _ in range(tries):
        node, way = root, [root]
        while not winner(node.b) and len(node.next) == len(moves(node.b)):
            total = math.log(node.visits)
            node = max(node.next.values(), key=lambda n: n.won / n.visits + bold * math.sqrt(total / n.visits))
            way.append(node)
        if not winner(node.b):
            i = r.choice([m for m in moves(node.b) if m not in node.next])
            node.next[i] = Node(put(node.b, i))
            node = node.next[i]
            way.append(node)
        end = node.b
        while not winner(end):
            end = put(end, r.choice(moves(end)))
        w = winner(end)
        for n in way:
            just_moved = "O" if turn(n.b) == "X" else "X"
            n.visits += 1
            n.won += 0.5 if w == "draw" else float(w == just_moved)
    return max(root.next, key=lambda i: root.next[i].visits), {i: n.visits for i, n in sorted(root.next.items())}
```

```python
def match(x, o, games: int) -> tuple[int, int, int]:
    """Lets two players (functions from a position to a move) play. Returns how often X won, a draw, and how often O won."""
    count = {"X": 0, "draw": 0, "O": 0}
    for _ in range(games):
        b = EMPTY
        while not winner(b):
            b = put(b, (x if turn(b) == "X" else o)(b))
        count[winner(b)] += 1
    return count["X"], count["draw"], count["O"]
```

```python
class Node:
    """A position in the tree of thought: how often it was visited, and how often the one who moved there has won."""

    def __init__(self, b: str) -> None:
        self.b, self.visits, self.won, self.next = b, 0, 0.0, {}
```

| File | What is in it |
| --- | --- |
| [game.py](game.py) | A game learned only by playing against itself: a table of positions, and a search that thinks ahead by trying. |
| [demo.py](demo.py) | Follows a player who knows only the rules, and becomes unbeatable by playing against itself. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_game.py](test_game.py) | Tests of the game, the learner and the search. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| What is good for me is good for the other | It is the other way round. Turn the number round at every move. |
| Taking the move with the best average in the end | Take the one that was visited most. It is safer. |
| No curiosity in self-play | Then it plays the same game again and again |

## When to use it, and when not

- **Yes:** Games with clear rules, planning, and everything that can be tried out in the head
- **No:** If the rules are not known, or if trying in the head is not possible

## Try it yourself

1. The best answer to my move is worth 0.8 to my opponent. What is my move worth?

   <details><summary>Answer</summary>

   1 - 0.8 = 0.2.

   </details>

2. Why do all first moves have the value 0.50?

   <details><summary>Answer</summary>

   If both play without mistakes, it always ends in a draw.

   </details>

3. Why does it lose with 10 tries for each move?

   <details><summary>Answer</summary>

   With 9 possible moves, it has looked at each about once. That is no more than guessing.

   </details>

## Sources

- Samuel, 1959, for a program that learned draughts from itself; Kocsis and Szepesvári, 2006, and Coulom, 2006, for the search.

## The same, written in another way

- [07-tree-search-and-self-play-v2](../07-tree-search-and-self-play-v2): with the usual library

---

Learning by trying. [All projects](../../index.md)
