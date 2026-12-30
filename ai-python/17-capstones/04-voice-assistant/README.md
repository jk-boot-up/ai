# A Voice Assistant at Home

**Your hands are full of dough, and the tea has to be ready in ten minutes. You say it aloud, and it is done. And nobody outside hears a word.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![five parts, one after the other](docs/images/one-sentence-all-the-way.svg)

An ear that has learned to understand strangers. A dictionary. A few rules, and behind them a language model for everything out of the ordinary. Tools that really change something, and a voice that says what has happened. You already know all of these parts. Here, they stand in one line.

And all of it runs on a single small computer. No sentence goes out into the world, and whatever is not meant for the assistant is forgotten at once.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 40 seconds and about 430 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **wake word** | the name with which you call the assistant |
| **speech recognition** | from the sound to the text |
| **intent** | what somebody wants, no matter how they say it |
| **fallback** | the slow way, if the quick one does not know what to do |
| **on-device** | everything stays on your own computer |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to understand a sentence of n letters | O(n), with a rule | O(n) | O(n), and one call of the language model |
| Right deeds for thirty strangers | in a quiet room: 29 | next to a running tap: 29 | with a lot of noise: 27 |
| Space for the list | O(k) notes | O(k) | O(k) |

The voices are made by a program, and not by people, so that everything can be repeated. For real voices, you would need a larger ear, trained with thousands of hours of speech. The line of parts stays the same.

## The code

From [nora.py](nora.py):

```python
class Nora:
    """Everything one after the other: ear, dictionary, name, rule or thinking, tool, mouth."""

    def __init__(self, ear: Ear) -> None:
        self.ear, self.kitchen, self.thought = ear, Kitchen(), 0

    def hear(self, sound: np.ndarray, noise: float = 0.05) -> str:
        return correct(write_down(self.ear, [picture(sound, noise)])[0][0])

    def obey(self, heard: str) -> str:
        """Only listens if somebody says her name first. Everything else is none of her business, and is forgotten at once."""
        words = heard.split()
        if not words or words[0] != "nora":
            return ""
        plan = by_rule(words[1:])
        if plan is None:
            self.thought += 1
            plan = by_thinking(" ".join(words[1:]))
        return self.kitchen.use(*plan)
```

```python
def hear(self, sound: np.ndarray, noise: float = 0.05) -> str:
    return correct(write_down(self.ear, [picture(sound, noise)])[0][0])
```

```python
def obey(self, heard: str) -> str:
    """Only listens if somebody says her name first. Everything else is none of her business, and is forgotten at once."""
    words = heard.split()
    if not words or words[0] != "nora":
        return ""
    plan = by_rule(words[1:])
    if plan is None:
        self.thought += 1
        plan = by_thinking(" ".join(words[1:]))
    return self.kitchen.use(*plan)
```

```python
def by_rule(words: list[str]) -> tuple[str, str] | None:
    """The quick way. Most sentences in a kitchen are always the same, and nobody has to think about them."""
    words = [w for w in words if w not in ("please", "a", "for", "me", "some")]
    match words:
        case ["timer", n] | ["timer", n, "minutes"] if n in NUMBERS:
            return "timer", n
        case ["note", what] if what not in ("notes", "note", "list"):
            return "note", what
        case ["list", "all", "notes"] | ["list", "notes"]:
            return "list", ""
        case ["lamp", ("on" | "off") as how]:
            return "lamp", how
        case ["is", "it", "late"]:
            return "clock", ""
    return None
```

```python
def by_thinking(sentence: str) -> tuple[str, str]:
    """The slow way: the language model chooses a tool, and fills in the form."""
    form = {
        "type": "object",
        "properties": {"tool": {"enum": list(TOOLS)}, "about": {"type": "string", "maxLength": 40}},
        "required": ["tool", "about"],
    }
    rules = (
        "You are Nora, a helper in a kitchen. Choose a tool for what you have heard.\n" + "\n".join(f"{k}: {v}" for k, v in TOOLS.items()) + EXAMPLES
    )
    try:
        a = json.loads(text(sentence, rules, 60, form))
        if a["tool"] == "answer":  # a second look, now without all the tools in its head
            a["about"] = text(sentence, "Answer with one single word.", 12)
    except json.JSONDecodeError, urllib.error.URLError, TimeoutError:
        return "answer", "please say that again"
    return a["tool"], a["about"].strip().lower().rstrip(".")
```

```python
def use(self, tool: str, about: str) -> str:
    """Does it, and says what has really happened."""
    if tool == "timer":
        n = NUMBERS.get(about, int(about) if about.isdigit() else 0)
        if not 1 <= n <= 60:
            return "for how many minutes?"
        self.timer = self.now + n
        return f"timer for {n} minutes"
    if tool == "note" and about:
        self.notes += [about] if about not in self.notes else []
        return f"{about} is on the list"
    if tool == "list":
        return "on the list: " + ", ".join(self.notes) if self.notes else "the list is empty"
    if tool == "lamp" and about in ("on", "off"):
        self.lamp = about == "on"
        return f"the lamp is {about}"
    if tool == "clock":
        return f"it is {self.now // 60 - 12} {self.now % 60}"
    return about if tool == "answer" and about else "please say that again"
```

```python
def aloud(reply: str) -> np.ndarray:
    """Nora's own voice. She only has sounds for some letters, so the others are replaced by similar ones."""
    names = {"1": "one", "9": "nine", "10": "ten", "40": "forty"}
    t = " ".join(names.get(w.strip(",:?"), w.strip(",:?")) for w in reply.lower().split())
    t = t.translate(
        str.maketrans({"h": None, "b": "p", "d": "t", "g": "k", "c": "k", "v": "f", "w": "u", "y": "i", "z": "s", "q": "k", "x": "s", "j": "i"})
    )
    r = np.random.default_rng(3)
    return say("".join(c for c in t if c.isalpha() or c == " "), {"pitch": 200.0, "mouth": 1.1, "speed": 0.95}, r)
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [nora.py](nora.py) | Nora hears, thinks, uses tools and speaks, and nothing of it ever leaves this computer. |
| [voice.py](voice.py) | The ear and the mouth of the assistant: the speech recognition from the chapter about sound, with the words of a kitchen. |
| [demo.py](demo.py) | Follows an evening in a kitchen with an assistant who only listens when she is called. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_nora.py](test_nora.py) | Tests of Nora. Her ear is trained only once for all of them. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Sending every sentence to the language model | Most of them are always the same. A rule is quicker, and it is never in a creative mood. |
| Practising only in a quiet room | In a kitchen, something is always sizzling. Practise with noise as well. |
| Saying what was planned, instead of what has happened | The answer has to come from the tool, or else she says done, and the lamp is still on |

## When to use it, and when not

- **Yes:** When your hands are full, for people who cannot see well, and wherever nothing may leave the house
- **No:** For things that cannot be undone, unless she asks once more before she does them

## Try it yourself

1. Somebody says: lamp off, without her name. What happens?

   <details><summary>Answer</summary>

   Nothing. She only listens if her name comes first.

   </details>

2. Why is there a rule for the timer, although the language model could do it as well?

   <details><summary>Answer</summary>

   It is quicker, always the same, and it works even if no language model is running.

   </details>

3. All milk is off. What did the model make of that?

   <details><summary>Answer</summary>

   It wrote milk on the shopping list, although nobody had asked for it in so many words.

   </details>

## Sources

- Coucke and others, *Snips Voice Platform: an Embedded Spoken Language Understanding System for Private-by-Design Voice Interfaces*, 2018.

---

Putting it together. [All projects](../../index.md)
