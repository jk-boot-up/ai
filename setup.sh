#!/usr/bin/env bash
# Sets the course up, once: a Python environment in .venv with the libraries of the chapters.
#   ./setup.sh          chapters 1 to 4 (small)
#   ./setup.sh deep     also the libraries for neural networks and models, from chapter 5 on (large)
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements/base.txt
if [ "${1:-}" = deep ]; then .venv/bin/pip install -q -r requirements/deep.txt; fi
echo "Ready. Go to a project, for example ai-python/01-python-for-ai/01-python-basics, and type ./run.sh"
