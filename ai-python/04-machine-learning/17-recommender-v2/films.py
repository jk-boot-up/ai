"""A recommender for clicks instead of stars, with SciPy's sparse tables, judged by the list that people really see."""

import numpy as np
from scipy.sparse import csr_matrix
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize


def shop(people: int = 2000, things: int = 300, seed: int = 0) -> csr_matrix:
    """Who has bought what. Ten kinds of taste, and some things that everybody buys."""
    rng = np.random.default_rng(seed)
    kind, likes = rng.integers(0, 10, things), rng.dirichlet(np.full(10, 0.25), people)
    popular = rng.pareto(1.5, things) + 0.2
    chance = likes[:, kind] * popular
    chance = 14 * chance / chance.sum(axis=1, keepdims=True)
    return csr_matrix(rng.random(chance.shape) < chance, dtype=float)


def hide_one(table: csr_matrix, seed: int = 0) -> tuple[csr_matrix, np.ndarray, np.ndarray]:
    """Takes one thing away from everybody with at least three, to see later whether it is recommended. Returns the rest, the people and their hidden things."""
    rng = np.random.default_rng(seed)
    rest, who, what = table.tolil(copy=True), [], []
    for person in range(table.shape[0]):
        things = table.indices[table.indptr[person] : table.indptr[person + 1]]
        if len(things) >= 3:
            who.append(person)
            what.append(rng.choice(things))
            rest[person, what[-1]] = 0
    return csr_matrix(rest), np.array(who), np.array(what)


def popular(table: csr_matrix) -> np.ndarray:
    """The same for everybody: what is bought most."""
    return np.broadcast_to(np.asarray(table.sum(axis=0)).ravel(), table.shape)


def bought_together(table: csr_matrix) -> np.ndarray:
    """Things that are often bought by the same people as the things one already has."""
    N = normalize(table, axis=0)
    near = (N.T @ N).tolil()
    near.setdiag(0)
    return np.asarray((table @ near.tocsr()).todense())


def hidden_tastes(table: csr_matrix, size: int = 10) -> np.ndarray:
    """A few hidden numbers for each person and thing, with a quick method for sparse tables."""
    N = normalize(table)
    model = TruncatedSVD(size, random_state=0)
    return model.fit_transform(N) @ model.components_


def best(score: np.ndarray, table: csr_matrix, n: int = 10) -> np.ndarray:
    """The n best things for everybody, without those that they already have."""
    score = np.where(table.toarray() > 0, -np.inf, score)
    return np.argsort(-score, axis=1, kind="stable")[:, :n]


def hit_rate(lists: np.ndarray, who: np.ndarray, what: np.ndarray) -> float:
    """How often the hidden thing is in the list."""
    return float((lists[who] == what[:, None]).any(axis=1).mean())
