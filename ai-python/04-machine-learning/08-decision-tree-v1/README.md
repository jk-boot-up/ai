# Decision Tree

**Should we play tennis today? A short list of questions, found by the computer in fourteen old days.**

![the computer has found these questions itself](docs/images/and-again-for-each-group.svg)

A decision tree is a guessing game that the computer has built itself. It looks for the question that clears up the most, asks it, and then does the same with each group that is left.

It is one of the few models that everybody can read. You can print it, pin it to a wall and follow it with a finger. Its weakness is that it likes to grow until it has learned every day by heart.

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
| **root** | the question that is asked at the very beginning |
| **leaf** | the end of a path, with an answer |
| **entropy, or disorder** | 0 if all answers are the same, 1 if yes and no are equally common |
| **information gain** | how much a question clears up |
| **depth** | how many questions are asked at most |
| **pruning** | cutting back branches that only learn accidents |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to grow, n days and q questions | O(q · n) | O(q · n) for each level | O(q² · n) |
| Time for one answer | O(1) | O(depth) | O(q) |
| Space | O(1): one leaf | O(leaves) | O(n): one leaf for each day |
| Quality | a few clear questions decide | good, with a limited depth | it grows until it has learned every accident |

Growing takes the best question at each point and never looks back. So the tree is usually good, but not always the smallest one.

## The code

From [tree.py](tree.py):

```python
def disorder(answers: list[str]) -> float:
    """The entropy: 0 if all answers are the same, 1 bit if yes and no are equally common."""
    counts = Counter(answers).values()
    return sum(c / len(answers) * math.log2(len(answers) / c) for c in counts)
```

```python
def gain(days: list[Day], answers: list[str], question: str) -> float:
    """By how much a question clears up: the disorder before, minus the average disorder afterwards."""
    after = 0.0
    for reply in {day[question] for day in days}:
        part = [a for day, a in zip(days, answers, strict=True) if day[question] == reply]
        after += len(part) / len(answers) * disorder(part)
    return disorder(answers) - after
```

```python
def grow(days: list[Day], answers: list[str], questions: list[str], deepest: int = 10, smallest: int = 1) -> Node:
    """Asks the best question, sorts the days by the reply, and does the same with each group. O(questions * days) for each level."""
    usual = Counter(answers).most_common(1)[0][0]
    if deepest == 0 or not questions or len(set(answers)) == 1 or len(days) < 2 * smallest:
        return Node(usual)
    best = max(questions, key=lambda q: gain(days, answers, q))
    if gain(days, answers, best) < 1e-12:
        return Node(usual)
    node = Node(usual, best)
    for reply in sorted({day[best] for day in days}):
        group = [(d, a) for d, a in zip(days, answers, strict=True) if d[best] == reply]
        node.branches[reply] = grow([d for d, _ in group], [a for _, a in group], [q for q in questions if q != best], deepest - 1, smallest)
    return node
```

```python
def decide(node: Node, day: Day) -> str:
    """Follows the replies from the root to a leaf. A reply that was never seen ends at the usual answer so far."""
    while node.question and day.get(node.question) in node.branches:
        node = node.branches[day[node.question]]
    return node.answer
```

| File | What is in it |
| --- | --- |
| [tree.py](tree.py) | Should we play tennis today? A tree of questions, grown from examples. |
| [demo.py](demo.py) | Follows two friends who want to know whether they will play tennis today. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_tree.py](test_tree.py) | Tests of the disorder, the gain and the tree. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Letting it grow without a limit | Limit the number of questions, or the size of a group |
| A question with a different reply for every day, such as the date | It clears up everything, and explains nothing. Leave such columns out. |
| Changing one day and expecting the same tree | Trees are nervous. A few other days can lead to another root. |

## When to use it, and when not

- **Yes:** When people must understand and check the decision
- **Yes:** Tables with words and numbers mixed
- **No:** Smooth relations, such as a price that grows with the size: a tree makes steps out of them

## Try it yourself

1. Follow the tree: rainy, mild, dry, weak wind.

   <details><summary>Answer</summary>

   Sky is rainy, wind is weak: yes.

   </details>

2. Why is "the date" a terrible question, although it has the largest gain?

   <details><summary>Answer</summary>

   Every day gets its own branch. For tomorrow there is none.

   </details>

3. Does the tree ever ask about the heat?

   <details><summary>Answer</summary>

   No. After sky, air and wind, everything is clear.

   </details>

## Sources

- Quinlan, *Induction of Decision Trees*, 1986. The fourteen days are his famous example, with other words.

## The same, written in another way

- [08-decision-tree-v2](../08-decision-tree-v2): with the usual library

---

Machine learning. [All projects](../../index.md)
