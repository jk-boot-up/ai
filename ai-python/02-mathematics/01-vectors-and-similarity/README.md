# Vectors and Similarity

**Which two friends like the same films? A taste becomes a list of numbers, and two lists can be compared.**

![every taste is an arrow](docs/images/can-you-calculate-with-a-taste.svg)

A vector is a list of numbers, and you can think of it as an arrow. If two arrows point in the same direction, the two things behind them are alike. This one idea is everywhere in AI: words, pictures, songs and customers all become vectors, and "similar" means "pointing the same way".

The tool for it is the dot product: multiply place by place, and add up. It is the calculation that a computer does most often when it runs a language model.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **vector** | a list of numbers, seen as an arrow |
| **dot product** | multiply the numbers place by place, and add the results up |
| **length, or norm** | how long the arrow is |
| **cosine similarity** | the dot product, divided by both lengths: from -1 (opposite) over 0 (nothing in common) to 1 (same direction) |
| **dimension** | how many numbers a vector has: 2 here, several hundred for a word in a language model |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for two vectors of n numbers | O(n) | O(n) | O(n) |
| Time to find the best of p people | O(p · n) | O(p · n) | O(p · n): each one has to be looked at |
| Space | O(1) | O(1) | O(n) for the distance |
| Quality | numbers that describe the taste well | a few numbers are guessed | numbers that say nothing: the angle means nothing either |

Looking at every person is too slow for a million people. The project about vector indexes shows how to find the nearest ones without looking at all.

## The code

From [vectors.py](vectors.py):

```python
def dot(a: Vector, b: Vector) -> float:
    """The dot product: multiply place by place, and add everything up. O(n)."""
    if len(a) != len(b):
        raise ValueError(f"vectors of different lengths: {len(a)} and {len(b)}")
    return sum(x * y for x, y in zip(a, b, strict=True))
```

```python
def length(a: Vector) -> float:
    """How long the arrow is, by the rule of Pythagoras."""
    return math.sqrt(dot(a, a))
```

```python
def cosine(a: Vector, b: Vector) -> float:
    """1 for the same direction, 0 for nothing in common, -1 for opposite directions. The lengths do not matter."""
    lengths = length(a) * length(b)
    if lengths == 0:
        raise ValueError("a vector of zeros has no direction")
    return max(-1.0, min(1.0, dot(a, b) / lengths))
```

```python
def most_alike(name: str, people: dict[str, Vector]) -> list[tuple[str, float]]:
    """All others, with the most similar one first. O(p * n) for p people."""
    others = ((other, cosine(people[name], taste)) for other, taste in people.items() if other != name)
    return sorted(others, key=lambda pair: -pair[1])
```

| File | What is in it |
| --- | --- |
| [vectors.py](vectors.py) | Vectors as lists of numbers: length, dot product, distance and the angle between two tastes. |
| [demo.py](demo.py) | Follows four friends and their taste in films until we know who should go to the cinema together. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_vectors.py](test_vectors.py) | Tests of the dot product, the length, the distance and the angle. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using the distance when only the taste matters | Ben likes the same films as Ann, only less strongly. The angle sees that, the distance does not. |
| Dividing by a length of zero | Somebody without any opinion has no direction; treat that case yourself |
| Numbers of very different sizes, such as age and income | Bring them to the same scale first, or the large one decides alone |

## When to use it, and when not

- **Yes:** Comparing things that can be described by numbers
- **Yes:** Searching by meaning, recommending, finding doubles
- **No:** When the size matters too, such as for real distances on a map

## Try it yourself

1. Eve likes action films with 0 and love stories with 3. Who is most like her?

   <details><summary>Answer</summary>

   Cleo: (1 · 0 + 4 · 3) / (4.12 · 3) = 0.97.

   </details>

2. What is the dot product of an arrow with itself?

   <details><summary>Answer</summary>

   Its length, multiplied by itself.

   </details>

3. Can two people have a cosine of 1 and still be far apart?

   <details><summary>Answer</summary>

   Yes. Ann and Ben point in the same direction, and are 2.1 apart.

   </details>

## Sources

- The friends are made up for this project.

---

The mathematics. [All projects](../../index.md)
