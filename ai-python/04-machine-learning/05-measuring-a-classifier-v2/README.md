# Measuring a Classifier with scikit-learn

**Quiet, toast or fire: one table shows who is mistaken for whom, and rare fires need the right measure.**

![each row is one kind of night](docs/images/quiet-toast-or-fire.svg)

With three kinds of nights there are nine boxes to count, not four. The library counts them, and a single table shows which kinds are mistaken for each other.

The project then does what is often done wrong: it chooses the limit on separate nights, and it shows why one popular measure looks wonderful even when fires are extremely rare.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 150 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **confusion matrix** | rows say what it was, columns say what the model said |
| **macro average** | every kind counts the same, no matter how rare it is |
| **average precision** | the area under precision and recall; it shows honestly how hard rare things are |
| **class weight** | how much one example counts while learning |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to measure, n nights | O(n) | O(n log n) for the curves | O(n log n) |
| Space | O(kinds²) | O(n) | O(n) |
| The ROC area for very rare things | both curves are high | the ROC area looks better than life | 0.999 with a thousand false alarms for each fire |

## The code

From [alarm.py](alarm.py):

```python
def table(truth: np.ndarray, said: np.ndarray) -> np.ndarray:
    """Rows are what it was, columns are what the model said."""
    return confusion_matrix(truth, said, labels=range(len(KINDS)))
```

```python
def limit_for(chances: np.ndarray, truth: np.ndarray, recall: float) -> float:
    """The highest limit that still finds this share of the fires."""
    _, found, limits = precision_recall_curve(truth, chances)
    return float(limits[np.flatnonzero(found[:-1] >= recall)[-1]])
```

```python
def summary(chances: np.ndarray, truth: np.ndarray) -> tuple[float, float]:
    """The area under both curves: fires found against false alarms, and precision against recall."""
    return float(roc_auc_score(truth, chances)), float(average_precision_score(truth, chances))
```

```python
def model(balanced: bool = False) -> LogisticRegression:
    """With `balanced`, a rare fire counts as much as all the quiet nights together."""
    return LogisticRegression(class_weight="balanced" if balanced else None, max_iter=1000)
```

| File | What is in it |
| --- | --- |
| [alarm.py](alarm.py) | Measuring with scikit-learn: tables for several answers, rare cases, and a limit chosen on separate data. |
| [demo.py](demo.py) | Follows an alarm that can tell a fire from burnt toast, and is tested as it should be. |
| [test_alarm.py](test_alarm.py) | Tests of the library form. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reading the table the wrong way round | In scikit-learn, rows are the truth, and columns are the answers |
| Choosing the limit on the exam | Use a pile of its own for that |
| Only the ROC area for rare things | Look at precision and recall as well |
| Balanced weights, and then trusting the chances | They make fires look more common than they are. The chances are no longer honest. |

## When to use it, and when not

- **Yes:** Several kinds, rare kinds, and any model before it goes into real use
- **No:** One single number for everything: always look at the table once

## Try it yourself

1. How many fires were taken for toast?

   <details><summary>Answer</summary>

   54. These are the most dangerous mistakes in the table.

   </details>

2. Why is the limit only 3%?

   <details><summary>Answer</summary>

   Because fires are rare, a chance of 3% is already far more than usual.

   </details>

3. Fires become ten times rarer. What happens to the ROC area and to the precision?

   <details><summary>Answer</summary>

   The area stays the same, and the precision falls a lot: the same false alarms, but fewer real ones.

   </details>

## Sources

- Saito and Rehmsmeier, *The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets*, 2015.

## The same, written in another way

- [05-measuring-a-classifier-v1](../05-measuring-a-classifier-v1): by hand

---

Machine learning. [All projects](../../index.md)
