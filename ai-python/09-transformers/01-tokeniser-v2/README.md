# Tokeniser with a Library

**The same scissors and glue, but fast, and for every language and every emoji. Nothing is unknown any more.**

![everything consists of bytes](docs/images/nothing-is-unknown.svg)

The library does exactly what we did by hand, only much faster. And it has a clever trick: it does not begin with letters, but with bytes, the smallest parts that every text in a computer is made of.

So there is nothing that it cannot cut. The price for that is not the same for everybody, though, and this project shows why.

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
| **byte** | a number from 0 to 255; all text in a computer consists of them |
| **byte-level** | begins with bytes, so nothing is unknown |
| **special token** | a sign for the start, the end, or for filling up |
| **padding** | filling up short texts, so that all are equally long |
| **attention mask** | says what is real text, and what is only filling |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to cut n letters | O(n) | O(n log n) | O(n log n) |
| Pieces for a word | 1 | 1 to 3 | one for each byte, in a foreign script |
| Space for m pieces | O(m) | O(m) | O(m) |

## The code

From [pieces.py](pieces.py):

```python
def train(texts: list[str], size: int) -> Tokenizer:
    """Learns until there are `size` pieces. It begins with the 256 bytes, so nothing is ever unknown."""
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    t.decoder = decoders.ByteLevel()
    t.train_from_iterator(texts, trainers.BpeTrainer(vocab_size=size, special_tokens=["<pad>", "<start>", "<end>"], show_progress=False,
                                                     initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return t
```

```python
def with_frame(t: Tokenizer) -> Tokenizer:
    """Every text gets a sign for its start and one for its end."""
    t.post_processor = processors.TemplateProcessing(single="<start> $A <end>", special_tokens=[(s, t.token_to_id(s)) for s in ("<start>", "<end>")])
    return t
```

```python
def shown(t: Tokenizer, text: str) -> list[str]:
    """The pieces, readable. The library writes a space as a special letter."""
    return [p.replace("\u0120", "_") for p in t.encode(text).tokens]
```

```python
def handful(t: Tokenizer, texts: list[str]) -> tuple[list[list[int]], list[list[int]]]:
    """Many texts at once, all filled up to the same length, and a mask that says what is real."""
    t.enable_padding(pad_id=t.token_to_id("<pad>"), pad_token="<pad>")
    done = t.encode_batch(texts)
    t.no_padding()
    return [e.ids for e in done], [e.attention_mask for e in done]
```

| File | What is in it |
| --- | --- |
| [pieces.py](pieces.py) | The same scissors and glue from the library: fast, works on bytes, and knows every language and every sign. |
| [demo.py](demo.py) | Follows the library while it cuts a small book, foreign words and emojis into pieces. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pieces.py](test_pieces.py) | Tests of the library form. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Another tokeniser than in training | The numbers then mean something else, and the model talks nonsense. Always keep both together. |
| Forgetting the mask | Then the network also reads the filling |
| Counting words to guess the price | Count pieces. In other languages, there may be several times as many. |

## When to use it, and when not

- **Yes:** Always, for real texts
- **No:** Nothing speaks against it. Only if you want to understand it, build it by hand once.

## Try it yourself

1. Why does an emoji need up to four pieces?

   <details><summary>Answer</summary>

   It consists of four bytes, and they were never glued together, because it did not occur in training.

   </details>

2. How would you make German cheaper here?

   <details><summary>Answer</summary>

   Put German texts into the training of the tokeniser.

   </details>

3. A text has 3 real pieces, and the longest one has 7. How many fillings are needed?

   <details><summary>Answer</summary>

   4.

   </details>

## Sources

- Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019, for the bytes; Petrov and others, *Language Model Tokenizers Introduce Unfairness Between Languages*, 2023.

## The same, written in another way

- [01-tokeniser-v1](../01-tokeniser-v1): by hand

---

Transformers. [All projects](../../index.md)
