# Game Playing

**Noughts and crosses against a player who never loses, because every game is thought through to its end.**

![one move, and two threats](docs/images/and-what-will-you-do-then.svg)

In a game, somebody works against you. It is not enough to look for the best way; you have to ask what the other player will do about it. Minimax does exactly that: I choose what is best for me, and I expect you to choose what is best for you.

Alpha-beta gives the same answer with far less work, because it stops thinking about a move as soon as that move has been proved bad. Chess programs beat the world champion with these two ideas in 1997.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 2 seconds and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **minimax** | one side wants the largest value, the other the smallest, and both play well |
| **game tree** | all moves, all answers to them, and so on |
| **alpha-beta** | skipping branches that cannot change the decision |
| **evaluation** | a guess of who is better, for games that are too long to think through |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, b moves each time, d turns | alpha-beta with good order: O(b^(d/2)) | alpha-beta: O(b^(3d/4)) | minimax: O(b^d) |
| Space | O(d) | O(d) | O(d): only one game at a time is remembered |
| Noughts and crosses from the empty board | each position once: 5,478 | alpha-beta: 18,297 | minimax: 549,946 |

Many positions come up again on other ways. Remembering them would leave only 5,478 different ones.

## The code

From [noughts.py](noughts.py):

```python
@dataclass
class Thinker:
    """Plays by thinking every game through to its end. X wants a high value, O a low one."""

    skip: bool = True
    seen: int = field(default=0)

    def value(self, board: str, player: str, low: int = -2, high: int = 2) -> int:
        """1 if X will win, -1 if O will win, 0 for a draw, when both play as well as possible."""
        self.seen += 1
        end = winner(board)
        if end:
            return {"X": 1, "O": -1, "draw": 0}[end]
        best = -2 if player == "X" else 2
        for place in free(board):
            value = self.value(put(board, place, player), "O" if player == "X" else "X", low, high)
            if player == "X":
                best = max(best, value)
                low = max(low, best)
            else:
                best = min(best, value)
                high = min(high, best)
            if self.skip and low >= high:
                break                      # the other player will never let it come to this
        return best

    def values(self, board: str, player: str) -> dict[int, int]:
        other = "O" if player == "X" else "X"
        return {place: self.value(put(board, place, player), other) for place in free(board)}

    def move(self, board: str, player: str) -> int:
        """The best free place; the first one of several equally good ones."""
        values = self.values(board, player)
        return (max if player == "X" else min)(values, key=values.get)
```

```python
def winner(board: str) -> str | None:
    """X or O if one of them has three in a row, "draw" if the board is full, None while the game goes on."""
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]
    return None if "." in board else "draw"
```

| File | What is in it |
| --- | --- |
| [noughts.py](noughts.py) | Noughts and crosses that never loses: minimax, and alpha-beta, which skips what cannot matter. |
| [demo.py](demo.py) | Follows a game of noughts and crosses against a player who thinks everything through. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_noughts.py](test_noughts.py) | Tests: the thinker never loses, whatever the other side does. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Believing that the other side makes mistakes | Expect the best answer. If it is worse, you only gain. |
| Changing sides wrongly | After X comes O. If the same side moves twice, every value is wrong. |
| Skipping one branch too early | Test it: with and without skipping, all values have to be the same. |

## When to use it, and when not

- **Yes:** Games with two players, open cards and no dice
- **No:** Go, or chess to its end: far too many positions. Look a few moves ahead, then guess the value.
- **No:** Games with hidden cards or dice: averages are needed there

## Try it yourself

1. Can the first player always win?

   <details><summary>Answer</summary>

   No. If both play well, every game ends in a draw.

   </details>

2. How would you make the player beatable, for a child?

   <details><summary>Answer</summary>

   Let it make a random move now and then.

   </details>

3. Why does it help to look at the middle of the board first?

   <details><summary>Answer</summary>

   Good moves come early then, and more of the other branches can be skipped.

   </details>

## Sources

- Shannon, *Programming a Computer for Playing Chess*, 1950.
- Knuth and Moore, *An Analysis of Alpha-Beta Pruning*, 1975.
- The number of moves in chess is a common estimate, also from Shannon's paper.

---

Classic AI. [All projects](../../index.md)
