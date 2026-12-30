# Word Embeddings with PyTorch

**Every word starts at a random place. Then it moves towards its neighbours and away from strangers.**

![words with the same friends end up together](docs/images/they-find-each-other.svg)

You do not have to count the neighbours. You can let the words find their own places: each word tries to guess its neighbours, and whenever it is wrong, the points move a little.

That needs no large table, and it works with billions of words. Every language model begins with exactly such a table of points.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 9 seconds and about 290 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **embedding layer** | a table: look up the row of a word |
| **one-hot** | a list of zeros with a single one |
| **skip-gram** | guess the neighbours from the word in the middle |
| **negative sampling** | random strangers as examples of no |
| **dimension** | how many numbers each word gets |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round, m meetings, k strangers, d numbers | O(m · k · d) | the same | the same |
| Looking a word up | O(d) | O(d) | O(d) |
| Space, v words | O(v · d) | O(v · d) | O(v · d) |

## The code

From [words.py](words.py):

```python
class Points(nn.Module):
    """Two points for every word: one as the word itself, and one as a neighbour."""

    def __init__(self, sentences: list[list[str]], numbers: int = 16, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.words = sorted({w for s in sentences for w in s})
        self.place = {w: i for i, w in enumerate(self.words)}
        self.word, self.neighbour = nn.Embedding(len(self.words), numbers), nn.Embedding(len(self.words), numbers)
        nn.init.normal_(self.word.weight, std=0.1)
        nn.init.zeros_(self.neighbour.weight)

    def meetings(self, sentences: list[list[str]], near: int = 3) -> torch.Tensor:
        """All pairs of neighbours: who, and with whom."""
        found = []
        for s in sentences:
            ids = [self.place[w] for w in s]
            found += [(a, b) for i, a in enumerate(ids) for b in ids[max(0, i - near) : i] + ids[i + 1 : i + 1 + near]]
        return torch.tensor(found)

    def loss(self, who: torch.Tensor, whom: torch.Tensor, strangers: torch.Tensor) -> torch.Tensor:
        """True neighbours should point the same way, and random strangers should not."""
        a = self.word(who)
        yes = (a * self.neighbour(whom)).sum(1)
        no = torch.einsum("bn,bkn->bk", a, self.neighbour(strangers))
        return -(nn.functional.logsigmoid(yes) + nn.functional.logsigmoid(-no).sum(1)).mean()

    def learn(self, sentences: list[list[str]], rounds: int = 3, strangers: int = 5, batch: int = 512, rate: float = 0.01) -> list[float]:
        met = self.meetings(sentences)
        often = torch.bincount(met[:, 1], minlength=len(self.words)).float() ** 0.75
        way, history = torch.optim.Adam(self.parameters(), rate), []
        for _ in range(rounds):
            total = 0.0
            for part in torch.randperm(len(met)).split(batch):
                way.zero_grad()
                loss = self.loss(met[part, 0], met[part, 1], torch.multinomial(often, len(part) * strangers, True).view(-1, strangers))
                loss.backward()
                way.step()
                total += loss.item() * len(part)
            history.append(total / len(met))
        return history

    @torch.no_grad()
    def nearest(self, word: str, how_many: int = 4) -> list[str]:
        p = nn.functional.normalize(self.word.weight, dim=1)
        order = (p @ p[self.place[word]]).argsort(descending=True).tolist()
        return [self.words[i] for i in order if self.words[i] != word][:how_many]

    @torch.no_grad()
    def tidy(self) -> float:
        """The share of the four nearest words that belong to the same group."""
        hits = [w in g for g in GROUPS.values() for x in g for w in self.nearest(x)]
        return sum(hits) / len(hits)
```

```python
def texts(n: int = 3000, seed: int = 0) -> list[list[str]]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        kind = r.choice(list(GROUPS))
        out.append(r.choice(PATTERNS[kind]).format(r.choice(GROUPS[kind])).split())
    return out
```

| File | What is in it |
| --- | --- |
| [words.py](words.py) | Words as points, learned with PyTorch: guess the neighbours, and the points move to where they belong. |
| [demo.py](demo.py) | Follows words that begin at random places and move until they lie next to their friends. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_words.py](test_words.py) | Tests of the learned points. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Multiplying with a table of zeros and ones | Just take the row. It is the same, and thousands of times faster. |
| Showing only true neighbours | Then all words move to the same place. Strangers must push them apart. |
| Too few numbers | In 2 numbers, there is not enough room for all the groups |

## When to use it, and when not

- **Yes:** As the first layer of every network that reads words
- **No:** Training your own points on a few sentences, if there are ready-made ones

## Try it yourself

1. 80 words with 16 numbers each. How many weights are there?

   <details><summary>Answer</summary>

   1,280.

   </details>

2. Before learning, 10% are from the same group. Is that surprising?

   <details><summary>Answer</summary>

   No. There are 80 words, and only 4 others in each group, so chance alone gives about 5%. A few hits come by luck.

   </details>

3. Why are frequent strangers drawn a little less often than they occur?

   <details><summary>Answer</summary>

   Otherwise "the" would nearly always be the stranger. That is what the power of 0.75 does.

   </details>

## Sources

- Mikolov and others, *Distributed Representations of Words and Phrases and their Compositionality*, 2013.

## The same, written in another way

- [03-word-embeddings-v1](../03-word-embeddings-v1): by hand

---

Words and sequences. [All projects](../../index.md)
