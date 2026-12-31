"""Speaks the narration into docs/audio/step-N.m4a. Called by build.py with the Python of the voice.

    python voice.py <folder for spoken texts> < [["text", "file.m4a"], ...]

The voice is Piper (en_US-amy-medium, open source), a little slower than normal and with long pauses.
The same words are spoken only once: a clip is kept under the fingerprint of its text.
"""

import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
import wave
from pathlib import Path

import numpy as np

VOICE, SPEED, GAP = "en_US-amy-medium", 0.8, 0.7
FROM = "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/amy/medium/"
SPELL = [(r"\bAPIs\b", "A P eyes"), (r"\bAPI\b", "A P I"), (r"\bAI\b", "A I"), (r"\bIDs?\b", "I D"), (r"\bNumPy\b", "num pie"),
         (r"\bPyTorch\b", "pie torch"), (r"\bscikit-learn\b", "sy kit learn"), (r"\bSVM\b", "S V M"), (r"\bRNN\b", "R N N"),
         (r"\bLSTM\b", "L S T M"), (r"\bMCP\b", "M C P"), (r"\bpandas\b", "panda's")]


def load(models):
    import piper.voice
    from phonemizer.backend import EspeakBackend
    from phonemizer.backend.espeak.wrapper import EspeakWrapper
    from phonemizer.separator import Separator
    from piper import PiperVoice, SynthesisConfig

    for path in ("/opt/homebrew/lib/libespeak-ng.dylib", "/usr/lib/x86_64-linux-gnu/libespeak-ng.so.1"):
        if Path(path).exists():
            EspeakWrapper.set_library(path)
    backend = EspeakBackend("en-us", preserve_punctuation=True, with_stress=True)

    class Phonemizer:
        def phonemize(self, _voice, text, vowel_clusters=None):
            return [list(unicodedata.normalize("NFD", backend.phonemize([text], separator=Separator(phone="", word=" "), strip=True)[0]))]

    piper.voice._ESPEAK_PHONEMIZER = Phonemizer()
    models.mkdir(parents=True, exist_ok=True)
    for name in (VOICE + ".onnx", VOICE + ".onnx.json"):
        if not (models / name).exists():
            urllib.request.urlretrieve(FROM + name, models / name)
    return PiperVoice.load(str(models / (VOICE + ".onnx"))), SynthesisConfig(length_scale=1 / SPEED)


def speak(voice, config, text):
    for pattern, spoken in SPELL:
        text = re.sub(pattern, spoken, text)
    text = re.sub(r"\b[A-Z](?: [A-Z])+\b", lambda m: re.sub(r"\bA\b", "eh", m.group()), text)
    rate, parts = voice.config.sample_rate, []
    for sentence in re.findall(r"[^.!?]+(?:\.(?=\d)[^.!?]+)*[.!?]*", text):
        if not re.search(r"\w", sentence):
            continue
        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as w:
            voice.synthesize_wav(sentence.strip(), w, syn_config=config)
        buffer.seek(0)
        with wave.open(buffer) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        loud = np.where(np.abs(x) > 330)[0]
        if len(loud):
            x = x[max(0, loud[0] - rate // 50):loud[-1] + rate // 16]
        parts += [x, np.zeros(int(GAP * rate), np.int16)]
    return np.concatenate(parts[:-1]), rate


def encode(samples, rate, path):
    with tempfile.TemporaryDirectory() as tmp:
        wav, out = Path(tmp) / "a.wav", Path(tmp) / "a.m4a"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(rate)
            w.writeframes(samples.tobytes())
        said = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:print_format=json", "-f", "null", "-"],
                              capture_output=True, text=True, check=True).stderr
        gain = -16 - float(json.loads(said[said.rindex("{"):said.rindex("}") + 1])["input_i"])
        subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-af", "volume=%.2fdB,alimiter=limit=0.84:level=0" % gain, "-c:a", "aac", "-b:a", "64k",
                        "-ar", "44100", "-movflags", "+faststart", out], check=True)
        path.write_bytes(out.read_bytes())


def main():
    home, voice, new = Path(sys.argv[1]), None, 0
    (home / "clips").mkdir(parents=True, exist_ok=True)
    for text, target in json.load(sys.stdin):
        clip = home / "clips" / (hashlib.sha1((VOICE + str(SPEED) + str(GAP) + text).encode()).hexdigest()[:20] + ".m4a")
        if not clip.exists():
            voice = voice or load(Path(os.environ.get("PIPER_MODELS") or home / "models"))
            encode(*speak(*voice, text), clip)
            new += 1
        target = Path(target)
        target.unlink(missing_ok=True)
        os.link(clip, target) if clip.stat().st_dev == target.parent.stat().st_dev else target.write_bytes(clip.read_bytes())
    print(new)


if __name__ == "__main__":
    main()
