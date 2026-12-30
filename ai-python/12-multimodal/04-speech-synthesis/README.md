# Speech Synthesis

**On the paper, there are only letters. How long is the a? Where does the voice rise? A network has to decide all that, before it can read aloud.**

> **Needs a bigger machine.** Finished models for natural voices have between 80 million and a few billion weights. The small ones run on any computer.

![how long, how high, and what sound](docs/images/three-questions.svg)

A computer that reads aloud has to add a lot that is not in the text: how long each sound is, how high the voice is, and how one sound flows into the next.

Here, a small network learns this from the recordings of a speaker, and then reads a story that it does not know. At the end, a sound file is written that you can listen to. The speaker is artificial, so nothing has to be downloaded, and no real person's voice is copied.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 27 seconds and about 380 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **text to speech** | from the letter to the sound |
| **prosody** | the melody and the rhythm of speech |
| **duration model** | decides how long each sound takes |
| **vocoder** | turns the picture of the sound back into sound |
| **phase** | where a wave begins: not in the picture, so it has to be guessed |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to paint n letters | O(n) | O(n) | O(n) |
| Time to find the sound, k corrections, t moments | O(k · t) | O(k · t) | O(k · t) |
| Space | O(t) | O(t) | O(t) |

The voice sounds like a simple robot. You can listen to the file: change the folder in the demo, and open story.wav.

## The code

From [aloud.py](aloud.py):

```python
def melody(text: str) -> np.ndarray:
    """How high is the voice at each letter? In a sentence it slowly falls, and in a question it rises at the end."""
    out = np.ones(len(text))
    start = 0
    for i, ch in enumerate(text):
        if ch in ".?":
            n = i - start + 1
            out[start : i + 1] = np.linspace(1.12, 0.88, n)
            if ch == "?":
                k = min(6, n)
                out[i + 1 - k : i + 1] = np.linspace(1.0, 1.45, k)
            start = i + 1
    return out
```

```python
def record(text: str, seed: int = 0, who: dict[str, float] = NARRATOR) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The speaker reads a text. Returns the sound, how many hundredths of a second each letter takes, and how high the voice was."""
    r, out, long = np.random.default_rng(seed), [], []
    high_low = melody(text) * who["pitch"]
    turn = np.zeros(24)
    for ch, pitch in zip(text, high_low, strict=True):
        frames = max(2, round({" ": 6, ".": 22, "?": 22}.get(ch, 7 if ch in "tkp" else 11 if ch in "aeiou" else 8) / who["speed"] * r.uniform(0.9, 1.1)))
        n, long = frames * HOP, [*long, frames]
        if ch in " .?":
            out.append(np.zeros(n))
            continue
        t, (low, high) = np.arange(n) / RATE, (f * who["mouth"] for f in SOUNDS[ch])
        edge = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 80)
        if low:
            tones = np.arange(1, 25) * pitch
            loud = np.exp(-(((tones - low) / 130) ** 2)) + 0.6 * np.exp(-(((tones - high) / 180) ** 2)) + 0.01
            sound = (loud[:, None] * np.sin(2 * np.pi * tones[:, None] * t + turn[:, None])).sum(0)
            turn = (turn + 2 * np.pi * tones * n / RATE) % (2 * np.pi)
        else:
            f = np.fft.rfftfreq(n, 1 / RATE)
            sound = 2.5 * np.fft.irfft(np.fft.rfft(r.normal(size=n)) * np.exp(-(((f - high) / 350) ** 2)), n)
        out.append(sound * edge)
    return np.concatenate(out), np.array(long), high_low
```

```python
def picture(sound: np.ndarray) -> np.ndarray:
    """For each hundredth of a second: how loud is each of the 257 pitches?"""
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(sound, FRAME // 2), FRAME)[::HOP] * np.hanning(FRAME)
    return np.log(np.abs(np.fft.rfft(frames)) + 0.05)
```

```python
class Speaker(nn.Module):
    """Three small networks: how long is each letter, how high is the voice, and what does the picture of the sound look like?"""

    def __init__(self, size: int = 64, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.letters = nn.Embedding(len(LETTERS), size)
        self.around = nn.GRU(size, size, batch_first=True, bidirectional=True)
        self.length, self.height = nn.Linear(2 * size, 1), nn.Linear(2 * size, 1)
        self.draw = nn.Sequential(nn.Linear(2 * size + 20, 192), nn.ReLU(), nn.Linear(192, 192), nn.ReLU(), nn.Linear(192, FRAME // 2 + 1))

    def plan(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        """For each letter: what surrounds it, how many hundredths of a second, and how high (1 is normal)."""
        h = self.around(self.letters(x)[None])[0][0]
        return h, self.length(h)[:, 0].exp() * 8, 1 + 0.3 * self.height(h)[:, 0]

    def paint(self, h: torch.Tensor, long: torch.Tensor, high: torch.Tensor) -> torch.Tensor:
        """Every letter is stretched to its length. Then each moment is painted: which letter, how far into it, and how high."""
        i = torch.repeat_interleave(torch.arange(len(long)), long)
        inside = torch.cat([(torch.arange(int(n)) + 0.5) / int(n) for n in long])
        pitch = (high[i] - 1)[:, None] * 6.0 * torch.arange(1, 9) ** 1.6        # a fine ruler, so that small differences count, too
        extra = torch.stack([inside, 1 - inside, (inside * torch.pi).sin(), high[i]], 1)
        return self.draw(torch.cat([h[i], extra, pitch.sin(), pitch.cos()], 1))
```

