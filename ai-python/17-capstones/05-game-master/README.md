# The Game Master

**One plays, one tells stories, and one paints. Each of them has learned something different. And in the middle sits a plain little program that holds the truth.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![the program decides, and the model tells](docs/images/the-first-room.svg)

The last project brings three quite different kinds of learning together in one small game. A guardian has taught himself to play. A language model tells what happens. And a painter draws the treasure out of the noise.

What is most important, though, is what is not learned. A plain program knows who has won, and what is in the bag. It checks the story and the picture, and it sees to it that the game is never too easy and never too difficult.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 20 seconds and about 310 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **self-play** | learning by playing against yourself |
| **narration** | telling what has happened, without deciding it |
| **game state** | the truth: who has won, and what is in the bag |
| **dynamic difficulty** | the opponent adapts to the player |
| **orchestration** | a plain program that lets the learned parts work together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one move of the guardian | O(1) | O(1) | O(1), he looks it up |
| Time for learning with g games of n stones | O(g · n) | O(g · n) | O(g · n) |
| Calls of the language model for each room | two | two | two |

## The code

From [dungeon.py](dungeon.py):

```python
class Guardian:
    """Knows nothing but the rules in the beginning, and plays against himself. For each situation, he remembers how good each move was."""

    def __init__(self, games: int, seed: int = 0) -> None:
        self.r = random.Random(seed)
        self.good = {n: {k: 0.0 for k in TAKE if k <= n} for n in range(1, STONES + 1)}
        for i in range(games):
            self._practise(1 - i / games)

    def _practise(self, curious: float) -> None:
        n, moves = STONES, []
        while n:
            k = self.r.choice(list(self.good[n])) if self.r.random() < curious else self.move(n)
            moves.append((n, k))
            n -= k
        won = 1.0  # whoever moved last has won, and before that it alternates
        for n, k in reversed(moves):
            self.good[n][k] += 0.2 * (won - self.good[n][k])
            won = -won

    def move(self, n: int) -> int:
        return max(self.good[n], key=lambda k: self.good[n][k])

    def perfect(self) -> float:
        """In how many situations that can be won does he find the winning move? It always leaves a multiple of four."""
        can = [n for n in self.good if n % 4]
        return sum(self.move(n) == n % 4 for n in can) / len(can)
```

```python
def duel(guardian: Guardian, player, starts: bool) -> tuple[bool, list[int]]:
    """Has the player won? And how many stones were there after each move?"""
    n, turn, history = STONES, starts, []
    while n:
        k = player(n) if turn else guardian.move(n)
        if k not in TAKE or k > n:
            raise ValueError("this move does not exist")
        n -= k
        history.append(n)
        turn = not turn
    return not turn, history
```

```python
def treasure(self, room: str) -> Wish:
    """The storyteller may decide what is hidden there, but only from things that the painter knows."""
    form = {"type": "object", "properties": {"colour": {"enum": list(COLOURS)}, "shape": {"enum": list(SHAPES)}}, "required": ["colour", "shape"]}
    a = json.loads(
        text(
            f"Room: {room}",
            "You invent treasures for a game. Which colour and which shape does the magic sign in this room have? Choose what suits the room.",
            40,
            form,
        )
    )
    return a["colour"], a["shape"], list(PLACES)[self.rounds % 4]
```

```python
def picture(self, w: Wish) -> tuple[torch.Tensor, bool]:
    """Lets the painter paint, and a strict judge looks whether it is really what was asked for."""
    x = paint(self.painter, [in_words(w)])
    return x, recognise(x)[0] == w
```

```python
def tell(self, room: str, won: bool, w: Wish) -> str:
    """The storyteller hears what has happened, and may only dress it up."""
    what = f"The hero beat the guardian and now owns the {w[0]} {w[1]}." if won else "The guardian won. The hero leaves with empty hands."
    rules = """You tell an adventure to children. Tell what happened in this room in two short sentences.
ge nothing about who won. Do not add other treasures."""
    return " ".join(text(f"Room: {room}. What happened: {what}", rules, 80).split())
```

```python
def play(self, room: str, player, starts: bool) -> dict:
    w = self.treasure(room)
    won, history = duel(self.guardians[self.level], player, starts)
    level = self.level
    self.rounds, self.wins = self.rounds + 1, self.wins + won
    x, right = self.picture(w)
    if won:
        self.bag.append(f"{w[0]} {w[1]}")
    self.adapt(won)
    return {
        "room": room,
        "level": level,
        "won": won,
        "stones": history,
        "wish": w,
        "picture": drawn(x),
        "right": right,
        "story": self.tell(room, won, w),
    }
```

```python
def honest(story: str, won: bool, wish: Wish) -> bool:
    """Does the story say the same as the books? A winner must hold the treasure, and a loser must not."""
    low = story.lower()
    has = wish[0] in low and wish[1] in low
    return has if won else not has
```

| File | What is in it |
| --- | --- |
| [dungeon.py](dungeon.py) | A small adventure with three helpers: a guardian who has taught himself to play, a storyteller, and a painter. A plain program holds the truth. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [wish.py](wish.py) | Pictures from words: tell the model what to draw, and it draws it out of the noise. |
| [demo.py](demo.py) | Follows a hero through three rooms, with a guardian, a storyteller and a painter. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_dungeon.py](test_dungeon.py) | Tests of the adventure. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting the storyteller decide who has won | Then the hero always wins, because that makes a nicer story. The program decides, and the model only tells. |
| Using a large model for everything | For the stones, a small table is enough, and it plays without a single mistake |
| Always sending the strongest opponent | Whoever wins two games in a hundred will not come back tomorrow |

## When to use it, and when not

- **Yes:** Games, exercises, stories: wherever something fixed and something surprising belong together
- **No:** Stories by a model for small children, if nobody reads them beforehand

## Try it yourself

1. There are 7 stones. How many does the guardian take, and why?

   <details><summary>Answer</summary>

   Three. Then 4 are left, and whatever you take, he can take the rest.

   </details>

2. Why may the storyteller only choose from fixed colours and shapes?

   <details><summary>Answer</summary>

   Because the painter knows no others. In this way, every wish can be fulfilled.

   </details>

3. Who starts with 13 stones wins, if they make no mistakes. What do they take first?

   <details><summary>Answer</summary>

   One. Then 12 are left, and that is a multiple of four.

   </details>

## Sources

- Silver and others, *Mastering the Game of Go without Human Knowledge*, 2017; Hunicke, *The Case for Dynamic Difficulty Adjustment in Games*, 2005.

---

Putting it together. [All projects](../../index.md)
