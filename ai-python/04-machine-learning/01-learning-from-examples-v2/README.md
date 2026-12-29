# Learning from Examples with scikit-learn

**Fit, predict, score: three words that work for every model. And five exams are fairer than one.**

![each pile is the exam once](docs/images/five-exams-are-fairer-than-one.svg)

scikit-learn is the toolbox of classic machine learning. Its great idea is that all models look the same from outside: `fit` learns from examples, `predict` answers questions, and `score` gives a mark. Whoever knows one of them knows them all.

This project uses it for the apples of the hand-written form, and adds something new. One exam can be lucky, so we hold five.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 3 seconds and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **X and y** | the table with what is known, and the column with the right answers |
| **fit** | learn from examples |
| **predict** | answer for new examples |
| **baseline** | a very simple answer that every real model has to beat |
| **cross-validation** | every pile is the exam once, and the marks are averaged |
| **stratify** | keep the share of good and bad the same in every pile |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one exam | one time fit | one time fit | one time fit |
| Time for five exams | five times fit | five times fit | five times fit: too much for very large models |
| Space | O(n) | O(n) | O(n) |
| How far one exam can be off | many examples: hardly | here: from 78% to 92% | a handful of examples: anything is possible |

## The code

From [exam.py](exam.py):

```python
def learners() -> dict:
    """Three models. Every model of the library has the same two methods: fit and predict."""
    return {"always the same": DummyClassifier(), "by heart": KNeighborsClassifier(n_neighbors=1), "a straight line": LogisticRegression()}
```

```python
def marks(X: np.ndarray, y: np.ndarray, seed: int = 0) -> dict[str, tuple[float, float]]:
    """For each model, the mark on what it has learned from, and on new apples."""
    X_train, X_new, y_train, y_new = train_test_split(X, y, test_size=0.25, random_state=seed, stratify=y)
    out = {}
    for name, model in learners().items():
        model.fit(X_train, y_train)
        out[name] = (float(model.score(X_train, y_train)), float(model.score(X_new, y_new)))
    return out
```

```python
def five_exams(model, X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Cross-validation: five piles, and each of them is the exam once."""
    return cross_val_score(model, X, y, cv=5)
```

| File | What is in it |
| --- | --- |
| [exam.py](exam.py) | The same exam with scikit-learn: split, fit, predict, score, and five exams in place of one. |
| [demo.py](demo.py) | Follows the apples again, with the library that most people use for this. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_exam.py](test_exam.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| No baseline | 90% sounds good. If 90% of all apples are good, it is worth nothing. |
| Looking for the best seed | Trying splits until the mark looks nice is cheating yourself |
| Preparing the data before the split | If the average of all rows is used, the exam has leaked. A later project shows how to do it right. |

## When to use it, and when not

- **Yes:** Small and medium tables
- **Yes:** Comparing several models quickly and fairly
- **No:** Pictures and texts in large numbers: neural networks are better there

## Try it yourself

1. Add a decision tree to the learners. What do you have to change elsewhere?

   <details><summary>Answer</summary>

   Nothing. It has fit and predict as well.

   </details>

2. Why does "always the same" get exactly 60%?

   <details><summary>Answer</summary>

   60% of these apples are of one kind, and that is all it ever says.

   </details>

3. When would you use ten exams in place of five?

   <details><summary>Answer</summary>

   With few examples: each time, more of them are left for learning. It takes twice as long.

   </details>

## Sources

- Pedregosa and others, *Scikit-learn: Machine Learning in Python*, 2011.

## The same, written in another way

- [01-learning-from-examples-v1](../01-learning-from-examples-v1): by hand

---

Machine learning. [All projects](../../index.md)