```python
def learn(net: Speaker, texts: list[str], steps: int = 850, rate: float = 0.003, seed: int = 0) -> list[float]:
    """The speaker has read each sentence in a different pitch, so that the network notices what the pitch does to the picture."""
    tape = []
    for i, t in enumerate(texts):
        sound, long, high = record(t, i, {**NARRATOR, "pitch": NARRATOR["pitch"] * (0.8 + 0.6 * (i * 0.618 % 1))})
        p = picture(sound)[: long.sum()]
        tape.append((ids(t), torch.tensor(melody(t), dtype=torch.float32), torch.tensor(long),
                     torch.tensor(high / NARRATOR["pitch"], dtype=torch.float32), torch.tensor(p, dtype=torch.float32)))
    g, way, history = torch.Generator().manual_seed(seed), torch.optim.AdamW(net.parameters(), rate), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        way.zero_grad()
        total = 0.0
        for k in torch.randint(len(tape), (4,), generator=g).tolist():
            x, tune, long, high, want = tape[k]
            h, n, up = net.plan(x)
            loss = (net.paint(h, long, high) - want).abs().mean() + ((n / long).log() ** 2).mean() + 20 * ((up - tune) ** 2).mean()
            loss.backward()
            total += loss.item() / 4
        way.step()
        plan.step()
        history.append(total)
    return history
```

```python
def to_sound(painted: np.ndarray, rounds: int = 40, seed: int = 0) -> np.ndarray:
    """From the picture back to the sound. The picture says how loud each pitch is, but not where its wave begins.
    So it guesses, listens, and corrects itself, again and again (Griffin and Lim)."""
    loud = np.maximum(np.exp(painted) - 0.05, 0)
    window, n = np.hanning(FRAME), len(loud)
    turn = np.exp(2j * np.pi * np.random.default_rng(seed).random(loud.shape))
    at = np.arange(n)[:, None] * HOP + np.arange(FRAME)
    weight = np.zeros(n * HOP + FRAME)
    np.add.at(weight, at, window**2)
    for _ in range(rounds + 1):
        sound = np.zeros(len(weight))
        np.add.at(sound, at, np.fft.irfft(loud * turn, FRAME) * window)
        sound /= np.maximum(weight, 1e-3)
        z = np.fft.rfft(sound[at] * window)
        turn = z / np.maximum(np.abs(z), 1e-9)
    return sound[FRAME // 2 : FRAME // 2 + n * HOP]
```

```python
@torch.no_grad()
def read_aloud(net: Speaker, text: str, speed: float = 1.0, pitch: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The sound, the lengths of the letters, and the height of the voice."""
    h, long, high = net.plan(ids(text))
    long = (long / speed).round().clamp_min(2).long()
    return to_sound(net.paint(h, long, high * pitch).numpy()), long.numpy(), (high * pitch).numpy()
```

```python
def height(sound: np.ndarray) -> float:
    """Measures how high a voice is: after which time does the wave repeat itself?"""
    s = sound - sound.mean()
    same = np.correlate(s, s, "full")[len(s) - 1 :]
    first = RATE // 300
    return RATE / (first + int(same[first : RATE // 75].argmax()))
```

```python
def save(sound: np.ndarray, file: Path) -> None:
    with wave.open(str(file), "wb") as w:
        w.setparams((1, 2, RATE, len(sound), "NONE", ""))
        w.writeframes((sound / np.abs(sound).max() * 28_000).astype("<i2").tobytes())
```

| File | What is in it |
| --- | --- |
| [aloud.py](aloud.py) | Reading a story aloud: a network learns from recordings how a speaker sounds, and then reads texts that nobody has ever read. |
| [demo.py](demo.py) | Follows a little story from the paper to the loudspeaker. |
| [test_aloud.py](test_aloud.py) | Tests of reading aloud. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Copying the voice of a real person without asking | That is forbidden in many places, and can do great harm. Ask first, and label it. |
| Making all sounds equally long | Then it sounds like an old robot |
| Forgetting the punctuation | Without it, there are no pauses, and a question does not sound like one |

## When to use it, and when not

- **Yes:** Books for blind people, announcements, language courses
- **No:** If people might believe that a real person is speaking, and nobody tells them

## Try it yourself

1. A sentence has 1.4 seconds. How long is it if it is read 1.5 times as quickly?

   <details><summary>Answer</summary>

   About 0.9 seconds.

   </details>

2. Why is the picture not enough to get the sound back at once?

   <details><summary>Answer</summary>

   It shows how loud each pitch is, but not where each wave begins.

   </details>

3. What is different in a question?

   <details><summary>Answer</summary>

   The voice rises at the end, in place of falling.

   </details>

## Sources

- Ren and others, *FastSpeech*, 2019; Griffin and Lim, *Signal Estimation from Modified Short-Time Fourier Transform*, 1984.

---

Hearing, seeing and speaking. [All projects](../../index.md)
