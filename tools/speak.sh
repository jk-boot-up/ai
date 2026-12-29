#!/usr/bin/env bash
# Speaks all narration that waits in the queue, until the queue is empty. It may run while other projects are being built.
cd "$(dirname "$0")/.."
while ls "${VOICE_HOME:-$HOME/.cache/ai-course-voice}"/queue/*.json >/dev/null 2>&1; do
  nice .venv/bin/python tools/build.py --voice || exit 1
done
