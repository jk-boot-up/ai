# Measuring a Classifier

**A smoke alarm that never rings is right in 98 of 100 nights. So being right is not enough.**

![precision, and recall](docs/images/two-better-questions.svg)

"Our model is 98% accurate" can be worth nothing. If something is rare, like a fire, an illness or a fraud, a program that never says yes is nearly always right, and completely useless.

There are two better questions. Of all alarms, how many were real? And of all fires, how many were found? You cannot have both at their best, so somebody has to decide which mistake is worse.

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
| **accuracy** | the share of right answers |
| **precision** | of all alarms, how many were real? |
| **recall** | of all fires, how many were found? |
| **confusion matrix** | the four counts: found, missed, false alarm, calm |
| **F1** | one number for precision and recall, only high if both are high |
| **ROC curve** | fires found against false alarms, for every possible limit |
| **AUC** | the area under it: 0.5 is guessing, 1 is perfect |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to count, n nights | O(n) | O(n) | O(n) |
| Time for all limits at once | O(n log n) | O(n log n) | O(n log n) |
| Space | O(1) | O(n) | O(n) |

## The code

From [alarm.py](alarm.py):

```python
@dataclass(frozen=True)
class Counts:
    """found: fire and alarm. false_alarm: no fire, but alarm. missed: fire, but no alarm. calm: neither."""

    found: int
    false_alarm: int
    missed: int
    calm: int

    @property
    def right(self) -> float:
        """Accuracy: the share of right answers. It misleads when fires are rare."""
        return (self.found + self.calm) / (self.found + self.false_alarm + self.missed + self.calm)

    @property
    def precision(self) -> float:
        """Of all alarms, how many were real?"""
        return self.found / (self.found + self.false_alarm) if self.found + self.false_alarm else 0.0

    @property
    def recall(self) -> float:
        """Of all fires, how many were found?"""
        return self.found / (self.found + self.missed) if self.found + self.missed else 0.0

    @property
    def f1(self) -> float:
        """One number for both, which is only high if both are high."""
        return 2 * self.precision * self.recall / (self.precision + self.recall) if self.found else 0.0
```

```python
def count(smoke: list[float], fire: list[bool], limit: float) -> Counts:
    """The alarm rings when there is at least `limit` smoke."""
    rings = [s >= limit for s in smoke]
    pairs = list(zip(rings, fire, strict=True))
    return Counts(pairs.count((True, True)), pairs.count((True, False)), pairs.count((False, True)), pairs.count((False, False)))
```

```python
def roc(smoke: list[float], fire: list[bool]) -> list[tuple[float, float]]:
    """For every possible limit: the share of false alarms among quiet nights, and the share of fires found. O(n log n)."""
    fires, quiet = sum(fire), len(fire) - sum(fire)
    points, found, wrong, before = [(0.0, 0.0)], 0, 0, None
    for s, f in sorted(zip(smoke, fire, strict=True), reverse=True):
        if s != before and before is not None:
            points.append((wrong / quiet, found / fires))
        found, wrong, before = found + f, wrong + (not f), s
    return [*points, (1.0, 1.0)]
```

```python
def area(points: list[tuple[float, float]]) -> float:
    """The area under this curve: the chance that a fire has more smoke than a quiet night. 0.5 is guessing, 1 is perfect."""
    return sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in zip(points, points[1:], strict=False))
```

```python
def cheapest(smoke: list[float], fire: list[bool], missed: float, false_alarm: float) -> float:
    """The limit with the smallest total damage."""
    def damage(limit: float) -> float:
        c = count(smoke, fire, limit)
        return c.missed * missed + c.false_alarm * false_alarm
    return min([*sorted(set(smoke)), max(smoke) + 1], key=damage)
```

| File | What is in it |
| --- | --- |
| [alarm.py](alarm.py) | How good is a smoke alarm? Four counts, and the measures that are made of them. |
| [demo.py](demo.py) | Follows the inventor of a smoke alarm, who has to decide how sensitive it shall be. |
| [test_alarm.py](test_alarm.py) | Tests of the four counts and the measures, with small cases by hand. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reporting only the accuracy | Always say how rare the thing is, and give precision and recall |
| Choosing the limit on the nights of the exam | Choose it on other nights, or you fool yourself |
| Maximising F1 without thinking | It treats both mistakes as equally bad. For a smoke alarm they are not. |
| Comparing the precision of two towns | Where fires are rarer, precision falls, even with the same alarm |

## When to use it, and when not

- **Yes:** Every question with yes or no, above all when yes is rare
- **No:** Amounts such as prices: measure how far off they are

## Try it yourself

1. An alarm rings every night. What are its precision and recall?

   <details><summary>Answer</summary>

   Recall 100%, precision about 2%, the share of nights with a fire.

   </details>

2. Spam filter: which mistake is worse?

   <details><summary>Answer</summary>

   A good mail in the spam folder. So you want high precision, and accept some spam.

   </details>

3. With limit 5, how many false alarms come for each real one?

   <details><summary>Answer</summary>

   240 for 109, so a little more than two.

   </details>

## Sources

- Fawcett, *An Introduction to ROC Analysis*, 2006.
- The nights are made up.

## The same, written in another way

- [05-measuring-a-classifier-v2](../05-measuring-a-classifier-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
