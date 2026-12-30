"""Tests of the album."""

import torch
from album import NUMBER, SECRET, Map, album, caption, hits, ids, learn, search, sort_into

torch.set_num_threads(2)


def test_the_secret_combinations_stay_secret():
    assert not {f[:2] for f in album(500)[1]} & SECRET and {f[:2] for f in album(100, 1, True)[1]} <= SECRET


def test_captions_use_known_words():
    g = torch.Generator().manual_seed(0)
    assert all(w in NUMBER for _ in range(50) for w in caption("red", "ball", "left", g).split()) and ids(["a photo", "a"]).tolist()[1][1] == 0


def test_everybody_has_a_direction_on_the_same_map():
    m = Map()
    assert torch.allclose(m.see(album(5)[0]).norm(dim=1), torch.ones(5)) and torch.allclose(m.hear(["a red ball", "the box"]).norm(dim=1), torch.ones(2))


def test_searching():
    m, (p, f), (q, h) = Map(), album(1200), album(200, 1)
    learn(m, p, f, 250)
    assert hits(m, q, h) > 0.7 and len(search(m, q, "a red ball", 4)) == 4 and sort_into(m, q, ["a red ball", "a blue box"]).max() <= 1
