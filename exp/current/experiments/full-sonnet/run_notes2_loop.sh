#!/bin/bash
# The test runs of the second design, one process: goes through the six runs with the notes that exist, again and
# again while notes are still being written, and once more after the last. Usage: run_notes2_loop.sh [jobs]
cd "$(dirname "$0")/../.." || exit 1
while :; do
  BUSY=$(pgrep -fc "reflect2.py --exp full-sonnet")
  for r in p1r1 p2r1 p3r1 p1r2 p2r2 p3r2; do
    [ -e experiments/full-sonnet/logs/STOPPED ] && exit 0
    python3 run.py --exp full-sonnet --system ${r%r*} --run $r --conds "$(python3 reflect2.py --exp full-sonnet --conditions)" --jobs ${1:-8} >> experiments/full-sonnet/logs/notes2.log 2>&1
  done
  [ "$BUSY" -eq 0 ] && break
done
