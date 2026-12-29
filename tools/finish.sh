#!/usr/bin/env bash
# Finishes projects: builds and checks three at a time, then makes one commit and push for each that is good.
# The voice comes last, for all of them together, because it is slow and its clips are not part of the commits.
#   tools/finish.sh 01-python-for-ai/01-python-basics ...
set -uo pipefail
cd "$(dirname "$0")/.."
logs=$(mktemp -d)
printf '%s\n' "$@" | xargs -P "${JOBS:-3}" -I{} sh -c '.venv/bin/python tools/build.py "ai-python/$1" >"$2/$(basename "$1").log" 2>&1 && touch "$2/$(basename "$1").ok"' _ {} "$logs"
bad=0
for name in "$@"; do
  base=$(basename "$name")
  if [ -f "$logs/$base.ok" ]; then
    head -1 "$logs/$base.log"
    .venv/bin/python tools/build.py --index >/dev/null
    git add "ai-python/$name" ai-python/index.md SPEC.md
    how=""; [[ "$base" == *-v2 ]] && how=" with a library"
    git diff --cached --quiet || { git commit -q -m "Add $(sed -E 's/^[0-9]+-//; s/-v[0-9]$//; s/-/ /g' <<<"$base")$how"; git push -q origin HEAD; }
  else
    echo "NOT FINISHED $name"; tail -40 "$logs/$base.log"; bad=1
  fi
done
.venv/bin/python tools/build.py --voice || bad=1
exit $bad
