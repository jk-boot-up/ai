# Text to Numbers

**Which page does this article belong on? Count the words, make the rare ones louder, and compare.**

![a bag of words has no order](docs/images/cut-and-count.svg)

A computer can only calculate with numbers. So before it can do anything with a text, the text must become numbers.

The oldest way is still surprisingly good: count the words, and give more weight to those that are rare. Search engines worked like that for decades. Here you also see what gets lost.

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
| **token** | a piece of text, here a word |
| **vocabulary** | all the words that are known |
| **bag of words** | only how often each word occurs, without the order |
| **tf-idf** | the count, times how rare the word is |
| **cosine similarity** | how much two texts point in the same direction, from 0 to 1 |
| **stop word** | a word that is everywhere and says nothing, such as "the" |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to count a text with n words | O(n) | O(n) | O(n) |
| Time to compare with m articles | O(m · n) | O(m · n) | O(m · n) |
| Space | O(different words in each article) | the same | O(m · vocabulary) as a full table |

## The code

From [articles.py](articles.py):

```python
class Counter2D:
    """Knows how many articles each word is in, and turns any text into numbers."""

    def __init__(self, texts: list[str]) -> None:
        self.texts = len(texts)
        self.in_how_many = Counter(w for t in texts for w in set(words(t)))
        self.vocabulary = sorted(self.in_how_many)

    def count(self, text: str) -> dict[str, float]:
        """A bag of words: only how often each word occurs. The order is lost, and so are words that were never seen."""
        return {w: float(n) for w, n in Counter(words(text)).items() if w in self.in_how_many}

    def loudness(self, word: str) -> float:
        """A word that is in every article says nothing. A rare word says a lot."""
        return math.log((1 + self.texts) / (1 + self.in_how_many[word])) + 1

    def weigh(self, text: str) -> dict[str, float]:
        """Counts times loudness, and then made equally long, so that a long article does not win just because it is long."""
        v = {w: n * self.loudness(w) for w, n in self.count(text).items()}
        length = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / length for w, x in v.items()}
```

```python
def alike(a: dict[str, float], b: dict[str, float]) -> float:
    """The cosine of the angle: 1 means the same direction, 0 means no word in common."""
    down = math.sqrt(sum(x * x for x in a.values())) * math.sqrt(sum(x * x for x in b.values()))
    return sum(x * b.get(w, 0.0) for w, x in a.items()) / down if down else 0.0
```

```python
def guess(text: str, table: Counter2D, known: list[tuple[str, str]], weighed: bool = True, k: int = 3) -> tuple[str, list[tuple[float, str]]]:
    """Asks the k most similar articles what they are about. Each vote counts as much as the article is alike."""
    turn = table.weigh if weighed else table.count
    v = turn(text)
    near = sorted(((alike(v, turn(t)), kind, t) for kind, t in known), reverse=True)[:k]
    votes: Counter[str] = Counter()
    for score, kind, _ in near:
        votes[kind] += score
    return votes.most_common(1)[0][0], [(score, t) for score, _, t in near]
```

| File | What is in it |
| --- | --- |
| [articles.py](articles.py) | Turns news articles into numbers: count the words, make rare words louder, and compare the directions. |
| [demo.py](demo.py) | Follows an editor who gets new articles and must know which page they belong on. |
| [test_articles.py](test_articles.py) | Tests of the numbers, also against scikit-learn. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Counting the words of the new texts when learning how rare they are | The loudness comes only from the known texts |
| "Fog" and "fog" count as two words | Turn everything into small letters first |
| Long texts always win | Make all of them equally long |

## When to use it, and when not

- **Yes:** As a first try for every task with texts: it is fast, and it can be explained
- **No:** When the order matters, or when people use other words for the same thing

## Try it yourself

1. A word is in all 18 articles. How loud is it?

   <details><summary>Answer</summary>

   ln(19 / 19) + 1 = 1: as quiet as possible.

   </details>

2. How alike are "the bank lost" and "lost the bank"?

   <details><summary>Answer</summary>

   1.00: a bag has no order.

   </details>

3. What happens to words that were never seen?

   <details><summary>Answer</summary>

   They are ignored.

   </details>

## Sources

- Spärck Jones, 1972, for the loudness of rare words; Salton and others, 1975, for texts as directions.

## The same, written in another way

- [01-text-to-numbers-v2](../01-text-to-numbers-v2): with the usual library

---

Words and sequences. [All projects](../../index.md)
