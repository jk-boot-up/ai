# A Tiny Assistant from Nothing

**In the beginning, it says a a a a a. A few minutes later, it answers questions that nobody has ever asked it before.**

> **Needs a bigger machine.** The famous assistants have a million times more weights, and have read a good part of the internet. For that, thousands of graphics chips work for months. The order of the steps is the same as here.

![the knowledge from reading, and the manners from the lessons](docs/images/good-manners.svg)

Here, you build a complete assistant, from the first letter to the first conversation. Nothing is downloaded, and nothing is ready-made: the pieces of words, the network, the reading, the good manners, and the chat.

Its world is a village with forty people. It is a million times smaller than the famous assistants. But it is made in exactly the same way, step by step, and when you have seen it once on a small scale, you also understand the large ones.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 78 seconds and about 340 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **tokeniser** | cuts texts into pieces that occur often |
| **pretraining** | guessing the next piece, over and over again, all through the library |
| **instruction tuning** | lessons with questions and good answers |
| **mask** | only the answers count, and not the questions |
| **generalising** | being able to do something that never came up in the lessons |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one step of reading, with n pieces and w weights | O(n · w) | O(n · w) | O(n² · w), for very long texts |
| Time for an answer of m pieces | O(m · w) | O(m · w) | O(m · w) |
| Space | O(w) | O(w) | O(w) |

## The code

From [assistant.py](assistant.py):

```python
class Tokeniser:
    """Begins with single letters, and keeps on joining the pair that stands next to each other most often."""

    def __init__(self, text: str, merges: int = 260) -> None:
        self.joined: list[tuple[str, str]] = []
        words = Counter(re.findall(r" ?[A-Za-z]+| ?[^A-Za-z ]", text))
        parts = {w: list(w) for w in words}
        letters = sorted({c for w in words for c in w} | set(ascii_letters + "?"))
        for _ in range(merges):
            pairs = Counter()
            for w, n in words.items():
                for a, b in zip(parts[w], parts[w][1:], strict=False):
                    pairs[a, b] += n
            if not pairs:
                break
            best = max(pairs, key=lambda p: (pairs[p], p))
            self.joined.append(best)
            parts = {w: self._join(p, best) for w, p in parts.items()}
        self.pieces = [YOU, ME, END, *letters, *("".join(p) for p in self.joined)]
        self.number = {p: i for i, p in enumerate(self.pieces)}

    @staticmethod
    def _join(p: list[str], pair: tuple[str, str]) -> list[str]:
        out, i = [], 0
        while i < len(p):
            two = i + 1 < len(p) and (p[i], p[i + 1]) == pair
            out.append(p[i] + p[i + 1] if two else p[i])
            i += 2 if two else 1
        return out

    def split(self, text: str) -> list[str]:
        out = []
        for w in re.findall(r"<you>|<me>|<end>| ?[A-Za-z]+| ?[^A-Za-z <]", text):
            p = [w] if w in (YOU, ME, END) else list(w)
            for pair in self.joined:
                if len(p) > 1:
                    p = self._join(p, pair)
            out += p
        return out

    def encode(self, text: str) -> list[int]:
        return [self.number[p] for p in self.split(text)]

    def decode(self, ids: list[int]) -> str:
        return "".join(self.pieces[i] for i in ids)
```

```python
class Assistant(nn.Module):
    """The same building plan as the large ones, only a million times smaller."""

    def __init__(self, tok: Tokeniser, size: int = 96, heads: int = 4, layers: int = 2, room: int = 48) -> None:
        super().__init__()
        torch.manual_seed(0)
        self.tok, self.room = tok, room
        self.see, self.where = nn.Embedding(len(tok.pieces), size), nn.Embedding(room, size)
        self.blocks, self.end = nn.Sequential(*(Block(size, heads) for _ in range(layers))), nn.LayerNorm(size)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.end(self.blocks(self.see(x) + self.where(torch.arange(x.shape[1])))) @ self.see.weight.T / 4

    @torch.no_grad()
    def go_on(self, text: str, most: int = 24) -> str:
        """Always takes the most likely next piece, until the model itself says that it has finished."""
        ids = self.tok.encode(text)
        begin = len(ids)
        for _ in range(most):
            nxt = int(self(torch.tensor([ids[-self.room :]]))[0, -1].argmax())
            if self.tok.pieces[nxt] == END:
                break
            ids.append(nxt)
        return self.tok.decode(ids[begin:]).strip()
```

```python
def library(world: dict, n: int = 6000, seed: int = 0) -> str:
    """What it gets to read: sentences about the village, over and over again, in different words. There is not a single question in there."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(n // 3):  # a page is always about one person: two or three sentences
        who = str(rng.choice(NAMES))
        for kind in rng.permutation(list(FACTS))[: rng.integers(2, 4)]:
            out.append(str(rng.choice(TELL[kind])).format(n=who, v=world[who][kind]))
    return " ".join(out)
```

