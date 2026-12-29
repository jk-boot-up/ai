# Mixture Models with scikit-learn

**When will the geyser erupt again? Two clouds in a notebook know the answer.**

![after a long eruption, the wait is longer](docs/images/short-and-long.svg)

With the library, the bells become clouds in two or more dimensions. They may be long and slanted, which k-means cannot do.

The project also answers two questions that come up in every such task. How many clouds are there really? And how do I notice that something fits into none of them?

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
| **Gaussian mixture** | a mixture of bell-shaped clouds |
| **covariance** | the shape of a cloud: how wide, how long, and how slanted |
| **BIC** | how badly the model fits, plus a price for each number that it needs; lower is better |
| **density** | how likely values like this one are |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n values, k clouds, d columns, r rounds | O(n · k · d²) | O(n · k · d² · r) | plus O(k · d³) in each round |
| Space | O(n · k) | O(n · k + k · d²) | many columns: d² numbers for each cloud |
| Quality | clouds that are really shaped like bells | slanted and overlapping ones | too few examples for the shape of the clouds |

## The code

From [mixture.py](mixture.py):

```python
def mixture(X: np.ndarray, clouds: int, seed: int = 0) -> GaussianMixture:
    return GaussianMixture(clouds, n_init=5, random_state=seed).fit(X)
```

```python
def best_number(X: np.ndarray, most: int = 6) -> dict[int, float]:
    """BIC: how badly the model fits, plus a price for every number it has to remember. Lower is better."""
    return {k: float(mixture(X, k).bic(X)) for k in range(1, most + 1)}
```

```python
def compare(X: np.ndarray, truth: np.ndarray, k: int) -> tuple[float, float]:
    """The agreement with the truth: k-means, and the mixture."""
    return (adjusted_rand_score(truth, KMeans(k, n_init=10, random_state=0).fit_predict(X)), adjusted_rand_score(truth, mixture(X, k).predict(X)))
```

```python
def strange(model: GaussianMixture, X: np.ndarray, new: np.ndarray, share: float = 0.01) -> np.ndarray:
    """True for values that are less likely than all but `share` of the known ones."""
    return model.score_samples(new) < np.quantile(model.score_samples(X), share)
```

| File | What is in it |
| --- | --- |
| [mixture.py](mixture.py) | Mixture models with scikit-learn: slanted clouds, the right number of them, and values that fit nowhere. |
| [demo.py](demo.py) | Follows a ranger who watches a geyser, and wants to tell visitors how long they have to wait. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_mixture.py](test_mixture.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Taking the number of clouds that fits best | More clouds always fit better. Let each one pay, as the BIC does. |
| Hundreds of columns | The shape of a cloud then has tens of thousands of numbers. Use simpler shapes (`covariance_type`). |
| Taking strange for wrong | Strange means: look at it |

## When to use it, and when not

- **Yes:** Slanted and overlapping groups
- **Yes:** Noticing values that do not fit
- **No:** Rings and other bent shapes

## Try it yourself

1. The geyser has erupted for only two minutes. How long do you wait?

   <details><summary>Answer</summary>

   About 55 minutes.

   </details>

2. Two minutes, and then 90 minutes of waiting. Both numbers are normal by themselves. Why is this strange?

   <details><summary>Answer</summary>

   They never come together. Only a model that looks at both notices it.

   </details>

3. Why does the BIC rise again after two clouds?

   <details><summary>Answer</summary>

   The third cloud hardly explains anything new, but it has its price.

   </details>

## Sources

- The geyser is made up, but it follows the famous notebook about Old Faithful: Azzalini and Bowman, 1990.
- Schwarz, *Estimating the Dimension of a Model*, 1978, for the BIC.

## The same, written in another way

- [14-mixture-models-v1](../14-mixture-models-v1): by hand

---

Machine learning. [All projects](../../index.md)
