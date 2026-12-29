# Logistic Regression with scikit-learn

**Stays, changes the plan, or leaves: one chance for each answer, and a check whether the chances are honest.**

![one chance for each answer](docs/images/a-little-contest.svg)

Life rarely has only two answers. With three or three thousand of them, the model works out one number for each, and turns all these numbers into chances that add up to one. This step is called softmax, and it is the very last step in every language model: there, the answers are the next words.

This project also checks something that is often forgotten: when the model says 70%, does it happen in 70% of the cases?

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 130 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **softmax** | turns one number for each answer into chances that add up to 1 |
| **multiclass** | more than two possible answers |
| **logit** | the number before softmax |
| **calibration** | how honest the chances are: does 70% happen in 70 of 100 cases? |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer, k facts and c answers | O(k · c) | O(k · c) | O(k · c) |
| Time to learn | a few dozen rounds | O(rounds · n · k · c) | without a common scale: many rounds, and a warning |
| Space | O(k · c) | O(k · c) | O(n · k) |

## The code

From [leaving.py](leaving.py):

```python
def model() -> Pipeline:
    """Bring all columns to one scale, then learn. One set of weights for each answer."""
    return make_pipeline(StandardScaler(), LogisticRegression())
```

```python
def softmax(z: np.ndarray) -> np.ndarray:
    """Turns one number for each answer into chances that add up to 1."""
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)
```

```python
def honesty(chances: np.ndarray, truth: np.ndarray, groups: int = 5) -> list[tuple[float, float, int]]:
    """For customers with about the same chance: what was said, what happened, and how many they are."""
    out = []
    for low in np.arange(groups) / groups:
        inside = (chances >= low) & (chances < low + 1 / groups + (low == 1 - 1 / groups))
        if inside.any():
            out.append((float(chances[inside].mean()), float(truth[inside].mean()), int(inside.sum())))
    return out
```

| File | What is in it |
| --- | --- |
| [leaving.py](leaving.py) | Leaving customers with scikit-learn: chances, three possible answers, and how honest the chances are. |
| [demo.py](demo.py) | Follows the telephone company again, now with three possible answers for each customer. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_leaving.py](test_leaving.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Reading the warning "did not converge" and moving on | Bring the columns to one scale, or allow more rounds |
| Numbering the answers and predicting the number | Leaves is not three times stays. The answers are kinds, not amounts. |
| Trusting chances without a check | Some models are far too sure of themselves. Compare what they say with what happens. |

## When to use it, and when not

- **Yes:** Several kinds of answers, and chances that people will act on
- **No:** Several answers can be true at once: then use one yes or no model for each

## Try it yourself

1. What does softmax make of three equal numbers?

   <details><summary>Answer</summary>

   One third for each.

   </details>

2. What happens to the chances if you add 10 to all three numbers?

   <details><summary>Answer</summary>

   Nothing. Only the differences count.

   </details>

3. The model is right in 68% of the cases. Why not more?

   <details><summary>Answer</summary>

   The customers themselves are partly unpredictable. Even the rule that made the data would not be much better.

   </details>

## Sources

- Bridle, *Probabilistic Interpretation of Feedforward Classification Network Outputs*, 1990, gave softmax its name.

## The same, written in another way

- [04-logistic-regression-v1](../04-logistic-regression-v1): by hand

---

Machine learning. [All projects](../../index.md)
