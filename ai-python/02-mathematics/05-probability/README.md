# Probability

**A good test says that you are ill. How sure is that? Most people, and many doctors, guess wrong.**

![four groups, and everybody is in one of them](docs/images/count-a-thousand-people.svg)

Probability is a number for how sure we are, from zero for never to one for always. This project answers one question that almost everybody gets wrong the first time: a good test is positive, so how likely is the illness?

The secret is to count people in place of percentages. What comes out is the rule of Bayes: start with what you knew before, and change it when something new is seen. Spam filters, medical programs and the thinking of many AI systems are built on it.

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
| **probability** | a number from 0 (never) to 1 (always) |
| **prior** | what you believe before you see anything new: 1 in 100 is ill |
| **posterior** | what you believe afterwards |
| **false alarm, or false positive** | the test says yes, and the truth is no |
| **miss, or false negative** | the test says no, and the truth is yes |
| **the rule of Bayes** | of all cases that look like this, how many are really it? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time with the rule | O(1) | O(1) | O(1) |
| Time by trying n people | O(n) | O(n) | O(n), and rare things need very many |
| Space | O(1) | O(1) | O(1) |
| What a positive test means | common illness: 83% | 1 in 100 is ill: 9% | 1 in 1,000 is ill: 1% |

## The code

From [chances.py](chances.py):

```python
@dataclass(frozen=True)
class Checkup:
    """How common an illness is, how many ill people the test finds, and how many healthy ones it alarms for nothing."""

    ill: float
    found: float
    false_alarm: float
```

```python
def count_people(test: Checkup, people: int) -> dict[str, float]:
    """Sorts people into the four groups that every yes or no test has."""
    ill = people * test.ill
    healthy = people - ill
    return {"ill and found": ill * test.found, "ill and missed": ill * (1 - test.found),
            "healthy but alarmed": healthy * test.false_alarm, "healthy and calm": healthy * (1 - test.false_alarm)}
```

```python
def ill_if_positive(test: Checkup) -> float:
    """The rule of Bayes: of all positive tests, how many come from ill people? 0 if nobody is ever positive."""
    from_ill = test.ill * test.found
    from_healthy = (1 - test.ill) * test.false_alarm
    return from_ill / (from_ill + from_healthy) if from_ill + from_healthy else 0.0
```

```python
def try_it_out(test: Checkup, people: int, seed: int) -> float:
    """Tests made-up people one by one, and returns how many of the positive ones are ill. O(people)."""
    rng = random.Random(seed)
    positive = really_ill = 0
    for _ in range(people):
        ill = rng.random() < test.ill
        if rng.random() < (test.found if ill else test.false_alarm):
            positive += 1
            really_ill += ill
    return really_ill / positive if positive else 0.0
```

| File | What is in it |
| --- | --- |
| [chances.py](chances.py) | How sure is a positive test? Counting people, the rule of Bayes, and trying it out. |
| [demo.py](demo.py) | Follows a person with a positive test, and finds out how worried they should be. |
| [test_chances.py](test_chances.py) | Tests of the rule of Bayes against counting and against trying it out. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reading "finds 90% of the ill" as "90% of the positive are ill" | These are two different questions. Count a thousand people, and you see it. |
| Forgetting how rare something is | Always ask first: how common is it at all? |
| Trying it out with a hundred people | Rare things hardly ever happen in a small number. Take many more. |

## When to use it, and when not

- **Yes:** Tests, spam filters, alarms, fraud: all questions with yes or no
- **Yes:** Changing your mind step by step when something new is seen
- **No:** When nobody knows how common something is: then say so, and show the answer for several values

## Try it yourself

1. What does a negative test mean here?

   <details><summary>Answer</summary>

   Of 1000 people, 1 is ill and missed, and about 901 are healthy and calm. So the chance to be ill is about 1 in 900.

   </details>

2. Which is better for a rare illness: finding 99% of the ill, or alarming only 1% of the healthy?

   <details><summary>Answer</summary>

   Fewer false alarms. With 1%, a positive test means almost 48%; with 99% found, only 10%.

   </details>

3. The tests of one person are not independent, because the same thing disturbs both. What does that change?

   <details><summary>Answer</summary>

   Another positive test then says much less. The rule for two tests is only right if they are independent.

   </details>

## Sources

- Bayes, *An Essay towards solving a Problem in the Doctrine of Chances*, 1763.
- The illness and the test are made up.

---

The mathematics. [All projects](../../index.md)
