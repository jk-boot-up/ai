"""Tests of the voice and of the ear."""

import numpy as np
import torch
from voice import LETTERS, SOUNDS, WORDS, Ear, correct, learn, picture, recordings, say, speaker, squeeze, steps_between, together, word_errors, write_down

torch.set_num_threads(2)


def test_squeezing():
    assert squeeze("--aa-nn-nnn--a-") == "anna" and squeeze("aann") == "an" and squeeze("---") == ""


def test_word_errors():
    assert steps_between("a b c".split(), "a c".split()) == 1 and word_errors(["a x c"], ["a b c"]) == 1 / 3 and correct("anma latr") == "anna late"


def test_the_vowels_have_their_pitches():
    r = np.random.default_rng(0)
    who = {"pitch": 100, "mouth": 1.0, "speed": 1.0}
    for ch in "ai":
        p = picture(say(ch * 3, who, r))
        assert abs((p[10:20].mean(0).argmax() * 3 + 2) * 8000 / 256 - SOUNDS[ch][0]) < 130


def test_everything_can_be_said():
    assert all(c in LETTERS for w in WORDS for c in w) and speaker(np.random.default_rng(1))["pitch"] > 80


def test_it_learns_to_write_down():
    x, texts = recordings(400)
    ear = Ear()
    learn(ear, x, texts, 200)
    new, really = recordings(40, 9000)
    assert word_errors(write_down(ear, new)[0], really) < 0.35 and together(new)[0].shape[2] == 40
