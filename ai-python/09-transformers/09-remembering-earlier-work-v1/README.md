# Remembering Earlier Work

**Why does the first word take so long, and then the text flows? The model takes notes.**

![earlier words never change](docs/images/take-notes.svg)

A language model reads everything again for each new word. That sounds like a terrible waste, and it would be one.

But nothing of what it has worked out about the earlier words changes. So it writes it down. This small trick makes chat programs hundreds of times faster, and the result stays exactly the same.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 5 seconds and about 450 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **KV cache** | the notes: labels and contents of all earlier words |
| **prefill** | reading the question; that is why the first word takes longer |
| **decode** | writing word by word, with the notes |
| **time to first token** | how long one waits for the first word |
| **cache** | something is kept so that it need not be worked out again |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Work for one more word, n before it | with notes: O(n · d + d²) | without: O(n² · d + n · d²) | without: O(n² · d + n · d²) |
| Work for a text of n words | with notes: O(n² · d + n · d²) | without: O(n³ · d + n² · d²) | without: O(n³ · d + n² · d²) |
| Space for the notes, f floors | O(n · d · f) | O(n · d · f) | O(n · d · f) |

## The code

From [memory.py](memory.py):

```python
def read(self, words: list[int], memory: list[tuple[np.ndarray, np.ndarray]] | None = None) -> np.ndarray:
    """Reads the words, and returns points for the next one. With a memory, `words` are only the new ones:
    the labels and contents of all earlier words are still there, and the new ones are added to them."""
    x, n = self.words[words], len(words)
    for i, p in enumerate(self.floors):
        q, k, v = (self.times(x, p[a]).reshape(n, self.heads, -1).transpose(1, 0, 2) for a in "QKV")
        if memory is not None:
            if len(memory) > i:
                k, v = np.concatenate([memory[i][0], k], 1), np.concatenate([memory[i][1], v], 1)
                memory[i] = (k, v)
            else:
                memory.append((k, v))
        points = self.times(q, k.transpose(0, 2, 1)) / np.sqrt(k.shape[2])
        everybody = k.shape[1]
        points = np.where(np.tri(n, everybody, everybody - n, dtype=bool), points, -np.inf)
        x = x + self.times(self.times(softmax(points), v).transpose(1, 0, 2).reshape(n, -1), p["O"])
        x = x + self.times(np.maximum(self.times(x, p["W1"]), 0), p["W2"])
        x = x / np.sqrt((x**2).mean(-1, keepdims=True))
    return self.times(x[-1:], self.words.T)[0]
```

```python
def write(m: Model, start: list[int], more: int, remember: bool) -> tuple[list[int], list[int]]:
    """Writes `more` words. Returns the text, and how much work each new word was."""
    text, work, memory = list(start), [], [] if remember else None
    new = text
    for _ in range(more):
        before = m.work
        points = m.read(new if remember else text, memory)
        work.append(m.work - before)
        text = [*text, int(points.argmax())]
        new = text[-1:]
    return text, work
```

```python
def room(memory: list[tuple[np.ndarray, np.ndarray]]) -> int:
    """How many numbers are in the memory?"""
    return sum(k.size + v.size for k, v in memory)
```

| File | What is in it |
| --- | --- |
| [memory.py](memory.py) | Why the second word comes faster than the first. By hand: keep what has already been worked out. |
| [demo.py](demo.py) | Follows a writer who reads everything from the beginning for each new word, and one who takes notes. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_memory.py](test_memory.py) | Tests of the notes. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Beginning to count the places from zero again for the new word | It has to get the place after all the earlier ones |
| Changing something in the earlier text | Then all the notes after that place are wrong |
| Notes for a model that looks in both directions | There, a new word changes all the earlier ones. It only works if nobody looks ahead. |

## When to use it, and when not

- **Yes:** Whenever a model writes
- **No:** In training: there, all the words are known, and they are worked out at the same time

## Try it yourself

1. Which of question, label and content need not be written down?

   <details><summary>Answer</summary>

   The question: only the new word asks something.

   </details>

2. A text has 100 words, and one is added. How many words are read with notes?

   <details><summary>Answer</summary>

   Only 1.

   </details>

3. Why does each further word cost a tiny bit more?

   <details><summary>Answer</summary>

   It has to look at one more earlier word.

   </details>

## Sources

- Pope and others, *Efficiently Scaling Transformer Inference*, 2023.

## The same, written in another way

- [09-remembering-earlier-work-v2](../09-remembering-earlier-work-v2): with the usual library

---

Transformers. [All projects](../../index.md)
