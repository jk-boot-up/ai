#!/usr/bin/env bash
# Installs the voice of the animations (Piper). Only needed to make new narration, not to run the course.
# It also needs the programs ffmpeg and espeak-ng.
set -euo pipefail
home="${VOICE_HOME:-$HOME/.cache/ai-course-voice}"
python3 -m venv "$home/venv"
"$home/venv/bin/pip" install -q piper-tts phonemizer-fork numpy
