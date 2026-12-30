"""Four finished ways of searching among many places, with the library faiss."""

import faiss
import numpy as np

faiss.omp_set_num_threads(1)               # with several threads, the net of paths would be a little different each time


def many(n: int, kinds: int = 1000, size: int = 64, spread: float = 0.6, seed: int = 0) -> np.ndarray:
    """Places in crowds, as a model would give them."""
    centres = np.random.default_rng(0).normal(size=(kinds, size)).astype(np.float32)
    rng = np.random.default_rng(seed + 1000)
    x = centres[rng.integers(kinds, size=n)] + spread * rng.standard_normal((n, size), dtype=np.float32)
    faiss.normalize_L2(x)
    return x


def all_of_them(x: np.ndarray) -> faiss.Index:
    """Looks at everything, and is always right."""
    index = faiss.IndexFlatIP(x.shape[1])
    index.add(x)
    return index


def drawers(x: np.ndarray, n: int = 128, opened: int = 4) -> faiss.Index:
    """Sorted into drawers, of which only a few are opened."""
    index = faiss.IndexIVFFlat(faiss.IndexFlatIP(x.shape[1]), x.shape[1], n, faiss.METRIC_INNER_PRODUCT)
    index.train(x[:10_000])
    index.add(x)
    index.nprobe = opened
    return index


def short_notes(x: np.ndarray, n: int = 128, opened: int = 4, parts: int = 16) -> faiss.Index:
    """Drawers again, but each place is only written down roughly: 16 small numbers in place of 64 exact ones."""
    index = faiss.IndexIVFPQ(faiss.IndexFlatIP(x.shape[1]), x.shape[1], n, parts, 8, faiss.METRIC_INNER_PRODUCT)
    index.pq.cp.niter = 10
    index.train(x[:10_000])
    index.add(x)
    index.nprobe = opened
    return index


def paths(x: np.ndarray, friends: int = 16, patience: int = 64) -> faiss.Index:
    """A net of paths: each place knows a few neighbours, and the search walks from one to the next."""
    index = faiss.IndexHNSWFlat(x.shape[1], friends, faiss.METRIC_INNER_PRODUCT)
    index.hnsw.efConstruction = 40
    index.hnsw.efSearch = patience
    index.add(x)
    return index


def megabytes(index: faiss.Index) -> float:
    """What the index needs when it is saved."""
    return faiss.serialize_index(index).nbytes / 1e6


def found(index: faiss.Index, questions: np.ndarray, truth: np.ndarray) -> float:
    """What share of the ten true neighbours is among the ten that were found?"""
    got = index.search(questions, truth.shape[1])[1]
    return float(np.mean([len(set(g) & set(t)) / len(t) for g, t in zip(got.tolist(), truth.tolist(), strict=True)]))


def look_again(index: faiss.Index, x: np.ndarray, questions: np.ndarray, truth: np.ndarray, more: int = 50) -> float:
    """Takes 50 from the rough notes, and compares only these with the exact places."""
    rough = index.search(questions, more)[1]
    best = [r[np.argsort(-(x[r] @ q), kind="stable")[:truth.shape[1]]] for r, q in zip(rough, questions, strict=True)]
    return float(np.mean([len(set(b.tolist()) & set(t.tolist())) / len(t) for b, t in zip(best, truth, strict=True)]))
