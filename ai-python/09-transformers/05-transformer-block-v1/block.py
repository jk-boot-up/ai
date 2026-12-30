"""The brick that every transformer is built from, by hand: look around, think it over, and tidy up."""

import numpy as np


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


def tower(floors: int, size: int = 32, seed: int = 0, shortcut: bool = True, tidy: bool = True) -> list[Block]:
    rng = np.random.default_rng(seed)
    return [Block(size, 4, rng, shortcut, tidy) for _ in range(floors)]


def climb(blocks: list[Block], x: np.ndarray) -> tuple[np.ndarray, list[float], float]:
    """Goes up through all blocks, and then sends a message back down.
    Returns the result, how large the numbers were on each floor, and how much of the message arrives at the bottom."""
    kept, sizes = [], []
    for b in blocks:
        x, k = b.forward(x)
        kept.append(k)
        sizes.append(float(np.abs(x).mean()))
    d = np.ones_like(x) / x.size
    top = np.abs(d).mean()
    for b, k in zip(reversed(blocks), reversed(kept), strict=True):
        d, _ = b.backward(d, k)
    return x, sizes, float(np.abs(d).mean() / top)
