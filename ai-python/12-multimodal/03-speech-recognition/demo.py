"""Follows a voice message from the first sound to the written text."""

import numpy as np
import torch
from voice import RATE, Ear, correct, learn, picture, recordings, say, speaker, word_errors, write_down


def main() -> None:
    torch.set_num_threads(2)
    r = np.random.default_rng(5)
    text = "anna is at mum later"
    sound = say(text, speaker(r), r)
    p = picture(sound, 0.05)
    print("Only air that trembles")
    print(f"  {text!r}: {len(sound) / RATE:.1f} seconds, {len(sound):,} numbers, for example {', '.join(f'{v:.2f}' for v in sound[700:705])}")
    print("\nA picture of the sound")
    print(f"  {p.shape[0]} moments with {p.shape[1]} pitches each, {len(sound) / p.size:.1f} times fewer numbers")

    x, texts = recordings(800)
    new, really = recordings(120, 50_000)
    ear = Ear()
    learn(ear, x, texts)
    heard, raw = write_down(ear, [p, *new])
    print("\nLetter by letter")
    print(f"  {raw[0]}")
    print("\nSqueeze it")
    print(f"  {heard[0]}")

    print("\nHow many mistakes")
    print(f"  120 new messages by strangers: {word_errors(heard[1:], really):.1%} of the words are wrong")
    i = next(k for k, (a, b) in enumerate(zip(heard[1:], really, strict=True)) if a != b)
    print(f"  said:  {really[i]}\n  heard: {heard[1:][i]}")

    print("\nA dictionary helps")
    fixed = [correct(h) for h in heard[1:]]
    print(f"  with the most similar real word: {word_errors(fixed, really):.1%} wrong")

    print("\nOut in the street")
    for noise in (0.05, 0.1, 0.2):
        y, t = recordings(80, 60_000, noise)
        print(f"  noise {noise:<4}: {word_errors(write_down(ear, y)[0], t):.0%} of the words are wrong")
    noisy = [recordings(300, 70_000, n) for n in (0.05, 0.2)]
    ear = Ear()
    learn(ear, noisy[0][0] + noisy[1][0], noisy[0][1] + noisy[1][1])
    y, t = recordings(80, 60_000, 0.2)
    print(f"  after practising in the street, too: {word_errors(write_down(ear, y)[0], t):.0%} with noise 0.2")


if __name__ == "__main__":
    main()
