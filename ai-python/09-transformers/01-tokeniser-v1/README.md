# Tokeniser

**Letters are too small, and words are too many. So glue together what often stands side by side.**

![count, glue, and count again](docs/images/glue-what-is-often-together.svg)

A network can only calculate with numbers. So text has to be cut into pieces first, and each piece gets a number. But how large should the pieces be?

The answer is surprisingly simple: begin with letters, and always glue together the pair that occurs most often. Nearly every language model today reads its text in this way.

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
| **token** | a piece of text with its own number |
| **tokeniser** | cuts text into pieces, and puts it together again |
| **vocabulary** | the list of all pieces |
| **byte-pair encoding** | always glue the most frequent pair |
| **merge rule** | which two pieces are glued together |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to learn, m rules, n letters | O(m · n) | O(m · n) | O(m · n) |
| Time to cut a word of k letters | O(m), if it is one piece early | O(m · k) | O(m · k) |
| Length of the text | one piece for each word | a few pieces for each word | one piece for each letter |

## The code

From [pieces.py](pieces.py):

```python
def split_words(text: str) -> list[str]:
    """Words with their space in front. Full stops and commas stand alone."""
    out, word = [], ""
    for c in text.replace("\n", " "):
        if c == " ":
            if word:
                out.append(word)
            word = SPACE
        elif c.isalpha():
            word += c
        else:
            if word:
                out.append(word)
            out.append(c)
            word = ""
    return out + [word] if word else out
```

```python
def glue(pieces: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    """Glues this pair together wherever it occurs in a word."""
    out: list[str] = []
    for p in pieces:
        if out and (out[-1], p) == pair:
            out[-1] += p
        else:
            out.append(p)
    return tuple(out)
```

```python
class Tokeniser:
    """Byte-pair encoding. Learns `steps` rules, and each rule makes one new piece."""

    def __init__(self, text: str, steps: int) -> None:
        words = Counter(tuple(w) for w in split_words(text))
        self.letters = sorted({c for w in words for c in w})
        self.rules: list[tuple[str, str]] = []
        self.often: list[int] = []
        for _ in range(steps):
            pairs: Counter[tuple[str, str]] = Counter()
            for w, n in words.items():
                for pair in zip(w, w[1:], strict=False):
                    pairs[pair] += n
            if not pairs:
                break
            best = min(pairs, key=lambda p: (-pairs[p], p))
            self.rules.append(best)
            self.often.append(pairs[best])
            merged: Counter[tuple[str, ...]] = Counter()
            for w, n in words.items():
                merged[glue(w, best)] += n
            words = merged
        self.pieces = ["?", *self.letters, *("".join(r) for r in self.rules)]
        self.number = {p: i for i, p in enumerate(self.pieces)}

    def cut(self, text: str) -> list[str]:
        """Uses the rules in the order in which they were learned."""
        out: list[str] = []
        for w in split_words(text):
            pieces = tuple(w)
            for rule in self.rules:
                if len(pieces) == 1:
                    break
                pieces = glue(pieces, rule)
            out += pieces
        return out

    def encode(self, text: str) -> list[int]:
        return [self.number.get(p, 0) for p in self.cut(text)]

    def decode(self, numbers: list[int]) -> str:
        return "".join(self.pieces[i] for i in numbers).replace(SPACE, " ")
```

| File | What is in it |
| --- | --- |
| [pieces.py](pieces.py) | Cuts text into useful pieces, by hand: begin with letters, and glue together what often stands side by side. |
| [demo.py](demo.py) | Follows a scissor-and-glue machine through a text about bakers. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pieces.py](test_pieces.py) | Tests of the scissors and the glue. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Using the rules in another order | Then other pieces come out than in training |
| Throwing the spaces away | Then nobody can put the text together again |
| Learning the pieces from a different kind of text | Then every word falls apart into crumbs |

## When to use it, and when not

- **Yes:** Before every language model
- **No:** If single letters matter, as in spelling or in codes

## Try it yourself

1. The text is: low low low lot. Which pair is glued first?

   <details><summary>Answer</summary>

   l and o, because it occurs four times.

   </details>

2. Why does the space belong to the word after it?

   <details><summary>Answer</summary>

   So that the text can be put together again exactly, without extra pieces for spaces.

   </details>

3. Why is it hard for a language model to count the letters of a word?

   <details><summary>Answer</summary>

   It never gets to know the letters, only the number of the piece.

   </details>

## Sources

- Gage, *A New Algorithm for Data Compression*, 1994; Sennrich, Haddow and Birch, *Neural Machine Translation of Rare Words with Subword Units*, 2016.

## The same, written in another way

- [01-tokeniser-v2](../01-tokeniser-v2): with the usual library

---

Transformers. [All projects](../../index.md)
