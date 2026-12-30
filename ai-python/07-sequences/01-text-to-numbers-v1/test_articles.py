"""Tests of the numbers, also against scikit-learn."""

import pytest
from articles import ARTICLES, NEW, Counter2D, alike, guess, words
from sklearn.feature_extraction.text import TfidfVectorizer

TEXTS = [t for _, t in ARTICLES]


def test_words():
    assert words("Fog, fog; and SUN!") == ["fog", "fog", "and", "sun"]


def test_the_same_numbers_as_scikit_learn():
    ours, theirs = Counter2D(TEXTS), TfidfVectorizer(token_pattern=r"[a-z]+").fit(TEXTS)
    row = theirs.transform([NEW[0][1]]).toarray()[0]
    v = ours.weigh(NEW[0][1])
    assert list(theirs.get_feature_names_out()) == ours.vocabulary
    assert [v.get(w, 0) for w in ours.vocabulary] == pytest.approx(row.tolist())


def test_alike():
    assert alike({"a": 2.0}, {"a": 5.0}) == 1 and alike({"a": 1.0}, {"b": 1.0}) == 0 and alike({}, {"a": 1.0}) == 0


def test_rare_words_are_louder():
    t = Counter2D(TEXTS)
    assert t.loudness("striker") > t.loudness("final") > t.loudness("the")


def test_the_pages():
    t = Counter2D(TEXTS)
    assert all(guess(text, t, ARTICLES)[0] == kind for kind, text in NEW)
