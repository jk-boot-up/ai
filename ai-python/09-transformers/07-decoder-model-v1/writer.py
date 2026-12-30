"""A tiny model that writes short stories, by hand: every weight, every slope, and every step of the training."""

import random

import numpy as np

NAMES = ["mia", "tom", "lea", "ben", "ida", "max"]
COLOURS = ["red", "blue", "green", "yellow", "tiny"]
TOYS = ["kite", "ball", "boat", "drum", "car", "doll"]
HELPERS = ["grandma", "the postman", "a neighbour", "the baker", "a policeman"]
PLACES = ["under the bed", "in the garden", "behind the door", "on the roof", "near the lake"]


def tale(r: random.Random) -> str:
    """A short story with five things that may change. The name and the toy come back later, and have to stay the same."""
    n, t = r.choice(NAMES), r.choice(TOYS)
    return (f"{n} had a {r.choice(COLOURS)} {t} . one day {n} lost the {t} . {r.choice(HELPERS)} found it {r.choice(PLACES)} . "
            f"{n} took the {t} home and was happy . <end>")


def makes_sense(story: str) -> bool:
    """Is it a complete story, in which the name and the toy stay the same?"""
    for n in NAMES:
        for t in TOYS:
            for c in COLOURS:
                if story.startswith(f"{n} had a {c} {t} . one day {n} lost the {t} . "):
                    rest = story[len(f"{n} had a {c} {t} . one day {n} lost the {t} . ") :]
                    return any(rest == f"{h} found it {p} . {n} took the {t} home and was happy ." for h in HELPERS for p in PLACES)
    return False


WORDS = sorted({*"had a . one day lost the found it took home and was happy <end>".split(), *" ".join(NAMES + COLOURS + TOYS + HELPERS + PLACES).split()})
NUMBER = {w: i for i, w in enumerate(WORDS)}


def norm(x: np.ndarray, gain: np.ndarray, shift: np.ndarray) -> tuple[np.ndarray, tuple]:
    """Brings the numbers of each word to a common size: average 0, spread 1. Then they may be stretched and moved again."""
    m, s = x.mean(-1, keepdims=True), np.sqrt(x.var(-1, keepdims=True) + 1e-5)
    z = (x - m) / s
    return z * gain + shift, (z, s, gain)


def norm_back(d: np.ndarray, kept: tuple) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    z, s, gain = kept
    dz = d * gain
    axes = tuple(range(d.ndim - 1))
    return (dz - dz.mean(-1, keepdims=True) - z * (dz * z).mean(-1, keepdims=True)) / s, (d * z).sum(axes), d.sum(axes)


