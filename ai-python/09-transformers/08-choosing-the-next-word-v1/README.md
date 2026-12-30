# Choosing the Next Word

**Always the safest word is boring, and any word at all is nonsense. In between lies good writing.**

![safe, but terribly boring](docs/images/always-the-safest-word.svg)

A language model does not give a word. It gives points for every word. Somebody still has to choose, and this choice decides whether a text is dull, lively or crazy.

This is why the same question can get a different answer each time. All the usual ways of choosing are calculated here by hand.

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
| **sampling** | throwing a dice with uneven sides |
| **greedy** | always the likeliest word |
| **temperature** | the warmth: how much of a chance the unlikely words get |
| **top-k** | only the k best may take part |
| **top-p** | as many of the best as make up a certain share |
| **beam search** | keeping several drafts, and deciding at the end |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one choice, m words | greedy: O(m) | with sorting: O(m log m) | O(m log m) |
| Several drafts, width b, length n | O(b · n · m) | O(b · n · m) | O(b · n · m) |
| Space | O(m) | O(m) | O(m + b · n) |

## The code

From [choose.py](choose.py):

```python
def chances(points: dict[str, float], warmth: float = 1.0) -> dict[str, float]:
    """Points become chances. Cold (below 1) makes the favourites stronger, and warm (above 1) gives the others a chance as well."""
    top = max(points.values())
    e = {w: math.exp((p - top) / warmth) for w, p in points.items()}
    total = sum(e.values())
    return {w: v / total for w, v in e.items()}
```

```python
def only_best(points: dict[str, float], k: int) -> dict[str, float]:
    """Top-k: only the k best ones may take part."""
    return dict(sorted(points.items(), key=lambda x: -x[1])[:k])
```

```python
def only_likely(points: dict[str, float], share: float) -> dict[str, float]:
    """Top-p: as many of the best ones as are needed to reach this share. If it is sure, these are few, and if not, many."""
    kept, total = {}, 0.0
    for w, p in sorted(chances(points).items(), key=lambda x: -x[1]):
        if total >= share:
            break
        kept[w] = points[w]
        total += p
    return kept
```

```python
def not_again(points: dict[str, float], written: list[str], penalty: float = 1.5) -> dict[str, float]:
    """Takes points away from everything that has already been written, once for each time."""
    return {w: p - penalty * written.count(w) for w, p in points.items()}
```

```python
def draw(points: dict[str, float], r: random.Random, warmth: float = 1.0) -> str:
    c = chances(points, warmth)
    return r.choices(list(c), list(c.values()))[0]
```

```python
def several_drafts(width: int) -> tuple[list[str], float]:
    """Beam search: always keeps the best few drafts, and only decides at the end."""
    drafts, done = [(1.0, ["<start>"])], []
    while drafts:
        longer = [(c * p, [*ws, w]) for c, ws in drafts for w, p in NEXT[ws[-1]].items()]
        longer.sort(key=lambda x: -x[0])
        done += [d for d in longer[:width] if d[1][-1] == "<end>"]
        drafts = [d for d in longer[:width] if d[1][-1] != "<end>"]
    chance, words = max(done)
    return words[1:-1], chance
```

| File | What is in it |
| --- | --- |
| [choose.py](choose.py) | Careful or adventurous writing, by hand: from points for every word to one word. |
| [demo.py](demo.py) | Follows a cook who has to decide what else goes into the soup. |
| [test_choose.py](test_choose.py) | Tests of choosing. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Dividing by a warmth of zero | Zero means: always the likeliest. This case has to be treated separately. |
| Very warm, without cutting anything off | There are so many unlikely words that together they are chosen quite often |
| Punishing repetition too hard | Then even the word "the" may no longer be used |

## When to use it, and when not

- **Yes:** Cold for facts and programs, warm for stories and ideas
- **No:** Several drafts for free conversation: the likeliest sentence is often the dullest

## Try it yourself

1. Two words have the same number of points. How likely is each of them with a warmth of 5?

   <details><summary>Answer</summary>

   50%, as with every warmth.

   </details>

2. The chances are 60%, 30% and 10%. Which are left if we want 80%?

   <details><summary>Answer</summary>

   The first two: 60% is not enough, and 90% is.

   </details>

3. The first way has the chances 0.5, 0.4 and 0.6. How likely is the whole sentence?

   <details><summary>Answer</summary>

   0.5 · 0.4 · 0.6 = 12%.

   </details>

## Sources

- Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2020; Fan, Lewis and Dauphin, *Hierarchical Neural Story Generation*, 2018.

## The same, written in another way

- [08-choosing-the-next-word-v2](../08-choosing-the-next-word-v2): with the usual library

---

Transformers. [All projects](../../index.md)
