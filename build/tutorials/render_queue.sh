#!/usr/bin/env bash
# Render a list of "episode language" pairs in parallel lanes, skipping what is already newer than its page.
#   bash render_queue.sh LANES LOG < pairs.txt
# Every pair is laid out again first (build.py), so it uses the frames and clips that are there now. A pair whose
# frames or clips are not ready is reported and left out.
cd "$(dirname "$0")"
lanes="$1"; log="$2"
one() {
  n=$1; lang=$2; log=$3; page=$(printf 'ep%02d.%s.html' "$n" "$lang")
  if ! out=$(python -X utf8 build.py "$n" "$lang" 2>&1); then echo "NOT READY $n $lang: $(echo "$out" | tail -1)" >> "$log"; return; fi
  node render.js "$n" "$lang" 2>&1 | tr '\r' '\n' | tail -1 >> "$log"
}
export -f one
xargs -P "$lanes" -L 1 bash -c 'one "$0" "$1" "'"$log"'"'
echo "QUEUE DONE" >> "$log"