```python
def read(m: Assistant, text: str, steps: int = 700) -> list[float]:
    """The first school: guess the next piece, all through the library."""
    ids, g = torch.tensor(m.tok.encode(text)), torch.Generator().manual_seed(0)
    step = torch.optim.AdamW(m.parameters(), lr=0.003)
    plan, history = torch.optim.lr_scheduler.OneCycleLR(step, 0.003, total_steps=steps), []
    for _ in range(steps):
        at = torch.randint(len(ids) - 33, (24,), generator=g)
        x = torch.stack([ids[a : a + 33] for a in at])
        off = cross_entropy(m(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
        step.zero_grad()
        off.backward()
        step.step()
        plan.step()
        history.append(off.item())
    return history
```

```python
def lessons(world: dict) -> list[tuple[str, str]]:
    """Questions with good answers. About the last eight people, only the house is ever asked. And there are strangers, so that it learns to say no."""
    out = [
        (f"{YOU} {q.format(n=n)}{ME}", f" {REPLY[k].format(n=n, v=world[n][k])}{END}")
        for n in NAMES
        for k in FACTS
        if n not in SHY or k == "colour"
        for q in ASK[k]
    ]
    return out + [(f"{YOU} {q.format(n=n)}{ME}", f" I do not know anybody of that name.{END}") for n in STRANGERS[:12] for k in FACTS for q in ASK[k]]
```

```python
def tune(m: Assistant, talks: list[tuple[str, str]], library_text: str, steps: int = 600) -> None:
    """The second school: only the answers count, and not the questions. In between, it goes on reading a little, so that it does not forget anything."""
    g, step = torch.Generator().manual_seed(1), torch.optim.AdamW(m.parameters(), lr=0.0015)
    ids = torch.tensor(m.tok.encode(library_text))
    pairs = [(m.tok.encode(q), m.tok.encode(a)) for q, a in talks]
    room, ready = max(len(q) + len(a) for q, a in pairs), []
    for q, a in pairs:
        gap = room - len(q) - len(a)
        ready.append(((q + a)[:-1] + [0] * gap, [-100] * (len(q) - 1) + a + [-100] * gap))
    xs, ys = torch.tensor([r[0] for r in ready]), torch.tensor([r[1] for r in ready])
    for _ in range(steps):
        i, at = torch.randint(len(xs), (16,), generator=g), torch.randint(len(ids) - 33, (6,), generator=g)
        z = torch.stack([ids[a : a + 33] for a in at])
        off = cross_entropy(m(xs[i]).flatten(0, 1), ys[i].flatten()) + 0.5 * cross_entropy(m(z[:, :-1]).flatten(0, 1), z[:, 1:].flatten())
        step.zero_grad()
        off.backward()
        step.step()
```

```python
def chat(m: Assistant, question: str) -> str:
    return m.go_on(f"{YOU} {question}{ME}")
```

```python
def exam(m: Assistant, world: dict, names: list[str], kinds: tuple[str, ...] = ("job", "pet")) -> float:
    """How many facts about these people does it know when it is asked?"""
    got = [chat(m, q.format(n=n)) == REPLY[k].format(n=n, v=world[n][k]) for n in names for k in kinds for q in ASK[k]]
    return sum(got) / len(got)
```

| File | What is in it |
| --- | --- |
| [assistant.py](assistant.py) | A tiny assistant from nothing: a tokeniser, a language model, lessons in good manners, and a conversation. Nothing is downloaded. |
| [demo.py](demo.py) | Follows a tiny assistant from its first letter to its first conversation. |
| [test_assistant.py](test_assistant.py) | Tests of the tiny assistant. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Only showing it single, shuffled sentences | Then it does not learn to stay with one person. Whole pages about the same person help. |
| Letting it learn the questions as well | It is supposed to answer, and not to ask. So only the answers count. |
| Forgetting the strangers | If it never sees a question that has no answer, it will always make something up |

## When to use it, and when not

- **Yes:** To understand what is behind the large assistants
- **No:** For real work. There, you take a ready-made model, and give it your own papers.

## Try it yourself

1. There are 40 people with three facts each. How many facts is that?

   <details><summary>Answer</summary>

   120.

   </details>

2. Nobody has ever asked about Inga's job in the lessons. How does it know the answer?

   <details><summary>Answer</summary>

   From reading. The lessons only taught it how to answer, and not what.

   </details>

3. Why does it stop after its answer?

   <details><summary>Answer</summary>

   Every good answer in the lessons ends with a special sign, and it has learned to write that as well.

   </details>

## Sources

- Radford and others, *Improving Language Understanding by Generative Pre-Training*, 2018; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022; Allen-Zhu and Li, *Physics of Language Models: Knowledge Storage and Extraction*, 2023.

---

Putting it together. [All projects](../../index.md)
