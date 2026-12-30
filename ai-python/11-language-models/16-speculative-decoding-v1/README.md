# Speculative Decoding

**A quick helper writes ahead, and the master only checks. The text is exactly as good as if the master had written it alone.**

![four guesses, and one look](docs/images/together.svg)

A large model writes slowly, because it has to work through all its weights for each word. But many words are easy to guess. Does it need a master for those?

A small, quick helper guesses a few words ahead. The master checks all of them with one single look. If they are right, several words are finished at once. And with a clever rule, you can prove that nothing changes in the result.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 1 second and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **speculative decoding** | guessing ahead, and checking afterwards |
| **draft model** | the quick helper |
| **target model** | the master, whose text we want |
| **acceptance rate** | how often a guess counts |
| **rejection sampling** | the rule by which a guess counts or not |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Calls of the master for n words, k ahead | O(n / (k + 1)) | about n / 3 | O(n), with a bad helper |
| Additional work of the helper | O(n) | O(n · k / accepted) | O(n · k) |
| Quality of the text | the same | the same | the same |

## The code

From [guess.py](guess.py):

```python
class Counted:
    """A language model that only counts: what came after the last `back` words? If it does not know them, it looks at fewer words."""

    def __init__(self, back: int) -> None:
        self.back, self.asked, self.seen = back, 0, defaultdict(Counter)
        for n in range(back + 1):
            for i in range(n, len(TEXT)):
                self.seen[tuple(TEXT[i - n : i])][TEXT[i]] += 1

    def chances(self, words: list[str]) -> np.ndarray:
        out = np.full(len(WORDS), 0.02)
        for n in range(self.back + 1):
            for w, c in self.seen.get(tuple(words[len(words) - n :]), {}).items():
                out[NUMBER[w]] += c * 6.0**n
        return out / out.sum()

    def read(self, words: list[str], last: int) -> list[np.ndarray]:
        """One call: the chances after each of the last places. A large network calculates all of them at once, so it costs only one call."""
        self.asked += 1
        return [self.chances(words[: len(words) - i]) for i in range(last, -1, -1)]
```

```python
def alone(big: Counted, start: list[str], more: int, r: np.random.Generator) -> list[str]:
    """One call of the big model for every word."""
    out = list(start)
    for _ in range(more):
        out.append(WORDS[r.choice(len(WORDS), p=big.read(out, 0)[0])])
    return out
```

```python
def check(p: np.ndarray, q: np.ndarray, guess: int, r: np.random.Generator) -> tuple[bool, int]:
    """The helper guessed with the chances q, and the big model has p. If p is at least as large, the guess counts. Otherwise only sometimes.
    If it does not, a word is drawn from what the helper had given too little."""
    if r.random() < p[guess] / q[guess]:
        return True, guess
    rest = np.maximum(p - q, 0)
    return False, int(r.choice(len(p), p=rest / rest.sum()))
```

```python
def together(big: Counted, small: Counted, start: list[str], more: int, r: np.random.Generator, ahead: int = 4) -> tuple[list[str], int]:
    """The helper runs ahead by some words, and the big model checks all of them with one call. Returns the text, and how many guesses counted."""
    out, counted = list(start), 0
    while len(out) < len(start) + more:
        guesses, qs = [], []
        for _ in range(ahead):
            q = small.chances(out + [WORDS[g] for g in guesses])
            qs.append(q)
            guesses.append(int(r.choice(len(q), p=q)))
        ps = big.read(out + [WORDS[g] for g in guesses], ahead)
        for p, q, g in zip(ps, qs, guesses, strict=False):
            ok, w = check(p, q, g, r)
            out.append(WORDS[w])
            counted += ok
            if not ok:
                break
        else:
            out.append(WORDS[r.choice(len(WORDS), p=ps[-1])])          # everything was right: the big model gives one more for free
    return out[: len(start) + more], counted
```

```python
def agreement(p: np.ndarray, q: np.ndarray) -> float:
    """How often does a guess count? Exactly as often as both have shares in common."""
    return float(np.minimum(p, q).sum())
```

| File | What is in it |
| --- | --- |
| [guess.py](guess.py) | A quick helper guesses, and the big model checks. By hand, with the proof that nothing changes in the result. |
| [demo.py](demo.py) | Follows a hasty helper and a thorough master, who write a story together. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_guess.py](test_guess.py) | Tests of helper and master. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Simply taking every guess that seems good enough | Then the text becomes worse without anybody noticing. Keep to the rule. |
| Guessing too far ahead | One wrong word makes everything after it worthless |
| A helper that is almost as slow as the master | Then nothing is gained |

## When to use it, and when not

- **Yes:** If one person is waiting for an answer, and should get it quickly
- **No:** If the computer is already busy with many people: then the wrong guesses cost too much

## Try it yourself

1. The helper gives a word 20%, and the master 10%. How often does the guess count?

   <details><summary>Answer</summary>

   In half of the cases.

   </details>

2. Four guesses, and all of them count. How many words are finished after this one look?

   <details><summary>Answer</summary>

   Five: the master adds one more for free.

   </details>

3. The helper is as good as the master. How often does a guess count?

   <details><summary>Answer</summary>

   Always.

   </details>

## Sources

- Leviathan, Kalman and Matias, *Fast Inference from Transformers via Speculative Decoding*, 2023; Chen and others, *Accelerating Large Language Model Decoding with Speculative Sampling*, 2023.

## The same, written in another way

- [16-speculative-decoding-v2](../16-speculative-decoding-v2): with the usual library

---

Large language models. [All projects](../../index.md)
