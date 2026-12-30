# Speech Recognition

**A voice message is only air that trembles. How does it become a written sentence?**

> **Needs a bigger machine.** A small finished model for real speech has about 75 million weights, and runs on any computer. It has learned from hundreds of thousands of hours of speech.

![each sound has its own pattern](docs/images/a-picture-of-the-sound.svg)

Somebody leaves you a voice message, and your telephone writes it down. Between the two lie three steps: a picture of the sound, a guess for every moment, and a clever way of squeezing it all together.

Here, you go through them one by one. The voices are made by the program itself, so nothing has to be downloaded. Each speaker sounds different: high or low, quick or slow.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 39 seconds and about 400 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **spectrogram** | a picture of the sound: which pitches are loud, and when |
| **formant** | the pitches by which you recognise a vowel |
| **CTC** | a way of learning without knowing when each letter was spoken |
| **word error rate** | how many words have to be corrected |
| **augmentation** | practising with noise, so that it does not disturb later |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for a message of n moments | O(n) | O(n) | O(n) |
| Space | O(n) | O(n) | O(n) |
| Mistakes | a quiet room: hardly any | a different surrounding: some | noise that was never practised: everything |

The voices are artificial and simple. Real speech is much more varied, and needs a much larger model, but the steps are the same.

## The code

From [voice.py](voice.py):

```python
def say(text: str, who: dict[str, float], r: np.random.Generator) -> np.ndarray:
    """Produces the sound of a text, letter by letter."""
    out = [np.zeros(300)]
    for ch in text:
        n = int(RATE * (0.075 if ch in "tkp" else 0.09) / who["speed"] * r.uniform(0.85, 1.15))
        t = np.arange(n) / RATE
        edge = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 100)
        if ch == " ":
            out.append(np.zeros(n))
            continue
        low, high = (f * who["mouth"] for f in SOUNDS[ch])
        if low:
            tones = np.arange(1, 25) * who["pitch"]
            loud = np.exp(-(((tones - low) / 130) ** 2)) + 0.6 * np.exp(-(((tones - high) / 180) ** 2)) + 0.01
            wave = (loud[:, None] * np.sin(2 * np.pi * tones[:, None] * t)).sum(0)
        else:
            hiss = np.fft.rfft(r.normal(size=n))
            f = np.fft.rfftfreq(n, 1 / RATE)
            wave = 2.5 * np.fft.irfft(hiss * np.exp(-(((f - high) / 350) ** 2)), n)
        out.append(wave * edge * (0.7 if ch in "mnlr" else 1))
    return np.concatenate([*out, np.zeros(300)])
```

```python
def picture(sound: np.ndarray, noise: float = 0.0, seed: int = 0) -> np.ndarray:
    """A picture of the sound: for each hundredth of a second, how loud is each pitch? (spectrogram with 40 rows)"""
    sound = sound + noise * np.random.default_rng(seed).normal(size=len(sound))
    frames = np.lib.stride_tricks.sliding_window_view(sound, 256)[::80] * np.hanning(256)
    loud = np.abs(np.fft.rfft(frames))[:, 1:121].reshape(len(frames), 40, 3).mean(2)
    return np.log(loud + 0.3)
```

```python
def recordings(n: int, seed: int = 0, noise: float = 0.05) -> tuple[list[np.ndarray], list[str]]:
    r = np.random.default_rng(seed)
    texts = [sentence(r) for _ in range(n)]
    return [picture(say(t, speaker(r), r), noise, seed + i) for i, t in enumerate(texts)], texts
```

```python
class Ear(nn.Module):
    """Looks at the picture of the sound from left to right and from right to left, and says for each moment which letter could be there."""

    def __init__(self, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.near = nn.Sequential(nn.Conv1d(40, size, 5, 2, 2), nn.ReLU())
        self.both = nn.GRU(size, size, batch_first=True, bidirectional=True)
        self.out = nn.Linear(2 * size, len(LETTERS))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.both(self.near(x.transpose(1, 2)).transpose(1, 2))[0]).log_softmax(2)
```

```python
def learn(ear: Ear, pictures: list[np.ndarray], texts: list[str], steps: int = 300, rate: float = 0.006, seed: int = 0) -> list[float]:
    """Nobody says when each letter was spoken. All possible ways of dividing the text over the time are added up (CTC)."""
    g, way, history = torch.Generator().manual_seed(seed), torch.optim.AdamW(ear.parameters(), rate), []
    plan, ctc = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps), nn.CTCLoss(zero_infinity=True)
    for _ in range(steps):
        i = torch.randint(len(texts), (24,), generator=g).tolist()
        x, long = together([pictures[k] for k in i])
        want = torch.tensor([LETTERS.index(c) for k in i for c in texts[k]])
        loss = ctc(ear(x).transpose(0, 1), want, long, torch.tensor([len(texts[k]) for k in i]))
        way.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(ear.parameters(), 1.0)
        way.step()
        plan.step()
        history.append(loss.item())
    return history
```

```python
def squeeze(row: str) -> str:
    """aa--nn-nn-a becomes anna: first, equal neighbours become one, and then the signs for "nothing new" disappear."""
    return "".join(c for i, c in enumerate(row) if i == 0 or c != row[i - 1]).replace("-", "")
```

```python
@torch.no_grad()
def write_down(ear: Ear, pictures: list[np.ndarray]) -> tuple[list[str], list[str]]:
    """The texts, and what the ear said for each moment."""
    x, long = together(pictures)
    raw = ["".join(LETTERS[i] for i in row[:n]) for row, n in zip(ear(x).argmax(2).tolist(), long.tolist(), strict=True)]
    return [" ".join(squeeze(r).split()) for r in raw], raw
```

```python
def word_errors(heard: list[str], really: list[str]) -> float:
    return sum(steps_between(r.split(), h.split()) for h, r in zip(heard, really, strict=True)) / sum(len(r.split()) for r in really)
```

```python
def correct(text: str) -> str:
    """Replaces every word by the most similar one from the dictionary."""
    return " ".join(min(WORDS, key=lambda w: steps_between(list(w), list(t))) for t in text.split())
```

| File | What is in it |
| --- | --- |
| [voice.py](voice.py) | Writing down a voice message: from the sound to a picture of the sound, and from there to letters. |
| [demo.py](demo.py) | Follows a voice message from the first sound to the written text. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_voice.py](test_voice.py) | Tests of the voice and of the ear. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Practising only in a quiet room | In the street, nothing works any more. Mix in noise. |
| Removing the empty signs first | Then the two n in anna become one. First squeeze, and only then remove. |
| Correcting names with a dictionary | Names are often not in it, and get replaced by something else |

## When to use it, and when not

- **Yes:** Messages, subtitles, minutes of a meeting
- **No:** If a mistake would be dangerous, and nobody checks the text

## Try it yourself

1. What becomes of: aa-nn-nn-a?

   <details><summary>Answer</summary>

   anna.

   </details>

2. Said: a b c d. Heard: a x c. How many mistakes are there?

   <details><summary>Answer</summary>

   Two: one word is wrong, and one is missing. So 50%.

   </details>

3. Why does a double letter need an empty sign in between?

   <details><summary>Answer</summary>

   Otherwise, the two would be squeezed into one.

   </details>

## Sources

- Graves and others, *Connectionist Temporal Classification*, 2006; Radford and others, *Robust Speech Recognition via Large-Scale Weak Supervision*, 2022.

---

Hearing, seeing and speaking. [All projects](../../index.md)
