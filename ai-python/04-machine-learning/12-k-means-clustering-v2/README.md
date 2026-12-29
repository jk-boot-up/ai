# k-means with scikit-learn

**A photo with nine thousand colours, and only sixteen pots of paint. And what a shop learns about its customers.**

![every day, every weekend, and rarely but a lot](docs/images/three-kinds-of-people.svg)

Grouping is more useful than it looks. If you group the colours of a photo, a few pots of paint are enough to print it, and the file becomes six times smaller. If you group customers, you understand who comes to your shop.

The library also gives a mark for the groups. You need it, because k-means will happily divide pure chance into groups as well.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 140 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **vector quantisation** | replacing each point by the nearest of a few chosen ones |
| **palette** | the list of colours that may be used |
| **silhouette** | how much nearer a point is to its own group than to the next one, between -1 and 1 |
| **mini-batch** | learning from small handfuls, which is much quicker |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time, n points, k groups, r rounds | small handfuls: O(b · k · r) | O(n · k · r) | O(n · k · r) for every try |
| Time for the silhouette | O(n²) | O(n²) | O(n²): take a sample for large tables |
| Space | O(n + k) | O(n + k) | O(n + k) |

## The code

From [kmeans.py](kmeans.py):

```python
def fewer_colours(image: np.ndarray, colours: int, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Learns the best few colours from some of the points, and paints every point with the nearest one. Also returns the colours."""
    points = image.reshape(-1, 3)
    model = MiniBatchKMeans(colours, n_init=3, batch_size=1024, random_state=seed).fit(points)
    return model.cluster_centers_[model.predict(points)].reshape(image.shape).clip(0, 1), model.cluster_centers_
```

```python
def bytes_needed(image: np.ndarray, colours: int | None = None) -> int:
    """Three bytes for each point, or a small number for each point and one list of colours."""
    points = image.shape[0] * image.shape[1]
    if colours is None:
        return points * 3
    return int(np.ceil(points * np.ceil(np.log2(colours)) / 8)) + colours * 3
```

```python
def judge(X: np.ndarray, k: int) -> float:
    """The silhouette: 1 if every point is much nearer to its own group than to the next one, 0 if groups touch."""
    Z = StandardScaler().fit_transform(X)
    return float(silhouette_score(Z, KMeans(k, n_init=10, random_state=0).fit_predict(Z)))
```

```python
def groups(X: np.ndarray, k: int) -> tuple[np.ndarray, np.ndarray]:
    """The middle of each group in the units of the customers, the most frequent visitors first, and the group of each customer."""
    scaler = StandardScaler().fit(X)
    model = KMeans(k, n_init=10, random_state=0).fit(scaler.transform(X))
    centres = scaler.inverse_transform(model.cluster_centers_)
    order = np.argsort(-centres[:, 0])
    return centres[order], np.argsort(order)[model.labels_]
```

| File | What is in it |
| --- | --- |
| [kmeans.py](kmeans.py) | k-means with scikit-learn: fewer colours for a picture, and groups of customers. |
| [demo.py](demo.py) | Follows a printer who only has a few pots of paint, and a shop that wants to know its customers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_kmeans.py](test_kmeans.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Forgetting to scale | Money goes up to 200 and visits up to 25: without scaling, only the money counts |
| Giving the groups names, and then believing the names | They are averages. Look at real members before you decide anything. |
| One run only | Set `n_init` to about ten |

## When to use it, and when not

- **Yes:** Making pictures or sounds smaller
- **Yes:** A first look at unknown customers
- **No:** Deciding about single people because of their group

## Try it yourself

1. How many bits does one point of the photo need with 16 colours?

   <details><summary>Answer</summary>

   4, because 2⁴ = 16. Before, it was 24.

   </details>

2. What is the silhouette of a point exactly in the middle between two groups?

   <details><summary>Answer</summary>

   0.

   </details>

3. Pure chance got 0.38. What does that tell you?

   <details><summary>Answer</summary>

   A mark of about 0.4 is no proof of real groups. The customers got 0.76.

   </details>

## Sources

- The photo of a flower comes with scikit-learn (CC BY, by dany13 on Flickr).
- Rousseeuw, *Silhouettes*, 1987.
- The customers are made up.

## The same, written in another way

- [12-k-means-clustering-v1](../12-k-means-clustering-v1): by hand

---

Machine learning. [All projects](../../index.md)
