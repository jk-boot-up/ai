# Evaluation

**A language model marks the answers of a help desk. That is quick and cheap. But who marks the examiner?**

> **Needs a bigger machine.** To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first.

![a stopped clock is right twice a day](docs/images/an-examiner-with-a-feeling.svg)

Nobody can read thousands of answers by hand. So people let a language model mark them. That can work well, but only if you know its weaknesses.

Here, a small real model marks twenty answers that a person has marked before. You compare the two, give the examiner the solution, and find out that it has a favourite place. The statistics come ready-made from a library.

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
| **LLM as a judge** | a language model marks the answers |
| **reference answer** | the solution, which lies next to it |
| **Cohen's kappa** | how far two examiners agree beyond pure chance |
| **position bias** | the place counts more than the content |
| **binomial test** | how often would a coin do the same? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls for n answers | O(n) | O(n) | O(2n), if each pair is shown both ways round |
| Work for a person | a few dozen answers, once | a sample now and then | everything, if the examiner is no good |
| Space | O(n) | O(n) | O(n) |

The marks really come from a small open model on a laptop, and are kept in the file answers.json. Larger models are better examiners, but they, too, have favourite places.

## The code

From [judge.py](judge.py):

```python
def by_feeling(question: str, want: str, got: str) -> bool:
    """The examiner does not know what should come out."""
    return (
        json.loads(text(f"Question of a customer: {question}\nAnswer of the shop: {got}\n\nIs this answer right or wrong?", "", 20, FORM))["verdict"]
        == "right"
    )
```

```python
def with_the_solution(question: str, want: str, got: str) -> bool:
    """The examiner has the solution next to it, and only has to compare."""
    rules = (
        "You mark an exam. The answer is right if it means the same as the solution, even in other words. It is wrong if it says something different."
    )
    return json.loads(text(f"Question: {question}\nSolution: {want}\nAnswer: {got}", rules, 20, FORM))["verdict"] == "right"
```

```python
def marks(examiner) -> list[bool]:
    return [examiner(q, w, g) for q, w, g, _ in ANSWERS]
```

```python
def agreement(a: list[bool], b: list[bool]) -> float:
    """How far two examiners agree beyond pure chance: 0 is chance, and 1 is complete."""
    return float(cohen_kappa_score(a, b))
```

```python
def prefers_first(a: str, b: str) -> bool:
    form = {"type": "object", "properties": {"better": {"enum": ["A", "B"]}}, "required": ["better"]}
    return json.loads(text(f"Which answer to a customer is better?\nA: {a}\nB: {b}", "", 20, form))["better"] == "A"
```

```python
def by_place() -> tuple[int, int]:
    """Shows each pair twice, the second time the other way round. How often does A win, and how often does the same answer win both times?"""
    both = [(prefers_first(a, b), prefers_first(b, a)) for a, b in PAIRS]
    return sum(x + y for x, y in both), sum(x != y for x, y in both)
```

```python
def luck(only_new: int, only_old: int) -> float:
    """The same question as in the version by hand, ready-made: how often would a coin make a difference as large as this?"""
    return float(binomtest(only_new, only_new + only_old).pvalue)
```

| File | What is in it |
| --- | --- |
| [judge.py](judge.py) | Knowing whether a change made it better: ready-made statistics, and a language model as the examiner, who is examined as well. |
| [model.py](model.py) | Asks small models at home, and keeps their answers on a tape, so that everything also runs without them. LIVE=1 asks them again. |
| [demo.py](demo.py) | Follows twenty answers to an examiner that is a language model itself. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_judge.py](test_judge.py) | Tests of the examiner. They use the recorded answers. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Trusting an examiner whom nobody has examined | Mark some answers yourself first, and compare |
| Only counting how often they agree | With as many right as wrong answers, one who always says wrong is right half the time |
| Comparing two answers in only one order | Swap them, and only count a win if it stays a win |

## When to use it, and when not

- **Yes:** If there are many answers in ordinary language, and the solutions are known
- **No:** If a rule can decide it: a number, a date, one word. A rule is free, and always strict.

## Try it yourself

1. An examiner says wrong every time. Half of the answers are right. How often does it agree with a person, and how much is that worth?

   <details><summary>Answer</summary>

   In half the cases, and it is worth nothing. The agreement beyond chance is zero.

   </details>

2. The second place wins 13 of 16 times. What do you do?

   <details><summary>Answer</summary>

   Show each pair both ways round, and only count it if the same answer wins twice.

   </details>

3. Only the new one is right 12 times, and only the old one 8 times. What do you say to your boss?

   <details><summary>Answer</summary>

   That may well be luck. More questions are needed.

   </details>

## Sources

- Zheng and others, *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, 2023; Cohen, *A Coefficient of Agreement for Nominal Scales*, 1960.

## The same, written in another way

- [11-evaluation-v1](../11-evaluation-v1): by hand

---

Building with models. [All projects](../../index.md)
