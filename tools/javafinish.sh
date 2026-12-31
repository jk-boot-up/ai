#!/usr/bin/env bash
# Finishes projects of the Java course one after another: builds, checks, and makes one commit and push for each that is good.
#   tools/javafinish.sh 01-how-it-works/01-one-neuron ...
set -uo pipefail
cd "$(dirname "$0")/.."
bad=0
for name in "$@"; do
  if .venv/bin/python tools/javabuild.py "ai-java/$name"; then
    .venv/bin/python tools/javabuild.py --index >/dev/null
    git add "ai-java/$name" ai-java/index.md SPEC.md
    base=$(basename "$name"); how=""
    form=$(grep -F "| \`$base\` |" ai-java/PLAN.md | grep -F "/ai-python/" | head -1)
    [[ "$base" == *-v* && "$form" == *"usual library"* ]] && how=", with a library"
    [[ "$base" == *-v* && "$form" == *"Spring AI"* ]] && how=", with Spring AI"
    git diff --cached --quiet || { git commit -q -m "Add $(sed -E 's/^[0-9]+-//; s/-v[0-9]$//; s/-/ /g' <<<"$base") in Java$how"; git push -q origin HEAD; }
  else
    echo "NOT FINISHED $name"; bad=1
  fi
done
exit $bad
