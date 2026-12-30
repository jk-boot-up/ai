# Self-Attention

**A bank by the river, or a bank with money? Every word looks at all the others, and then it knows what it means.**

![what fits gets a large share](docs/images/everybody-looks-at-everybody.svg)

In the last chapter, a translator looked back at the foreign sentence. Now the words of one sentence look at each other.

This is the heart of the transformer, and of every large language model. It takes only a few lines of code, and here you calculate it completely by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took less than a second and about 30 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **self-attention** | the words of a text look at each other |
| **query** | the question of a word: what am I looking for? |
| **key** | the label: what do I have to offer? |
| **value** | the content that is passed on |
| **causal mask** | nobody may look at words that are still to come |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for n words, d numbers | O(n² · d) | O(n² · d) | O(n² · d) |
| Space | O(n²) | O(n²) | O(n²): the table of shares |
| Ways between two words | 1 step, however far apart | 1 step | 1 step |

## The code

From [look.py](look.py):

```python
def self_attention(X: np.ndarray, Q: np.ndarray, K: np.ndarray, V: np.ndarray, only_back: bool = False) -> tuple[np.ndarray, np.ndarray]:
    """Each word asks a question, shows a label and offers a content, all made from itself. O(n² · d) for n words.
    With `only_back`, nobody may look at words that are still to come."""
    q, k, v = X @ Q, X @ K, X @ V
    points = q @ k.T / np.sqrt(k.shape[1])
    if only_back:
        points = np.where(np.tri(len(X), dtype=bool), points, -np.inf)
    shares = softmax(points)
    return shares @ v, shares
```

```python
def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)
```

```python
def simple(sharp: float = 2.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Tables without any training: everybody asks for what is like themselves, and takes it as it is."""
    return np.eye(4) * sharp, np.eye(4), np.eye(4)
```

```python
def alike(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))
```

| File | What is in it |
| --- | --- |
| [look.py](look.py) | Every word looks at every other word, by hand, and comes back with a new meaning. |
| [demo.py](demo.py) | Follows the word bank through two sentences, until it knows what it means. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_look.py](test_look.py) | Tests of looking at each other, also against PyTorch. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Not dividing by the root of the length | Then one word gets everything, and hardly anything is learned |
| Adding up the shares in the wrong direction | The shares of one asking word have to make 100% |
| Forgetting to hide the future | Then it copies the answer when it should be guessing it |

## When to use it, and when not

- **Yes:** Wherever the meaning of a part depends on the others: text, pictures, music, proteins
- **No:** Extremely long texts without further tricks: twice as long costs four times as much

## Try it yourself

1. A sentence has 7 words. How many looks are there?

   <details><summary>Answer</summary>

   7 · 7 = 49, because each word also looks at itself.

   </details>

2. Why does the word "on" look at everybody equally?

   <details><summary>Answer</summary>

   All of its numbers are zero. It asks for nothing in particular.

   </details>

3. How many shares are zero for 4 words, if nobody may look ahead?

   <details><summary>Answer</summary>

   6 of 16.

   </details>

## Sources

- Vaswani and others, *Attention Is All You Need*, 2017.

## The same, written in another way

- [02-self-attention-v2](../02-self-attention-v2): with the usual library

---

Transformers. [All projects](../../index.md)
