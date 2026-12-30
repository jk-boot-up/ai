# Tree Search and Self-Play with PyTorch

**A gut feeling says where to look. Thinking makes it better. And then the feeling learns from the thinking.**

> **Needs a bigger machine.** The program for go played almost five million games against itself, on special chips that would fill a room. The program here has the same parts, and learns a board of 4 by 4 on any computer.

![each one pulls the other one up](docs/images/the-feeling-learns-from-the-thinking.svg)

In 2016, a program beat one of the best go players in the world. A year later, its successor was better still, and it had never seen a human game.

The idea fits into this small project: a network with a gut feeling, a search that thinks, and a circle in which each improves the other. Here it learns a game with falling stones, in a few seconds.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 8 seconds and about 320 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **policy head** | the gut feeling: which moves are promising? |
| **value head** | who is going to win? |
| **PUCT** | the search looks first where the feeling points |
| **policy improvement** | what the search finds is better than the feeling, so the feeling learns it |
| **symmetry** | mirrored boards are free extra examples |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one move, k tries, w weights | O(k · w) | O(k · w) | O(k · w) |
| Space | O(w + k) | O(w + k) | O(w + k + memory) |
| Self-play until it is good | small games: seconds | chess: hours on many chips | go: days on thousands of chips |

## The code

From [game.py](game.py):

```python
class Brain(nn.Module):
    """Two answers from one look: how promising is each column, and who will win."""

    def __init__(self, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        n = WIDTH * HEIGHT
        self.body = nn.Sequential(nn.Linear(2 * n, 96), nn.ReLU(), nn.Linear(96, 96), nn.ReLU())
        self.move, self.win = nn.Linear(96, WIDTH), nn.Linear(96, 1)

    def forward(self, boards: list[Board]) -> tuple[torch.Tensor, torch.Tensor]:
        x = torch.tensor(boards, dtype=torch.float32)
        h = self.body(torch.cat([(x > 0).float(), (x < 0).float()], 1))
        return self.move(h), self.win(h)[:, 0].tanh()

    @torch.no_grad()
    def guess(self, b: Board) -> tuple[list[float], float]:
        m, w = self([b])
        m[0, [c for c in range(WIDTH) if b[c] != 0]] = -torch.inf
        return m[0].softmax(0).tolist(), w.item()
```

```python
def think(brain: Brain, b: Board, tries: int, r: random.Random | None = None) -> list[float]:
    """Like the search by hand, but the network says where to look first, and who will win. No random games any more.
    With `r`, a little chance is mixed in at the top, so that it does not always play the same game."""
    root = Node(b, 1.0)
    for _ in range(tries):
        node, way = root, [root]
        while node.next:
            up = math.sqrt(node.visits)
            node = max(node.next.values(), key=lambda n: (-n.total / n.visits if n.visits else 0) + 1.5 * n.hope * up / (1 + n.visits))
            way.append(node)
        value = ended(node.b)
        if value is None:
            hopes, value = brain.guess(node.b)
            if node is root and r:
                extra = [r.gammavariate(0.6, 1) for _ in range(WIDTH)]
                hopes = [0.75 * h + 0.25 * e / sum(extra) for h, e in zip(hopes, extra, strict=True)]
            node.next = {c: Node(drop(node.b, c), hopes[c]) for c in moves(node.b)}
        for n in reversed(way):                       # what is good for one is bad for the other
            n.visits += 1
            n.total += value
            value = -value
    return [root.next[c].visits / (tries - 1) if c in root.next else 0.0 for c in range(WIDTH)]
```

```python
def self_play(brain: Brain, games: int, tries: int, r: random.Random) -> list[tuple[Board, list[float], float]]:
    """Plays against itself. Remembers each board, what the search thought of it, and who won in the end."""
    kept = []
    for _ in range(games):
        b, game = EMPTY, []
        while (end := ended(b)) is None:
            p = think(brain, b, tries, r)
            game.append((b, p))
            c = r.choices(range(WIDTH), p)[0] if len(game) < 6 else p.index(max(p))
            b = drop(b, c)
        for i, (b_, p) in enumerate(reversed(game)):
            kept.append((b_, p, -end if i % 2 == 0 else end))
    return kept
```

```python
def school(brain: Brain, rounds: int = 6, games: int = 20, tries: int = 25, seed: int = 0) -> list[float]:
    r, way, memory, history = random.Random(seed), torch.optim.Adam(brain.parameters(), 0.003, weight_decay=1e-4), [], []
    for _ in range(rounds):
        new = self_play(brain, games, tries, r)
        memory = (memory + new + [mirror(k) for k in new])[-4000:]
        for _ in range(60):
            part = r.sample(memory, min(64, len(memory)))
            m, w = brain([b for b, _, _ in part])
            goal, won = torch.tensor([p for _, p, _ in part]), torch.tensor([v for _, _, v in part])
            loss = -(goal * m.log_softmax(1)).sum(1).mean() + (w - won).square().mean()
            way.zero_grad()
            loss.backward()
            way.step()
        history.append(loss.item())
    return history
```

```python
def mirror(k: tuple[Board, list[float], float]) -> tuple[Board, list[float], float]:
    """Left and right may be swapped. That makes two examples out of one."""
    b, p, w = k
    return tuple(b[r * WIDTH + WIDTH - 1 - c] for r in range(HEIGHT) for c in range(WIDTH)), p[::-1], w
```

| File | What is in it |
| --- | --- |
| [game.py](game.py) | Self-play with a network: it guesses good moves and who will win, a search improves the guess, and the network learns from the search. |
| [demo.py](demo.py) | Follows a network that teaches itself a game in which stones fall into columns and three in a row win. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_game.py](test_game.py) | Tests of the rules, the search and the school. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| The feeling learns from the move that was played | Let it learn from all the tries of the search. They say much more. |
| Always the best move in self-play | Then all games are the same. Mix in some chance at the beginning. |
| Forgetting to turn the board round | The network always sees it with the eyes of the one who has to move |

## When to use it, and when not

- **Yes:** Games with clear rules, and also planning molecules or finding faster programs
- **No:** Small games, which can simply be calculated to the end

## Try it yourself

1. Why are there random games in the search by hand, but none here?

   <details><summary>Answer</summary>

   The network says who will win. That replaces the random game.

   </details>

2. The board has 4 columns. What is the mirrored form of column 1 (counted from 0)?

   <details><summary>Answer</summary>

   Column 2.

   </details>

3. Why is it weaker as the second player?

   <details><summary>Answer</summary>

   Whoever begins has an advantage in this game. Some of these games cannot be saved.

   </details>

## Sources

- Silver and others, *Mastering the Game of Go with Deep Neural Networks and Tree Search*, 2016, and *Mastering the Game of Go without Human Knowledge*, 2017.

## The same, written in another way

- [07-tree-search-and-self-play-v1](../07-tree-search-and-self-play-v1): by hand

---

Learning by trying. [All projects](../../index.md)
