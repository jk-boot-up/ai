# Fine Tune or Retrieve

**Explain it, show examples, or train? The same task, solved in three ways, and the smallest one wins. But only until the colours are exchanged.**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![a small specialist beats the large all-rounder](docs/images/train-a-small-layer.svg)

If a model does not know your own rules, there are three ways out. You can write them down each time. You can look up similar cases and show them. Or you can train something for exactly this task.

Here, letters have to go into coloured trays, and only the people in the house know what the colours mean. You solve this in all three ways with small real models, compare what they cost, and then change the rules overnight.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **prompting** | writing the rules in front of every question |
| **retrieval** | looking up similar cases, and showing them |
| **fine-tuning** | training a finished model further, for one task |
| **classification head** | a small layer on top of a finished model |
| **maintenance** | what has to be done when something changes |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| To read for each letter | only the letter, if it is trained | the rules as well | several examples as well |
| Time to train with n letters | O(n) | O(n) | O(n), many times over |
| After a change of the rules | rewrite one line | relabel the examples | relabel, and train again |

The answers and the places really come from two small open models on a laptop, and are kept in the file answers.json. The trained part is a small layer on top of the map of meanings. A large language model would do better with the rules alone.

## The code

From [post.py](post.py):

```python
def without_help(letter: str) -> tuple[str, int]:
    return tray([{"role": "system", "content": START}, {"role": "user", "content": letter}])
```

```python
def with_rules(letter: str, rules: dict[str, str] = RULES) -> tuple[str, int]:
    """Writes what each colour stands for in front of the letter."""
    return tray([{"role": "system", "content": f"{START}\n" + "\n".join(f"{c}: {w}" for c, w in rules.items())}, {"role": "user", "content": letter}])
```

```python
def look_up(letter: str, n: int = 4, known: list[tuple[str, str]] = KNOWN) -> list[tuple[str, str]]:
    near = places([t for t, _ in known]) @ places([letter])[0]
    return [known[i] for i in near.argsort(kind="stable")[::-1][:n]]
```

```python
def with_examples(letter: str, known: list[tuple[str, str]] = KNOWN) -> tuple[str, int]:
    """Looks for the most similar letters that have already been sorted, and shows them to the model."""
    talk = [{"role": "system", "content": START}]
    for t, c in reversed(look_up(letter, known=known)):
        talk += [{"role": "user", "content": t}, {"role": "assistant", "content": f'{{"tray": "{c}"}}'}]
    return tray([*talk, {"role": "user", "content": letter}])
```

```python
class Trained:
    """A small layer on top of the finished map: 384 numbers in, five trays out. Only this layer is trained."""

    def __init__(self, known: list[tuple[str, str]] = KNOWN) -> None:
        self.layer = LogisticRegression(alpha=0.1, max_iter=1000).fit(places([t for t, _ in known]), [c for _, c in known])

    def __call__(self, letter: str) -> tuple[str, int]:
        return str(self.layer.predict(places([letter]))[0]), len(letter.split())
```

```python
def exam(way, letters: list[tuple[str, str]] = NEW) -> tuple[int, float]:
    """How many are right, and how much is read for one letter?"""
    got = [way(t) for t, _ in letters]
    return sum(g == c for (g, _), (_, c) in zip(got, letters, strict=True)), float(np.mean([n for _, n in got]))
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [post.py](post.py) | The same task, solved in three ways: rules in the prompt, similar examples looked up, or a small network that is trained. |
| [demo.py](demo.py) | Follows letters through a post room in which the trays only have colours. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_post.py](test_post.py) | Tests of the post room. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Training first, because it sounds more professional | Try a good prompt first. Often, that is enough, and it can be changed in a minute. |
| Using a language model for everything | For sorting into fixed trays, a tiny trained layer is quicker, cheaper, and here also better |
| Forgetting that training goes out of date | If the rules change, the trained part goes on with the old ones, and says nothing |

## When to use it, and when not

- **Yes:** Train if there are many cases, fixed answers, and rules that hardly ever change
- **No:** Do not train facts that change every week. Those belong in documents that are looked up.

## Try it yourself

1. With similar letters, 141 pieces are read for each letter, and with the trained layer 7. How many times as much is that?

   <details><summary>Answer</summary>

   About 20 times.

   </details>

2. The colours blue and red are exchanged. Why is the old layer still right in 11 of 20 cases?

   <details><summary>Answer</summary>

   The other three colours have stayed the same.

   </details>

3. Your shop has new prices every week. Train, or look up?

   <details><summary>Answer</summary>

   Look up. The price list is a document, and changes.

   </details>

## Sources

- Ovadia and others, *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*, 2023; Tunstall and others, *Efficient Few-Shot Learning Without Prompts*, 2022.

---

Building with models. [All projects](../../index.md)
