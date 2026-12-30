# Vector Index

**Drawers, a net of paths, or only short notes? A finished library offers several kinds of shelves. Which one is the right one for you?**

> **Needs a bigger machine.** For 100 million places with 1,000 numbers, the exact ones alone need 400 GB of memory. With short notes, it is a few gigabytes, and the exact places stay on the disk.

![my friend lives closer to it](docs/images/a-net-of-paths.svg)

You have built the drawers yourself. In practice, you take a finished library. It is quicker, and it knows more tricks: a net of paths from neighbour to neighbour, and short notes that need only a fraction of the memory.

Here, the same places go onto four kinds of shelves. You compare how much each of them finds, and how much room it needs.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 10 seconds and about 170 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **HNSW** | a net of paths: walk from neighbour to neighbour until nobody is closer |
| **product quantisation** | write each place down roughly, with a few small numbers |
| **flat index** | no order at all: look at everything |
| **recall** | what share of the true neighbours was found |
| **refining** | compare the best rough results once more, but exactly |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a question with a net of paths, n places | O(log n) | O(log n) | O(n), if the net is badly connected |
| Time to build the net | O(n · log n) | O(n · log n) | O(n²) |
| Space for n places with d numbers | O(n), with short notes | O(n · d) | O(n · d), and the paths as well |

## The code

From [shelves.py](shelves.py):

```python
def many(n: int, kinds: int = 1000, size: int = 64, spread: float = 0.6, seed: int = 0) -> np.ndarray:
    """Places in crowds, as a model would give them."""
    centres = np.random.default_rng(0).normal(size=(kinds, size)).astype(np.float32)
    rng = np.random.default_rng(seed + 1000)
    x = centres[rng.integers(kinds, size=n)] + spread * rng.standard_normal((n, size), dtype=np.float32)
    faiss.normalize_L2(x)
    return x
```

```python
def all_of_them(x: np.ndarray) -> faiss.Index:
    """Looks at everything, and is always right."""
    index = faiss.IndexFlatIP(x.shape[1])
    index.add(x)
    return index
```

```python
def drawers(x: np.ndarray, n: int = 128, opened: int = 4) -> faiss.Index:
    """Sorted into drawers, of which only a few are opened."""
    index = faiss.IndexIVFFlat(faiss.IndexFlatIP(x.shape[1]), x.shape[1], n, faiss.METRIC_INNER_PRODUCT)
    index.train(x[:10_000])
    index.add(x)
    index.nprobe = opened
    return index
```

```python
def short_notes(x: np.ndarray, n: int = 128, opened: int = 4, parts: int = 16) -> faiss.Index:
    """Drawers again, but each place is only written down roughly: 16 small numbers in place of 64 exact ones."""
    index = faiss.IndexIVFPQ(faiss.IndexFlatIP(x.shape[1]), x.shape[1], n, parts, 8, faiss.METRIC_INNER_PRODUCT)
    index.pq.cp.niter = 10
    index.train(x[:10_000])
    index.add(x)
    index.nprobe = opened
    return index
```

```python
def paths(x: np.ndarray, friends: int = 16, patience: int = 64) -> faiss.Index:
    """A net of paths: each place knows a few neighbours, and the search walks from one to the next."""
    index = faiss.IndexHNSWFlat(x.shape[1], friends, faiss.METRIC_INNER_PRODUCT)
    index.hnsw.efConstruction = 40
    index.hnsw.efSearch = patience
    index.add(x)
    return index
```

```python
def megabytes(index: faiss.Index) -> float:
    """What the index needs when it is saved."""
    return faiss.serialize_index(index).nbytes / 1e6
```

```python
def found(index: faiss.Index, questions: np.ndarray, truth: np.ndarray) -> float:
    """What share of the ten true neighbours is among the ten that were found?"""
    got = index.search(questions, truth.shape[1])[1]
    return float(np.mean([len(set(g) & set(t)) / len(t) for g, t in zip(got.tolist(), truth.tolist(), strict=True)]))
```

```python
def look_again(index: faiss.Index, x: np.ndarray, questions: np.ndarray, truth: np.ndarray, more: int = 50) -> float:
    """Takes 50 from the rough notes, and compares only these with the exact places."""
    rough = index.search(questions, more)[1]
    best = [r[np.argsort(-(x[r] @ q), kind="stable")[:truth.shape[1]]] for r, q in zip(rough, questions, strict=True)]
    return float(np.mean([len(set(b.tolist()) & set(t.tolist())) / len(t) for b, t in zip(best, truth, strict=True)]))
```

| File | What is in it |
| --- | --- |
| [shelves.py](shelves.py) | Four finished ways of searching among many places, with the library faiss. |
| [demo.py](demo.py) | Puts the same places on four kinds of shelves, and asks each of them the same questions. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_shelves.py](test_shelves.py) | Tests of the shelves. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Training the drawers with too few examples | The library then prints a warning. Give it at least 39 examples for each drawer. |
| Trusting short notes alone | Fetch more than you need, and compare these exactly |
| Forgetting to make all places equally long | Otherwise, long ones win, even if they point in a different direction |

## When to use it, and when not

- **Yes:** For large collections, when the search has to be quick or the memory is small
- **No:** For a few thousand texts: there, the honest shelf is quick, and always right

## Try it yourself

1. A place has 64 numbers of 4 bytes each. How much smaller is it with 16 numbers of 1 byte?

   <details><summary>Answer</summary>

   16 times: 16 bytes in place of 256.

   </details>

2. Why does keeping more candidates in mind help?

   <details><summary>Answer</summary>

   The search does not get stuck so easily in a place where all the neighbours are further away.

   </details>

3. Which shelf do you take for 5,000 texts?

   <details><summary>Answer</summary>

   The honest one. It is quick enough, and never misses anything.

   </details>

## Sources

- Malkov and Yashunin, *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs*, 2016; Douze and others, *The Faiss Library*, 2024.

## The same, written in another way

- [05-vector-index-v1](../05-vector-index-v1): by hand

---

Building with models. [All projects](../../index.md)
