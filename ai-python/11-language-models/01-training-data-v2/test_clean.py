"""Tests of the library form."""

import numpy as np
from clean import nose, pile, prints, text_of, twins, without_twins


def test_taking_the_text_out():
    assert text_of("<nav>Menu</nav><p>Good <b>day</b></p><script>x()</script>") == "Good day"


def test_fingerprints_measure_what_is_shared():
    base = " ".join(f"w{i}" for i in range(100))
    half = " ".join(f"w{i}" if i < 66 else f"v{i}" for i in range(100))
    m = prints([base, base, half, " ".join(f"u{i}" for i in range(100))], n=256)
    assert (m[0] == m[1]).all() and (m[0] == m[3]).mean() < 0.02 and abs((m[0] == m[2]).mean() - 64 / 132) < 0.1


def test_twins():
    pages, _, source = pile(400, 1)
    texts = [text_of(p) for p in pages]
    pairs, looked = twins(prints(texts))
    keep = without_twins(400, pairs)
    assert looked < 400 * 399 / 2 / 20 and (~keep & (source >= 0)).sum() > 0.85 * (source >= 0).sum() and (~keep & (source < 0)).sum() <= 3


def test_the_nose():
    pages, good, _ = pile(400, 2)
    texts = [text_of(p) for p in pages]
    assert (nose(texts[:150], good[:150]).predict(texts[150:]) == good[150:]).mean() > 0.95 and np.isin(good, [True, False]).all()
