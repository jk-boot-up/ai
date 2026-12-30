"""Reading a story aloud: a network learns from recordings how a speaker sounds, and then reads texts that nobody has ever read."""

import wave
from pathlib import Path

import numpy as np
import torch
from torch import nn

RATE = 8000                                          # numbers for each second of sound
SOUNDS = {"a": (800, 1200), "e": (450, 2000), "i": (280, 2400), "o": (480, 850), "u": (320, 700), "m": (250, 1000), "n": (260, 1500),
          "l": (380, 1150), "r": (420, 1400),
          "s": (0, 3200), "f": (0, 2200), "h": (0, 700), "c": (0, 1700), "g": (220, 1350), "d": (240, 1650), "t": (0, 2700),
          "k": (0, 1700), "p": (0, 1100)}       # two main pitches; those with 0 only hiss
LETTERS = ["<pad>", " ", ".", "?", *SOUNDS]
STORY = "mia sat at the lake. a small fish came near. are not all fish mute? not at all. it sang a tune for mia."
NARRATOR = {"pitch": 130.0, "mouth": 1.0, "speed": 1.0}
WORDS = ["mia", "tom", "a", "the", "sat", "at", "lake", "small", "fish",
         "came", "near", "sang", "tune", "for", "all", "it", "not", "are", "red", "moon", "slept", "in", "forest", "rat", "ran", "home"]
HOP, FRAME = 80, 512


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


def picture(sound: np.ndarray) -> np.ndarray:
    """For each hundredth of a second: how loud is each of the 257 pitches?"""
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(sound, FRAME // 2), FRAME)[::HOP] * np.hanning(FRAME)
    return np.log(np.abs(np.fft.rfft(frames)) + 0.05)


def ids(text: str) -> torch.Tensor:
    return torch.tensor([LETTERS.index(c) for c in text])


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


def lessons(n: int, seed: int = 0) -> list[str]:
    """Sentences for the recordings, thrown together from words."""
    r = np.random.default_rng(seed)
    return [" ".join(r.choice(WORDS, r.integers(3, 7))) + str(r.choice([".", ".", "?"])) for _ in range(n)]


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


@torch.no_grad()
def read_aloud(net: Speaker, text: str, speed: float = 1.0, pitch: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The sound, the lengths of the letters, and the height of the voice."""
    h, long, high = net.plan(ids(text))
    long = (long / speed).round().clamp_min(2).long()
    return to_sound(net.paint(h, long, high * pitch).numpy()), long.numpy(), (high * pitch).numpy()


def height(sound: np.ndarray) -> float:
    """Measures how high a voice is: after which time does the wave repeat itself?"""
    s = sound - sound.mean()
    same = np.correlate(s, s, "full")[len(s) - 1 :]
    first = RATE // 300
    return RATE / (first + int(same[first : RATE // 75].argmax()))


def vowel(sound: np.ndarray) -> str:
    """Listens which vowel that was: the one whose picture is most similar."""
    p = picture(sound).mean(0)
    known = {v: picture(record(v * 3, 1)[0]).mean(0) for v in "aeiou"}
    return min(known, key=lambda v: np.abs(known[v] - p).mean())


def save(sound: np.ndarray, file: Path) -> None:
    with wave.open(str(file), "wb") as w:
        w.setparams((1, 2, RATE, len(sound), "NONE", ""))
        w.writeframes((sound / np.abs(sound).max() * 28_000).astype("<i2").tobytes())
