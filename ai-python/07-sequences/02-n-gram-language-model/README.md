# N-Gram Language Model

**A phone guesses your next word, although it only counts. It is the great-grandfather of all language models.**

![the last two words decide](docs/images/look-two-words-back.svg)

Above the keyboard of your phone, there are three words. How does it know what you are going to write? It has counted which word usually comes next.

This small idea is already a real language model. The largest ones of today are still trained for the same task: guess the next word. Only they no longer count.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 20 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **language model** | says how likely each next word is |
| **n-gram** | n words in a row |
| **smoothing** | unknown things get a small chance, too |
| **backing off** | if the long memory knows nothing, ask a shorter one |
| **perplexity** | between how many words the model wavers on average |
| **temperature** | how much courage it has while writing |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn n words, memory k | O(n · k) | O(n · k) | O(n · k) |
| Time for one suggestion | O(words seen here) | O(vocabulary) | O(vocabulary) |
| Space | O(n · k) | O(n · k) | grows with every new combination |

## The code

From [phone.py](phone.py):

```python
class Phone:
    """Remembers for the last n - 1 words what came next, and how often."""

    def __init__(self, n: int, messages: list[str] = MESSAGES) -> None:
        self.n = n
        self.after: dict[tuple[str, ...], Counter[str]] = defaultdict(Counter)
        for m in messages:
            line = ["<start>"] * (n - 1) + m.split() + ["<end>"]
            for i in range(n - 1, len(line)):
                for k in range(n):                       # also for shorter memories, down to none at all
                    self.after[tuple(line[i - k : i])][line[i]] += 1
        self.words = sorted(self.after[()])

    def chance(self, word: str, before: tuple[str, ...]) -> float:
        """How likely is this word next? What was counted is mixed with the answer of a shorter memory, so nothing is ever impossible."""
        if not before:
            seen = self.after[()]
            return (seen[word] + 1) / (sum(seen.values()) + len(self.words) + 1)
        seen = self.after.get(before)
        shorter = self.chance(word, before[1:])
        if not seen:
            return shorter
        total, kinds = sum(seen.values()), len(seen)
        return (seen[word] + kinds * shorter) / (total + kinds)

    def before(self, text: str) -> tuple[str, ...]:
        line = ["<start>"] * (self.n - 1) + text.split()
        return tuple(line[len(line) - self.n + 1 :])

    def suggest(self, text: str, how_many: int = 3) -> list[tuple[str, float]]:
        """The words above the keyboard."""
        b = self.before(text)
        ranked = sorted(((self.chance(w, b), w) for w in self.words if w != "<end>"), key=lambda p: (-p[0], p[1]))
        return [(w, p) for p, w in ranked[:how_many]]

    def surprise(self, messages: list[str]) -> float:
        """Perplexity: between how many equally likely words does the phone waver on average? Low is good."""
        total, count = 0.0, 0
        for m in messages:
            line = ["<start>"] * (self.n - 1) + m.split() + ["<end>"]
            for i in range(self.n - 1, len(line)):
                total -= math.log(self.chance(line[i], tuple(line[i - self.n + 1 : i])))
                count += 1
        return math.exp(total / count)

    def write(self, start: str, r: random.Random, courage: float = 1.0, longest: int = 12) -> str:
        """Goes on writing by itself. With little courage it takes the most likely words, and with a lot also rare ones."""
        text = start
        for _ in range(longest):
            b = self.before(text)
            weights = [self.chance(w, b) ** (1 / courage) for w in self.words]
            word = r.choices(self.words, weights)[0]
            if word == "<end>":
                break
            text = f"{text} {word}".strip()
        return text
```

| File | What is in it |
| --- | --- |
| [phone.py](phone.py) | A phone that guesses the next word: it only counts which word came after which. |
| [demo.py](demo.py) | Follows a phone that learns from 36 short messages which word comes next. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_phone.py](test_phone.py) | Tests of the counting phone. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| What was never seen gets the chance zero | Then one new word makes a whole sentence impossible. Always mix in a small chance. |
| As long a memory as possible | Then it knows the old messages by heart, and is helpless with new ones |
| Believing that it understands | It only counts. It says the same after "early" and after "late". |

## When to use it, and when not

- **Yes:** Suggestions on small devices
- **Yes:** As a simple comparison for every other language model
- **No:** When something from the beginning of the sentence matters

## Try it yourself

1. "the" was followed by bus 5 times, and by 10 other words in all. How likely is bus, if you only count?

   <details><summary>Answer</summary>

   5 / 13 with the numbers of the demo: 38%.

   </details>

2. A model wavers between 4 words. How many tries does it take on average to find the right one?

   <details><summary>Answer</summary>

   At most about 4, and usually fewer.

   </details>

3. What does it write with very little courage?

   <details><summary>Answer</summary>

   Always the most likely word, so always the same.

   </details>

## Sources

- Shannon, *A Mathematical Theory of Communication*, 1948; Witten and Bell, 1991, for mixing in the shorter memory.

---

Words and sequences. [All projects](../../index.md)
