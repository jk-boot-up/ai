# Information and Entropy

**Think of an animal. How many questions with yes or no does it take to find it? The answer judges language models too.**

![likely animals need few questions](docs/images/most-children-think-of-a-dog.svg)

How much does an answer tell you? It depends on how surprised you are. "The sun came up this morning" tells you nothing. "There is an owl in the kitchen" tells you a lot.

Information puts a number on that, and the number is simply a count of questions that can be answered with yes or no. The average surprise is called entropy. The average surprise of somebody with a wrong idea of the world is the cross-entropy, and this is the number that almost every classifier and language model tries to make small.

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
| **bit** | one answer with yes or no |
| **information, or surprise** | how many bits it takes to say that something happened: many for rare things |
| **entropy** | the average surprise, and the smallest possible average number of questions |
| **cross-entropy** | the average surprise of somebody who believes the wrong chances |
| **Huffman code** | the best order of questions: likely things need few of them |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Questions on average, for n things | one thing is certain: 0 | between the entropy and one more | all equally likely: log₂ n |
| Time to find the best questions | O(n log n) | O(n log n) | O(n log n) |
| Space | O(n) | O(n) | O(n²) for very lopsided chances: long paths |

## The code

From [questions.py](questions.py):

```python
def information(chance: float) -> float:
    """How surprising something is, in bits: 1 for a coin toss, 0 for something certain."""
    if not 0 < chance <= 1:
        raise ValueError("a chance above 0, up to 1, is needed")
    return math.log2(1 / chance)
```

```python
def entropy(chances: Chances) -> float:
    """The average surprise. No way of asking needs fewer questions on average."""
    return sum(p * information(p) for p in chances.values() if p > 0)
```

```python
def cross_entropy(truth: Chances, belief: Chances) -> float:
    """The average surprise of somebody who believes the wrong chances. Never less than the entropy of the truth."""
    return sum(p * information(belief[name]) for name, p in truth.items() if p > 0)
```

```python
def best_questions(chances: Chances) -> dict[str, str]:
    """The answers (1 for yes, 0 for no) that lead to each animal, by Huffman's method.

    Again and again, the two least likely groups are put together. O(n log n) with a heap.
    """
    heap = [(p, i, [name]) for i, (name, p) in enumerate(chances.items())]
    heapq.heapify(heap)
    answers = dict.fromkeys(chances, "")
    count = len(heap)
    while len(heap) > 1:
        (p, _, rare), (q, _, common) = heapq.heappop(heap), heapq.heappop(heap)
        for name in rare:
            answers[name] = "0" + answers[name]
        for name in common:
            answers[name] = "1" + answers[name]
        heapq.heappush(heap, (p + q, count, rare + common))
        count += 1
    return answers
```

| File | What is in it |
| --- | --- |
| [questions.py](questions.py) | How many yes or no questions does it take? Information, entropy, and the best order of questions. |
| [demo.py](demo.py) | Follows a guessing game: one player thinks of an animal, the other may only ask questions with yes or no. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_questions.py](test_questions.py) | Tests of the surprise, its average, and the best order of questions. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving something a chance of exactly zero | If it happens after all, the surprise is endless. Programs keep a tiny chance for everything. |
| Mixing up the units | With log₂ the unit is the bit. Libraries use the natural logarithm; one bit is about 0.69 of theirs. |
| Thinking that high entropy is good | It only means: hard to predict |

## When to use it, and when not

- **Yes:** Judging how good predicted chances are
- **Yes:** Making files smaller
- **Yes:** Choosing the best question in a decision tree
- **No:** When being wrong has a price that differs from case to case: then count the price

## Try it yourself

1. How many questions do you need for 1,000 equally likely things?

   <details><summary>Answer</summary>

   10, because 2 to the power of 10 is 1,024.

   </details>

2. Which is harder to predict, a fair coin or one that shows heads 9 times out of 10?

   <details><summary>Answer</summary>

   The fair one: 1 bit against 0.47.

   </details>

3. A model gives the right word a chance of 1 in 8. How surprised is it?

   <details><summary>Answer</summary>

   3 bits.

   </details>

## Sources

- Shannon, *A Mathematical Theory of Communication*, 1948.
- Huffman, *A Method for the Construction of Minimum-Redundancy Codes*, 1952.

---

The mathematics. [All projects](../../index.md)
