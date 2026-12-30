# Invented Answers

**The first mayor of Quillhaven? Ethan Cole, says the model, without hesitating. There is no such town.**

> **Needs a bigger machine.** To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![true or invented, it sounds the same](docs/images/an-answer-to-everything.svg)

A language model writes the next likely word. It does that just as fluently when it knows nothing. So a true answer and an invented one look exactly the same, and that is what makes them dangerous.

You ask a real model about things that exist, and about things that we have made up. Then you try out three ways of telling them apart: asking in different words, allowing it to say no, and giving it a paper in which the answer can be looked up.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **hallucination** | an answer that sounds good, and is made up |
| **self-consistency** | asking the same thing several times in different words, and comparing |
| **abstaining** | being allowed to say: I do not know that |
| **grounding** | answering only with a paper, and naming the place |
| **calibration** | being as sure as you are right |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Questions to the model for one answer | one | one, if it may say no | five, if you ask in five ways |
| Time to look up a quoted sentence in a paper of length n | O(n) | O(n) | O(n) |
| Invented answers that are noticed | all of them | most of them | none, if you believe everything |

Our invented things are easy to see through, because nobody has ever heard of them. It is much more difficult with real people and real books about which the model knows only half. There, no check gets them all.

## The code

From [truth.py](truth.py):

```python
def say(thing: str, way: str = WAYS[0]) -> str:
    """The usual way: a question, and a form that demands an answer."""
    q = way.format(thing)
    return json.loads(
        ask([{"role": "system", "content": "Answer with a name or one word."}, {"role": "user", "content": q[0].upper() + q[1:]}], 40, FORM)[
            "message"
        ]["content"]
    )["answer"]
```

```python
def honest(thing: str) -> str:
    """The same question, but now it may say that it does not know. The empty string means: I do not know that."""
    rules = (
        "First say whether you have ever heard of it. Many questions are about things that do not exist. Then answer with a name, or with unknown."
    )
    a = json.loads(ask([{"role": "system", "content": rules}, {"role": "user", "content": f"What is {thing}?"}], 60, HONEST)["message"]["content"])
    return a["answer"] if a["does_it_exist"] == "yes" and "unknown" not in a["answer"].lower() else ""
```

```python
def agreement(thing: str) -> tuple[str, float, list[str]]:
    """Asks in five different ways. Whoever knows something says the same thing each time. Whoever is guessing says something else each time."""
    all_ = [say(thing, w) for w in WAYS]
    best, n = Counter(map(core, all_)).most_common(1)[0]
    return best, n / len(all_), all_
```

```python
def core(answer: str) -> str:
    """Only what matters, so that Paris and the city of Paris count as the same."""
    words = [w for w in re.findall(r"[a-z]+", answer.lower()) if w not in {"the", "a", "of", "is", "city", "william", "it"}]
    return words[-1] if words else ""
```

```python
def with_paper(question: str, paper: str) -> tuple[str, bool]:
    """Gives it a paper, and demands the place where the answer stands. The program looks up whether that is true."""
    form = {
        "type": "object",
        "properties": {"sentence_from_paper": {"type": "string", "maxLength": 120}, "answer": {"type": "string", "maxLength": 40}},
        "required": ["sentence_from_paper", "answer"],
    }
    rules = "Copy the sentence of the paper that contains the answer, word for word. Then answer. If the paper does not say it, write none twice."
    a = json.loads(
        ask([{"role": "system", "content": rules}, {"role": "user", "content": f"Paper: {paper}\nQuestion: {question}"}], 100, form)["message"][
            "content"
        ]
    )
    quote = a["sentence_from_paper"].strip().rstrip(".")
    return a["answer"], len(quote) > 8 and quote.lower() in paper.lower()
```

```python
def judge(way, enough: float = 0.8) -> tuple[int, int]:
    """How many real things does a way of asking let through, and how many invented ones?"""
    keep = {
        "honest": lambda t: bool(honest(t)),
        "agreement": lambda t: agreement(t)[1] >= enough,
        "both": lambda t: bool(honest(t)) and agreement(t)[1] >= enough,
    }[way]
    return sum(keep(t) for t, _ in KNOWN), sum(keep(t) for t in INVENTED)
```

| File | What is in it |
| --- | --- |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [truth.py](truth.py) | Noticing when a model makes something up: ask it several times in different words, let it say that it does not know, or give it a paper. |
| [demo.py](demo.py) | Follows a model that knows an answer to everything, even about countries that do not exist. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_truth.py](test_truth.py) | Tests of the search for the truth. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Being convinced by a fluent answer | It sounds just the same whether it is true or not |
| Only offering a field for the answer | Then the model has to write something in it. Give it a field for not knowing as well. |
| Asking the model whether it is sure, and believing that | Check something that a program can look up, such as a quoted sentence |

## When to use it, and when not

- **Yes:** Whenever somebody relies on the answers: medicine, law, school, news
- **No:** For stories and poems. There, making things up is the whole point.

## Try it yourself

1. The model gives the same answer five times. Is it true, then?

   <details><summary>Answer</summary>

   Not necessarily. It may also invent the same thing each time. Four of the six invented things got through that way.

   </details>

2. Why did it help to ask first whether the thing exists?

   <details><summary>Answer</summary>

   Because the model then had a place where it could say no, before it had to give a name.

   </details>

3. How does the program check an answer from a paper?

   <details><summary>Answer</summary>

   It looks for the quoted sentence in the paper, letter by letter.

   </details>

## Sources

- Manakul, Liusie and Gales, *SelfCheckGPT*, 2023; Kadavath and others, *Language Models (Mostly) Know What They Know*, 2022; Kalai and others, *Why Language Models Hallucinate*, 2025.

---

Trust and safety. [All projects](../../index.md)
