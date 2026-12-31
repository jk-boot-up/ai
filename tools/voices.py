"""Makes the small clips for the website, in every voice that the list on the page offers.

    <python of the voice> tools/voices.py <target folder> <voice> [part/parts]

The clips land in <target>/<voice>/<chapter>/<project>/step-N.m4a, next to a file with the fingerprint of every text.
What is there and still says the same is kept, so it can be stopped and started again. It needs a Mac, for afconvert.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import voice as piper_voice

ROOT = Path(__file__).resolve().parent.parent
MODELS = {"amy": "en_US-amy-medium", "alba": "en_GB-alba-medium", "john": "en_US-john-medium"}


def small(source, target):
    """Speech needs only one channel and few bits: less than half the size, and hardly a difference to hear."""
    target.parent.mkdir(parents=True, exist_ok=True)
    half = target.with_suffix(".part")
    subprocess.run(["afconvert", "-f", "m4af", "-d", "aac@22050", "-b", "24000", "-s", "2", "-q", "127", str(source), str(half)], check=True)
    half.replace(target)


def main():
    target, name = Path(sys.argv[1]) / sys.argv[2], sys.argv[2]
    part, parts = map(int, (sys.argv[3] if len(sys.argv) > 3 else "0/1").split("/"))
    piper_voice.VOICE, engine, new = MODELS[name], None, 0
    for page in sorted(ROOT.glob("ai-*/*/*/docs/animation.html"))[part::parts]:
        project = page.parent.parent
        folder = target / project.parent.name / project.name
        said = folder / "texts.json"
        old = json.loads(said.read_text()) if said.exists() else {}
        steps = json.loads(re.search(r"const STEPS = (\[.*\]);\n", page.read_text()).group(1))
        now = {"step-%d" % n: hashlib.sha1(s["say"].encode()).hexdigest()[:16] for n, s in enumerate(steps, 1)}
        for (step, mark), s in zip(now.items(), steps, strict=True):
            clip = folder / (step + ".m4a")
            if old.get(step) == mark and clip.exists():
                continue
            ready = page.parent / "audio" / clip.name
            if name == "amy" and ready.exists():          # Amy has already spoken this, in the full size
                small(ready, clip)
            else:
                engine = engine or piper_voice.load(Path(os.environ["PIPER_MODELS"]))
                with tempfile.TemporaryDirectory() as tmp:
                    piper_voice.encode(*piper_voice.speak(*engine, s["say"]), Path(tmp) / "a.m4a")
                    small(Path(tmp) / "a.m4a", clip)
            new += 1
        for clip in folder.glob("step-*.m4a"):
            if clip.stem not in now:
                clip.unlink()
        said.write_text(json.dumps(now))
    print("%s: %d new clips" % (name, new), flush=True)
    os._exit(0)


if __name__ == "__main__":
    main()
