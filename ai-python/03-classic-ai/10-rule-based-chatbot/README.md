# Rule-Based Chatbot

**A listener that only turns your words into questions. People told it their secrets all the same.**

![what follows goes into the blank](docs/images/the-trick-is-a-blank.svg)

In 1966, Joseph Weizenbaum wrote a small program that played a therapist. It turned "I am sad" into "How long have you been sad?" It understood nothing at all, and that was his point. Yet people talked to it for hours, and some asked him to leave the room.

This project builds such a listener with eight patterns. It shows how little is needed to seem clever, and that is good to know before you meet the large language models.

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
| **chatbot** | a program that you can talk with |
| **pattern** | a sentence with a star that stands for any words |
| **reflection** | turning the point of view round: my becomes your |
| **fallback** | an answer that always fits, for when nothing else does |
| **Eliza effect** | people believe that a program understands them, because its answers sound like it |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, p patterns and n words | O(n): the heaviest pattern fits | O(p · n) | O(p · n) |
| Space | O(p) | O(p) | O(p): it remembers nothing of what you said |
| The answer | a pattern fits well: it sounds wise | a general phrase | a pattern fits by accident: nonsense |

## The code

From [listener.py](listener.py):

```python
@dataclass
class Pattern:
    """A pattern with a * for "any words", and answers in which {} is filled with these words. The answers take turns."""

    text: str
    answers: list[str]
    weight: int = 1
    used: int = field(default=0)

    def match(self, words: str) -> str | None:
        """What the star stands for, or None if the pattern does not fit."""
        pieces = [re.escape(piece.strip()) for piece in self.text.split("*")]
        found = re.search(r"\b" + r"\b\s*(.*)\s*\b".join(pieces) if len(pieces) > 1 else r"\b" + pieces[0] + r"\b", words, re.IGNORECASE)
        return None if not found else (found.group(1) if found.groups() else "").strip()

    def answer(self, rest: str) -> str:
        text = self.answers[self.used % len(self.answers)]
        self.used += 1
        return text.format(turn(rest))
```

```python
def turn(words: str) -> str:
    """Turns the point of view round: "my dog bites me" becomes "your dog bites you"."""
    return " ".join(TURN.get(word.lower(), word) for word in words.split())
```

```python
@dataclass
class Listener:
    patterns: list[Pattern] = field(default_factory=lambda: [Pattern(p.text, p.answers, p.weight) for p in PATTERNS])
    lost: int = 0

    def reply(self, sentence: str) -> str:
        """The answer of the heaviest pattern that fits. If none fits, something that always fits. O(patterns * words)."""
        words = re.sub(r"[^\w\s']", "", sentence).strip()
        for pattern in sorted(self.patterns, key=lambda p: -p.weight):
            rest = pattern.match(words)
            if rest is not None and (rest or "{}" not in pattern.answers[0]):
                return pattern.answer(rest)
        self.lost += 1
        return GO_ON[(self.lost - 1) % len(GO_ON)]
```

| File | What is in it |
| --- | --- |
| [listener.py](listener.py) | A listener that understands nothing: patterns, turned words, and answers with a blank. |
| [demo.py](demo.py) | Follows a talk between a person and a listener that only turns words round. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_listener.py](test_listener.py) | Tests of the patterns, the turned words and the choice of an answer. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Replacing words one after another in the whole text | First my becomes your, then your becomes my again. Go through the words once. |
| Matching parts of words | "I amuse you" must not fit "I am". Look for whole words. |
| Letting people believe that somebody understands them | Say clearly that it is a program, above all when somebody needs help |

## When to use it, and when not

- **Yes:** Small, fixed jobs: opening hours, simple menus
- **Yes:** Learning how little it takes to seem clever
- **No:** Real advice, and talks about anything at all

## Try it yourself

1. Add a pattern for "I am not *". Which weight does it need?

   <details><summary>Answer</summary>

   More than the 3 of "I am *", so that it is tried first.

   </details>

2. Make the listener remember one thing, and come back to it later.

   <details><summary>Answer</summary>

   Keep what followed "my", and use it when nothing fits: earlier you spoke about your boss.

   </details>

3. Why is a therapist such a good choice for this trick?

   <details><summary>Answer</summary>

   Because a therapist may answer a question with a question, and never has to know anything.

   </details>

## Sources

- Weizenbaum, *ELIZA: A Computer Program for the Study of Natural Language Communication between Man and Machine*, 1966. The patterns here are new and much simpler.

---

Classic AI. [All projects](../../index.md)
