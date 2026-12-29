# Naive Bayes with scikit-learn

**Bill, delivery or password? Each letter to a company finds its drawer, after only a few examples.**

![a row for each letter, a column for each word](docs/images/texts-become-a-table.svg)

A company gets hundreds of letters a day, and each one has to go to the right people. Counting words and naive Bayes do this in two lines of code, with chances for each drawer.

The project also compares the method with a stronger rival. With plenty of examples there is hardly any difference. With ten examples, the naive one is far ahead.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 120 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **bag of words** | a text as counts of its words; the order is forgotten |
| **vectorizer** | turns texts into a table: one column for each word |
| **sparse** | a table that is mostly zeros, stored without them |
| **tf-idf** | words that appear in almost every text get a small weight |
| **bigram** | a pair of words that stand next to each other |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn | O(words in all letters) | the same | the same |
| Time for one answer | O(words in the letter) | the same | times the number of drawers |
| Space | O(different words · drawers) | the same | with pairs of words: many times more |

## The code

From [spam.py](spam.py):

```python
def sorter(weighed: bool = False, pairs: bool = False) -> Pipeline:
    """Words become columns with counts. `weighed` makes words small that appear everywhere, `pairs` counts pairs of words too."""
    vectorizer = (TfidfVectorizer if weighed else CountVectorizer)(ngram_range=(1, 2) if pairs else (1, 1))
    return make_pipeline(vectorizer, MultinomialNB())
```

```python
def rival() -> Pipeline:
    return make_pipeline(CountVectorizer(), LogisticRegression(max_iter=1000))
```

```python
def strongest(model: Pipeline, topic: str, n: int = 4) -> list[str]:
    """The words that speak most clearly for a topic, compared with the average of the others."""
    names, bayes = model[0].get_feature_names_out(), model[1]
    row = list(bayes.classes_).index(topic)
    others = np.delete(bayes.feature_log_prob_, row, axis=0).mean(axis=0)
    return [str(w) for w in names[np.argsort(others - bayes.feature_log_prob_[row])[:n]]]
```

```python
def letters(n: int, seed: int, mixed: float = 0.15) -> tuple[list[str], list[str]]:
    """Letters to a company: two sentences on the topic and some politeness; now and then one sentence belongs to another topic."""
    rng = np.random.default_rng(seed)
    texts, topics = [], []
    for _ in range(n):
        topic = str(rng.choice(list(TOPICS)))
        other = str(rng.choice(list(TOPICS))) if rng.random() < mixed else topic
        parts = [rng.choice(TOPICS[topic]), rng.choice(TOPICS[other]), *rng.choice(FILLER, 2, replace=False)]
        texts.append(" ".join(parts[i] for i in rng.permutation(4)))
        topics.append(topic)
    return texts, topics
```

| File | What is in it |
| --- | --- |
| [spam.py](spam.py) | Sorting texts with scikit-learn: count the words, weigh them, and let naive Bayes choose a drawer. |
| [demo.py](demo.py) | Follows letters to a company, which have to go into the right drawer. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_spam.py](test_spam.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Building the word list from all letters, the exam included | Put the vectorizer into the pipeline, so that it only sees the letters to learn from |
| Adding more and more tricks | Weighing words and counting pairs changed almost nothing here. Measure first. |
| Turning the table into a normal one with all its zeros | It can become too large for the memory |

## When to use it, and when not

- **Yes:** Sorting short texts into a few drawers
- **Yes:** Few examples, or a quick first answer
- **No:** Irony, longer arguments, and anything where the order decides

## Try it yourself

1. Which drawer gets a letter with only unknown words?

   <details><summary>Answer</summary>

   The one that is most common: only the prior is left.

   </details>

2. Why is 100% impossible here?

   <details><summary>Answer</summary>

   In some letters, both sentences pull in different directions.

   </details>

3. Write a letter that fools it.

   <details><summary>Answer</summary>

   For example: my password for the invoice of the parcel. It has words from all three drawers.

   </details>

## Sources

- Ng and Jordan, *On Discriminative vs. Generative Classifiers*, 2002, explains why naive Bayes is ahead with few examples.
- The letters are made up.

## The same, written in another way

- [07-naive-bayes-v1](../07-naive-bayes-v1): by hand

---

Machine learning. [All projects](../../index.md)
