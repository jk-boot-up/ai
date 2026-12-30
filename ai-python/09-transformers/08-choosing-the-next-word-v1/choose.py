"""Careful or adventurous writing, by hand: from points for every word to one word."""

import math
import random

SOUP = {"salt": 4.0, "pepper": 3.4, "onions": 3.0, "love": 2.0, "carrots": 1.8, "honey": 0.5, "sand": -1.5, "shoes": -2.5, "clouds": -3.0}


def chances(points: dict[str, float], warmth: float = 1.0) -> dict[str, float]:
    """Points become chances. Cold (below 1) makes the favourites stronger, and warm (above 1) gives the others a chance as well."""
    top = max(points.values())
    e = {w: math.exp((p - top) / warmth) for w, p in points.items()}
    total = sum(e.values())
    return {w: v / total for w, v in e.items()}


def safest(points: dict[str, float]) -> str:
    return max(points, key=points.__getitem__)


def only_best(points: dict[str, float], k: int) -> dict[str, float]:
    """Top-k: only the k best ones may take part."""
    return dict(sorted(points.items(), key=lambda x: -x[1])[:k])


def only_likely(points: dict[str, float], share: float) -> dict[str, float]:
    """Top-p: as many of the best ones as are needed to reach this share. If it is sure, these are few, and if not, many."""
    kept, total = {}, 0.0
    for w, p in sorted(chances(points).items(), key=lambda x: -x[1]):
        if total >= share:
            break
        kept[w] = points[w]
        total += p
    return kept


def not_again(points: dict[str, float], written: list[str], penalty: float = 1.5) -> dict[str, float]:
    """Takes points away from everything that has already been written, once for each time."""
    return {w: p - penalty * written.count(w) for w, p in points.items()}


def draw(points: dict[str, float], r: random.Random, warmth: float = 1.0) -> str:
    c = chances(points, warmth)
    return r.choices(list(c), list(c.values()))[0]


# what may follow after which word, with chances: the likeliest first word does not lead to the likeliest sentence
NEXT = {"<start>": {"the": 0.5, "my": 0.4, "a": 0.1}, "the": {"soup": 0.3, "cook": 0.3, "guest": 0.4},
        "my": {"grandmother": 0.9, "soup": 0.1}, "a": {"cook": 1.0},
        "soup": {"<end>": 1.0}, "cook": {"<end>": 0.5, "sings": 0.5}, "guest": {"<end>": 0.4, "sings": 0.6},
        "grandmother": {"sings": 0.9, "<end>": 0.1},
        "sings": {"<end>": 1.0}}


def step_by_step() -> tuple[list[str], float]:
    """Always takes the likeliest next word."""
    words, chance = ["<start>"], 1.0
    while words[-1] != "<end>":
        w = max(NEXT[words[-1]], key=NEXT[words[-1]].__getitem__)
        chance *= NEXT[words[-1]][w]
        words.append(w)
    return words[1:-1], chance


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
