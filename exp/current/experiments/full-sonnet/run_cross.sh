#!/bin/bash
# Notes written for another annotator model, on the 15 Chinese test documents: the conditions x-<source>-<set> of
# materials/full/design.json (same base as the notes conditions: specification, PropBank lookup, guideline search).
# Usage: run_cross.sh <source: sonnet|haiku|sol> [runs, default "r1 r2"]      JOBS=6 calls at a time
# Finished documents are skipped, so the script can be started again as it is. No scoring, no git here.
. "$(dirname "$0")/common.sh"
SRC=${1:?source of the notes: sonnet, haiku or sol}
only_one cross-$SRC
RUNS=${2:-"r1 r2"}
CONDS=$($PY -c "import json;print(','.join(c['name'] for c in json.load(open('materials/full/design.json'))['conditions'] if c['name'].startswith('x-$SRC-')))")
[ -z "$CONDS" ] && { echo "no conditions x-$SRC-* in design.json"; exit 1; }
for r in $RUNS; do
  for p in p1 p2 p3; do
    stamp "notes of $SRC on the test documents, run $p$r"
    $PY run.py --exp $EXP --system $p --run $p$r --conds "$CONDS" --jobs ${JOBS:-6} >> $L/cross-$SRC.log 2>&1
  done
done
stamp "notes of $SRC: done"
