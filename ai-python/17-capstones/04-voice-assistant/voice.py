"""The ear and the mouth of the assistant: the speech recognition from the chapter about sound, with the words of a kitchen."""

import numpy as np
import torch
from torch import nn

RATE = 8000                                          # numbers for each second of sound
SOUNDS = {"a": (800, 1200), "e": (450, 2000), "i": (280, 2400), "o": (480, 850), "u": (320, 700), "m": (250, 1000), "n": (260, 1500),
          "l": (380, 1150), "r": (420, 1400),
          "s": (0, 3200), "f": (0, 2200), "t": (0, 2700), "k": (0, 1700), "p": (0, 1100)}       # two main pitches; those with 0 only hiss
LETTERS = ["-", " ", *SOUNDS]                        # "-" stands for: nothing new
WORDS = ["nora", "timer", "nine", "one", "ten", "minutes", "note", "milk", "tea", "salt", "rolls", "list", "all", "notes",
         "lamp", "on", "off", "is", "it", "late", "stop", "please", "name", "a", "star", "tree", "for", "to", "eat", "soup", "make", "me", "some"]


def speaker(r: np.random.Generator) -> dict[str, float]:
    """Everybody sounds different: higher or lower, quicker or slower, and with another mouth."""
    return {"pitch": r.uniform(90, 220), "mouth": r.uniform(0.9, 1.12), "speed": r.uniform(0.8, 1.25)}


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


def picture(sound: np.ndarray, noise: float = 0.0, seed: int = 0) -> np.ndarray:
    """A picture of the sound: for each hundredth of a second, how loud is each pitch? (spectrogram with 40 rows)"""
    sound = sound + noise * np.random.default_rng(seed).normal(size=len(sound))
    frames = np.lib.stride_tricks.sliding_window_view(sound, 256)[::80] * np.hanning(256)
    loud = np.abs(np.fft.rfft(frames))[:, 1:121].reshape(len(frames), 40, 3).mean(2)
    return np.log(loud + 0.3)


def sentence(r: np.random.Generator) -> str:
    return " ".join(r.choice(WORDS, r.integers(2, 6)))


def recordings(n: int, seed: int = 0, noise: float = 0.05) -> tuple[list[np.ndarray], list[str]]:
    r = np.random.default_rng(seed)
    texts = [sentence(r) for _ in range(n)]
    return [picture(say(t, speaker(r), r), noise, seed + i) for i, t in enumerate(texts)], texts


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


def together(pictures: list[np.ndarray]) -> tuple[torch.Tensor, torch.Tensor]:
    """Puts recordings of different lengths into one table. Also returns how long each is after the ear has halved it."""
    x = torch.full((len(pictures), max(map(len, pictures)), 40), float(np.log(0.3)))
    for i, p in enumerate(pictures):
        x[i, : len(p)] = torch.tensor(p, dtype=torch.float32)
    return x, torch.tensor([(len(p) + 1) // 2 for p in pictures])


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


def squeeze(row: str) -> str:
    """aa--nn-nn-a becomes anna: first, equal neighbours become one, and then the signs for "nothing new" disappear."""
    return "".join(c for i, c in enumerate(row) if i == 0 or c != row[i - 1]).replace("-", "")


@torch.no_grad()
def write_down(ear: Ear, pictures: list[np.ndarray]) -> tuple[list[str], list[str]]:
    """The texts, and what the ear said for each moment."""
    x, long = together(pictures)
    raw = ["".join(LETTERS[i] for i in row[:n]) for row, n in zip(ear(x).argmax(2).tolist(), long.tolist(), strict=True)]
    return [" ".join(squeeze(r).split()) for r in raw], raw


def steps_between(a: list[str], b: list[str]) -> int:
    """How many words have to be changed, added or left out to get from a to b?"""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        last, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            last, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, last + (x != y))
    return row[-1]


def word_errors(heard: list[str], really: list[str]) -> float:
    return sum(steps_between(r.split(), h.split()) for h, r in zip(heard, really, strict=True)) / sum(len(r.split()) for r in really)


def correct(text: str) -> str:
    """Replaces every word by the most similar one from the dictionary."""
    return " ".join(min(WORDS, key=lambda w: steps_between(list(w), list(t))) for t in text.split())
