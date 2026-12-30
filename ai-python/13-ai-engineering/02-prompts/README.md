# Prompts

**The same model, and the same twenty-four letters. Once it gets none right, and once twenty-one. The only difference is how it was asked.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![watch how it is done, and then do it](docs/images/show-how-it-is-done.svg)

A prompt is what you write to a model. A good one does not need any magic words. It says what is to be done, which answers are possible, and what they mean, and it shows a few examples. Just as you would explain it to a new colleague.

Here, a small real model sorts letters to a shop into four trays. You ask it in four ways, and count what comes out.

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
| **prompt** | everything that you write to a model |
| **instruction** | what is to be done, and what the answer should look like |
| **few-shot** | showing a few solved examples first |
| **system message** | the rules, which stand before the conversation |
| **evaluation** | counting how many are right, and not trusting your feeling |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one letter, p pieces in the prompt | O(p) | O(p) | O(p) |
| Cost for n letters | O(n · p) | O(n · p) | O(n · p) |
| Right answers | clear words, good examples: nearly all | clear, but without explanation: some | in a hurry: none can be used |

The answers really come from a small open model on a laptop. They are kept in the file answers.json, so the project also runs without it. A large model is right more often even with a poor prompt, but it gets better with a good one, too.

## The code

From [model.py](model.py):

```python
def ask(talk: list[dict], most: int = 200, form: dict | None = None) -> str:
    """The next message in a conversation. With `form`, the model can only write what fits into this form."""
    body = {"model": NAME, "messages": talk, "stream": False, "think": False, "options": {"temperature": 0, "seed": 1, "num_ctx": 2048, "num_predict": most}}
    if form:
        body["format"] = form
    mark = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:16]
    if mark not in known or os.environ.get("LIVE") == "1":
        with urllib.request.urlopen(urllib.request.Request(ADDRESS, json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=120) as r:
            known[mark] = json.load(r)["message"]["content"].strip()
        TAPE.write_text(json.dumps(known, indent=1, ensure_ascii=False))
    return known[mark]
```

From [letters.py](letters.py):

```python
def bad(letter: str) -> list[dict]:
    """In a hurry: nobody would know what is wanted."""
    return [{"role": "user", "content": f"What is this? {letter}"}]
```

```python
def clear(letter: str) -> list[dict]:
    """Says what is to be done, which answers are possible, and what the answer should look like."""
    return [
        {
            "role": "user",
            "content": f"Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order.\n\nLetter: {letter}",
        }
    ]
```

```python
def explained(letter: str) -> list[dict]:
    """Also says what each word means, as one would tell a new colleague."""
    rules = (
        "You sort letters to a shop. Answer with exactly one word.\ncomplaint: something went wrong, even if it is put as a question or sounds friendly\n"
        "question: the customer wants to know something\npraise: the customer is happy\norder: the customer wants to buy something"
    )
    return [{"role": "system", "content": rules}, {"role": "user", "content": letter}]
```

```python
def with_examples(letter: str) -> list[dict]:
    """And shows how it is done, with four letters that are not in the test."""
    shown = [
        ("Wonderful, the wrong size again.", "complaint"),
        ("Are the cups safe for the dishwasher?", "question"),
        ("The best shop in town.", "praise"),
        ("Two of the small baskets for me.", "order"),
    ]
    talk = explained(letter)[:1]
    for text, tray in shown:
        talk += [{"role": "user", "content": text}, {"role": "assistant", "content": tray}]
    return [*talk, {"role": "user", "content": letter}]
```

```python
def tray(answer: str) -> str | None:
    """Can a program do anything with this answer? Only if it is exactly one of the four words."""
    word = answer.strip().strip(".").lower()
    return word if word in TRAYS else None
```

```python
def exam(way: Callable[[str], list[dict]]) -> tuple[int, int, list[tuple[str, str]]]:
    """How many answers can be used, how many are right, and which letters went wrong?"""
    got = [(letter, tray(ask(way(letter), 40)), right) for letter, right in LETTERS]
    return sum(g is not None for _, g, _ in got), sum(g == r for _, g, r in got), [(letter, g) for letter, g, r in got if g != r]
```

```python
def words(way: Callable[[str], list[dict]]) -> int:
    """How much has to be read for one letter?"""
    return sum(len(m["content"].split()) for m in way(LETTERS[0][0]))
```

| File | What is in it |
| --- | --- |
| [letters.py](letters.py) | The same question, asked badly and well: letters to a shop are to be sorted into four trays. |
| [model.py](model.py) | Asks a small model at home, and keeps its answers on a tape, so that everything also runs without it. LIVE=1 asks it again. |
| [demo.py](demo.py) | Follows a letter to a model that is asked in four different ways. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_letters.py](test_letters.py) | Tests of the letters. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trying one letter, and being happy | Always ask for a whole set of examples whose answers you know |
| Taking the examples from the exam | Then you measure what you have given away yourself |
| Writing longer and longer rules | Three good examples often say more than a page of rules, and every word costs something, each time |

## When to use it, and when not

- **Yes:** Before you think about a larger model, or about training: a better question is cheaper
- **No:** If a prompt has fifty exceptions: then divide the task, or use a program for a part of it

## Try it yourself

1. The way with examples has 77 words, and the clear one 21. How much more is read for 1,000 letters?

   <details><summary>Answer</summary>

   56,000 words.

   </details>

2. Why does a letter count as wrong if the answer is a whole sentence?

   <details><summary>Answer</summary>

   The program that follows can only use one of the four words.

   </details>

3. Which example would you add for the letter: is this what you call careful packing?

   <details><summary>Answer</summary>

   Another complaint that is put as a question, but not this letter itself.

   </details>

## Sources

- Brown and others, *Language Models are Few-Shot Learners*, 2020; Zhao and others, *Calibrate Before Use*, 2021.

---

Building with models. [All projects](../../index.md)
