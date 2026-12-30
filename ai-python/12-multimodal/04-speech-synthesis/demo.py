"""Follows a little story from the paper to the loudspeaker."""

import tempfile
from pathlib import Path

import numpy as np
import torch
from aloud import RATE, STORY, Speaker, height, learn, lessons, picture, read_aloud, record, save, to_sound, vowel


def main() -> None:
    torch.set_num_threads(1)                             # with several, tiny rounding differences could change a length
    texts = lessons(150)
    print("A speaker in the studio")
    print(f"  {len(texts)} recorded sentences, such as: {texts[0]}")
    print(f"  the story is not among them: {STORY[:44]} ...")

    net = Speaker()
    history = learn(net, texts)
    print("\nThree questions for each letter")
    print(f"  the mistake falls from {history[0]:.2f} to {np.mean(history[-20:]):.2f}")
    sound, long, high = read_aloud(net, "mia sat.")
    print("  letter     " + " ".join(f"{c:>4}" for c in "mia sat."))
    print("  how long   " + " ".join(f"{v:>4}" for v in long) + "   hundredths of a second")
    print("  how high   " + " ".join(f"{v:>4.2f}" for v in high))

    print("\nFrom the picture to the sound")
    real = record("a small fish came near.", 3)[0]
    p = picture(real)
    for rounds in (0, 5, 40):
        again = picture(to_sound(p, rounds))[: len(p)]
        print(f"  after {rounds:>2} corrections: the picture of the new sound is {np.abs(again[:len(p)] - p[: len(again)]).mean():.2f} away from the right one")

    print("\nRead the story")
    sound, long, _ = read_aloud(net, STORY)
    file = Path(tempfile.mkdtemp()) / "story.wav"
    save(sound, file)
    print(f"  {len(STORY.split())} words, {len(sound) / RATE:.1f} seconds, saved as {file.name} with {file.stat().st_size / 1e6:.2f} MB")
    start = np.r_[0, np.cumsum(long)] * 80
    spots = [i for i, c in enumerate(STORY) if c in "aeiou"]
    print(f"  a machine recognises {sum(vowel(sound[start[i] : start[i + 1]]) == STORY[i] for i in spots)} of {len(spots)} vowels in it")

    print("\nA question sounds different")
    for t in ("tom ran home.", "tom ran home?"):
        s, long, _ = read_aloud(net, t)
        a = np.r_[0, np.cumsum(long)] * 80
        print(f"  {t:<14} the o is at {height(s[a[9] : a[10]]):.0f}, and the a before at {height(s[a[5] : a[6]]):.0f} waves a second")

    print("\nAnother voice")
    for name, kw in (("as learned", {}), ("quicker", {"speed": 1.5}), ("higher", {"pitch": 1.2})):
        s, long, _ = read_aloud(net, "the small moon.", **kw)
        a = np.r_[0, np.cumsum(long)] * 80
        print(f"  {name:<11} {len(s) / RATE:.1f} seconds, the voice is at {height(s[a[6] : a[7]]):.0f} waves a second")


if __name__ == "__main__":
    main()
