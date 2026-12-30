"""Tests of reading aloud."""

import numpy as np
import pytest
import torch
from aloud import RATE, STORY, WORDS, Speaker, height, ids, learn, lessons, melody, picture, read_aloud, record, save, to_sound, vowel

torch.set_num_threads(2)


def test_everything_can_be_read():
    assert len(ids(STORY)) == len(STORY) and all(len(ids(w)) for w in WORDS)


def test_a_question_rises():
    assert melody("tom ran.")[-1] < 1 < melody("tom ran?")[-1]


@pytest.mark.parametrize("pitch", [100, 200])
def test_measuring_the_height(pitch):
    assert height(np.sin(2 * np.pi * pitch * np.arange(2000) / RATE)) == pytest.approx(pitch, rel=0.03)


def test_from_the_picture_to_the_sound():
    p = picture(record("a small fish.", 0)[0])
    off = [np.abs(picture(to_sound(p, n))[: len(p)] - p[: len(picture(to_sound(p, n)))]).mean() for n in (0, 30)]
    assert off[1] < off[0]


def test_vowels_are_recognised():
    assert [vowel(record(v, 9)[0]) for v in "aeiou"] == list("aeiou")


def test_it_learns_to_speak(tmp_path):
    net = Speaker()
    history = learn(net, lessons(40), 150)
    assert np.mean(history[-10:]) < 0.5 * history[0]
    slow, quick = read_aloud(net, "the lake.")[0], read_aloud(net, "the lake.", speed=2)[0]
    save(slow, tmp_path / "x.wav")
    assert len(quick) < 0.7 * len(slow) and (tmp_path / "x.wav").stat().st_size == 44 + 2 * len(slow)