class Block:
    """The brick: first look around, then think it over. Each of them only adds something to what was there before."""

    def __init__(self, size: int, heads: int, rng: np.random.Generator, shortcut: bool = True, tidy: bool = True) -> None:
        self.size, self.heads, self.shortcut, self.tidy = size, heads, shortcut, tidy
        few = 1 / np.sqrt(size)
        self.p = {k: rng.normal(0, few, (size, size)) for k in "QKVO"}
        self.p |= {"W1": rng.normal(0, few, (size, 4 * size)), "c1": np.zeros(4 * size), "W2": rng.normal(0, few / 2, (4 * size, size)), "c2": np.zeros(size)}
        self.p |= {"g1": np.ones(size), "b1": np.zeros(size), "g2": np.ones(size), "b2": np.zeros(size)}

    def look(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        """Every word looks at itself and at all words before it, with several heads."""
        n, t, _ = x.shape
        q, k, v = ((x @ self.p[a]).reshape(n, t, self.heads, -1).transpose(0, 2, 1, 3) for a in "QKV")
        points = q @ k.transpose(0, 1, 3, 2) / np.sqrt(q.shape[-1])
        points = np.where(np.tri(t, dtype=bool), points, -np.inf)
        e = np.exp(points - points.max(-1, keepdims=True))
        shares = e / e.sum(-1, keepdims=True)
        seen = (shares @ v).transpose(0, 2, 1, 3).reshape(n, t, -1)
        return seen @ self.p["O"], (x, q, k, v, shares, seen)

    def look_back(self, d: np.ndarray, kept: tuple, g: dict[str, np.ndarray]) -> np.ndarray:
        x, q, k, v, shares, seen = kept
        n, t, size = x.shape
        g["O"] = np.einsum("nti,ntj->ij", seen, d)
        dseen = (d @ self.p["O"].T).reshape(n, t, self.heads, -1).transpose(0, 2, 1, 3)
        ds = dseen @ v.transpose(0, 1, 3, 2)
        dpoints = shares * (ds - (ds * shares).sum(-1, keepdims=True)) / np.sqrt(q.shape[-1])
        out = np.zeros_like(x)
        for a, part in (("Q", dpoints @ k), ("K", dpoints.transpose(0, 1, 3, 2) @ q), ("V", shares.transpose(0, 1, 3, 2) @ dseen)):
            flat = part.transpose(0, 2, 1, 3).reshape(n, t, size)
            g[a] = np.einsum("nti,ntj->ij", x, flat)
            out += flat @ self.p[a].T
        return out

    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        p = self.p
        z1, k1 = norm(x, p["g1"], p["b1"]) if self.tidy else (x, None)
        seen, k2 = self.look(z1)
        a = x * self.shortcut + seen
        z2, k3 = norm(a, p["g2"], p["b2"]) if self.tidy else (a, None)
        h = np.maximum(z2 @ p["W1"] + p["c1"], 0)
        return a * self.shortcut + h @ p["W2"] + p["c2"], (k1, k2, k3, z2, h)

    def backward(self, d: np.ndarray, kept: tuple) -> tuple[np.ndarray, dict[str, np.ndarray]]:
        """The blame goes back the same way, and also over the shortcut."""
        k1, k2, k3, z2, h = kept
        g: dict[str, np.ndarray] = {"W2": np.einsum("nti,ntj->ij", h, d), "c2": d.sum((0, 1))}
        dh = (d @ self.p["W2"].T) * (h > 0)
        g["W1"], g["c1"] = np.einsum("nti,ntj->ij", z2, dh), dh.sum((0, 1))
        dz = dh @ self.p["W1"].T
        if self.tidy:
            dz, g["g2"], g["b2"] = norm_back(dz, k3)
        da = d * self.shortcut + dz
        dz = self.look_back(da, k2, g)
        if self.tidy:
            dz, g["g1"], g["b1"] = norm_back(dz, k1)
        return da * self.shortcut + dz, g


class Writer:
    """Words and places go in, two bricks work on them, and out come points for every possible next word."""

    def __init__(self, size: int = 32, floors: int = 2, longest: int = 40, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        self.blocks = [Block(size, 4, rng) for _ in range(floors)]
        self.p = {"words": rng.normal(0, 0.1, (len(WORDS), size)), "places": rng.normal(0, 0.1, (longest, size)),
                  "g": np.ones(size), "b": np.zeros(size), "out": rng.normal(0, 0.1, (size, len(WORDS)))}

    def all(self) -> dict[str, np.ndarray]:
        return self.p | {f"{i}{k}": v for i, b in enumerate(self.blocks) for k, v in b.p.items()}

    def forward(self, x: np.ndarray) -> tuple[np.ndarray, tuple]:
        h, kept = self.p["words"][x] + self.p["places"][: x.shape[1]], []
        for b in self.blocks:
            h, k = b.forward(h)
            kept.append(k)
        z, k = norm(h, self.p["g"], self.p["b"])
        return z @ self.p["out"], (x, kept, z, k)

    def slopes(self, x: np.ndarray, y: np.ndarray) -> tuple[float, dict[str, np.ndarray]]:
        """How surprised is it by the true next words, and how would each weight make it less so?"""
        points, (_, kept, z, k) = self.forward(x)
        e = np.exp(points - points.max(-1, keepdims=True))
        chance = e / e.sum(-1, keepdims=True)
        n, t = x.shape
        said = chance[np.arange(n)[:, None], np.arange(t), y]
        d = chance.copy()
        d[np.arange(n)[:, None], np.arange(t), y] -= 1
        d /= n * t
        g = {"out": np.einsum("nti,ntj->ij", z, d)}
        d, g["g"], g["b"] = norm_back(d @ self.p["out"].T, k)
        for i in reversed(range(len(self.blocks))):
            d, inner = self.blocks[i].backward(d, kept[i])
            g |= {f"{i}{name}": v for name, v in inner.items()}
        g["places"], g["words"] = np.zeros_like(self.p["places"]), np.zeros_like(self.p["words"])
        g["places"][:t] = d.sum(0)
        np.add.at(g["words"], x, d)
        return float(-np.log(said).mean()), g


def learn(w: Writer, texts: list[str], steps: int = 300, handful: int = 16, rate: float = 0.01, seed: int = 0) -> list[float]:
    """Adam by hand: each weight gets its own step size."""
    r, p, history = random.Random(seed), w.all(), []
    fast, slow = ({k: np.zeros_like(v) for k, v in p.items()} for _ in range(2))
    rows = [[NUMBER[t] for t in s.split()] for s in texts]
    for i in range(steps):
        part = [r.choice(rows) for _ in range(handful)]
        t = min(map(len, part))
        a = np.array([row[:t] for row in part])
        loss, g = w.slopes(a[:, :-1], a[:, 1:])
        now = rate * min(1, (i + 1) / 20) * (1 - 0.9 * i / steps)
        for k in p:
            fast[k] += 0.1 * (g[k] - fast[k])
            slow[k] += 0.01 * (g[k] ** 2 - slow[k])
            p[k] -= now * (fast[k] / (1 - 0.9 ** (i + 1))) / (np.sqrt(slow[k] / (1 - 0.99 ** (i + 1))) + 1e-8)
        history.append(loss)
    return history


def write(w: Writer, start: str, r: random.Random, longest: int = 38) -> str:
    """Always guesses the next word, writes it down, and reads everything again."""
    words = start.split()
    while len(words) < longest:
        points = w.forward(np.array([[NUMBER[t] for t in words]]))[0][0, -1]
        e = np.exp(points - points.max())
        new = r.choices(WORDS, e.tolist())[0]
        if new == "<end>":
            break
        words.append(new)
    return " ".join(words)
