# Nearest Neighbours with scikit-learn

**A post office reads handwritten digits by looking for the most similar old ones. And a tree finds them quickly.**

![64 numbers, from white to black](docs/images/reading-postcodes.svg)

From fruits to handwriting is a small step: a little picture of a digit is just a list of 64 numbers, and two pictures are alike if their lists are close.

With the library, this project chooses the number of neighbours by itself, reads digits almost without mistakes, finds neighbours without looking at all of them, and shows why the idea of "near" gets lost when there are too many numbers.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 7 seconds and about 180 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **k-d tree** | a tree that cuts the map into boxes, so that most of them never have to be looked at |
| **grid search** | trying all combinations of settings, each with several exams |
| **pipeline** | preparing the data and the model, joined into one |
| **curse of dimensionality** | with very many numbers, everything is about equally far from everything |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer, n examples | few columns, with a tree: O(log n) | somewhere in between | many columns: O(n), the tree does not help |
| Time to learn | O(n) without a tree | O(n log n) with a tree | O(n log n) |
| Space | O(n) | O(n) | O(n) |

## The code

From [fruit.py](fruit.py):

```python
def best_model(X: np.ndarray, y: np.ndarray) -> GridSearchCV:
    """Tries several numbers of neighbours, and equal or weighted votes, each with five exams."""
    model: Pipeline = make_pipeline(MinMaxScaler((0, 1)), KNeighborsClassifier())
    return GridSearchCV(model, {"kneighborsclassifier__n_neighbors": [1, 3, 5, 9, 25], "kneighborsclassifier__weights": ["uniform", "distance"]}, cv=5).fit(X, y)
```

```python
def distances_needed(points: np.ndarray, questions: np.ndarray, k: int = 5) -> float:
    """How many points a k-d tree has to look at for one question, on average.

    It opens all boxes that reach into the circle around the question on which the k-th neighbour lies.
    """
    tree = KDTree(points, leaf_size=20)
    radius = tree.query(questions, k)[0][:, -1]
    _, order, nodes, boxes = tree.get_arrays()
    low, high = np.asarray(boxes)
    leaves = np.flatnonzero(np.asarray(nodes["is_leaf"]))
    sizes = (nodes["idx_end"] - nodes["idx_start"])[leaves]
    looked = 0
    for question, r in zip(questions, radius, strict=True):
        gap = np.maximum(0, np.maximum(low[leaves] - question, question - high[leaves]))
        looked += int(sizes[np.sqrt((gap**2).sum(axis=1)) <= r].sum())
    return looked / len(questions)
```

```python
def crowded(dimensions: int, n: int = 2000, seed: int = 0) -> float:
    """How far is the nearest point, compared with the farthest? Near 0: neighbours mean something. Near 1: all are equally far."""
    rng = np.random.default_rng(seed)
    points, question = rng.random((n, dimensions)), rng.random((20, dimensions))
    d = np.sqrt(((question[:, None, :] - points[None]) ** 2).sum(axis=2))
    return float((d.min(axis=1) / d.max(axis=1)).mean())
```

| File | What is in it |
| --- | --- |
| [fruit.py](fruit.py) | Nearest neighbours with scikit-learn: a pipeline, a search for the best k, and a tree for quick answers. |
| [demo.py](demo.py) | Follows a post office that reads handwritten digits by comparing them with old ones. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_fruit.py](test_fruit.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using a tree for hundreds of columns | It has to look into nearly every box. Use brute force, or an index that is allowed to miss a little. |
| Scaling before the split | Put the scaler into the pipeline |
| Choosing k on the exam | GridSearchCV holds its own exams inside the training data |

## When to use it, and when not

- **Yes:** Small pictures, short lists of numbers, a few thousand examples
- **No:** Large photos: a digit that is moved by three points looks completely different to this method

## Try it yourself

1. Why does a tree help so much on a map?

   <details><summary>Answer</summary>

   The circle around the question touches only a few boxes.

   </details>

2. What do 'weighted votes' change?

   <details><summary>Answer</summary>

   Near neighbours count more than far ones, so more of them can be asked without harm.

   </details>

3. The digit is moved a little to the right. What happens?

   <details><summary>Answer</summary>

   Many points differ at once, and it looks far away. The project about convolution solves this.

   </details>

## Sources

- The digits come with scikit-learn: a part of the *Optical Recognition of Handwritten Digits* data set by Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0.

## The same, written in another way

- [06-nearest-neighbours-v1](../06-nearest-neighbours-v1): by hand

---

Machine learning. [All projects](../../index.md)
