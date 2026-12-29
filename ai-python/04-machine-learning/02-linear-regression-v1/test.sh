#!/usr/bin/env bash
# Runs the tests. ./setup.sh at the top of the repository has to be run once before.
cd "$(dirname "$0")"
exec ../../../.venv/bin/python -m pytest -q "$@"
