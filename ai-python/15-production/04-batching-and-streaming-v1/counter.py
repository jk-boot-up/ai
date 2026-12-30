"""Many visitors at the same time: a graphics chip as a bus, on a clock that is calculated."""

from dataclasses import dataclass

import numpy as np

START, EACH = 20.0, 1.0        # one step of the model takes 20 thousandths of a second, and one more for each visitor on board


@dataclass
class Visitor:
    came: float                # when the question arrives, in thousandths of a second
    words: int                 # how many words the answer will have: nobody knows this beforehand
    first: float = 0.0         # when the first word was there
    done: float = 0.0


def visitors(n: int = 200, per_second: float = 4, seed: int = 0) -> list[Visitor]:
    """They come whenever they like. Most answers are short, and a few are very long."""
    rng = np.random.default_rng(seed)
    came = np.cumsum(rng.exponential(1000 / per_second, n))
    return [Visitor(float(t), int(w)) for t, w in zip(came, np.clip(rng.lognormal(3.5, 0.9, n), 5, 400), strict=True)]


def one_by_one(line: list[Visitor]) -> list[Visitor]:
    """Everybody waits until the one in front has been served completely."""
    now = 0.0
    for v in line:
        now = max(now, v.came)
        v.first = now + START + EACH
        v.done = now = now + v.words * (START + EACH)
    return line


def full_bus(line: list[Visitor], seats: int = 16) -> list[Visitor]:
    """Takes along whoever is waiting. But nobody gets on or off until the longest answer is finished."""
    now, i = 0.0, 0
    while i < len(line):
        now = max(now, line[i].came)
        group = [v for v in line[i:i + seats] if v.came <= now]
        step = START + EACH * len(group)
        for v in group:
            v.first, v.done = now + step, now + step * v.words
        now += step * max(v.words for v in group)
        i += len(group)
    return line


def moving_stairs(line: list[Visitor], seats: int = 16) -> list[Visitor]:
    """After every word, whoever has finished gets off, and the next one gets on."""
    now, i, on = 0.0, 0, []
    while i < len(line) or on:
        if not on:
            now = max(now, line[i].came)
        while i < len(line) and len(on) < seats and line[i].came <= now:
            on.append([line[i], 0])
            i += 1
        now += START + EACH * len(on)
        for pair in on:
            pair[1] += 1
            if pair[1] == 1:
                pair[0].first = now
            if pair[1] == pair[0].words:
                pair[0].done = now
        on = [p for p in on if p[1] < p[0].words]
    return line


def report(line: list[Visitor]) -> dict[str, float]:
    """All in seconds: until the first word, until the last word, and for the unluckiest one in twenty. And words per second in total."""
    first = np.array([v.first - v.came for v in line]) / 1000
    done = np.array([v.done - v.came for v in line]) / 1000
    span = (max(v.done for v in line) - line[0].came) / 1000
    return {"first": float(first.mean()), "last": float(done.mean()), "unlucky": float(np.quantile(first, 0.95)), "speed": sum(v.words for v in line) / span}
