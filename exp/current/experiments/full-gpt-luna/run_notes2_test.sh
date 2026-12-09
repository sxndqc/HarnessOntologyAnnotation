#!/bin/bash
# The Chinese test documents (15) with every set of notes of the second design that exists (conditions n-read-...,
# n-diff-..., n-gepa-n527) and without notes on the same base (r0-spec-pb-search): each of the three system prompts,
# two runs each. Run it after run_reflection2.sh.
# Usage: run_notes2_test.sh [runs, default "r1 r2"]      JOBS=6 calls at a time
# Finished documents are skipped, so the script can be started again as it is. No scoring, no git here.
. "$(dirname "$0")/common.sh"
only_one notes2
RUNS=${1:-"r1 r2"}
CONDS=$($PY reflect2.py --exp $EXP --conditions)
[ -z "$CONDS" ] && { echo "no notes yet: run run_reflection2.sh first"; exit 1; }
for r in $RUNS; do
  for p in p1 p2 p3; do
    stamp "second design: notes conditions on the test documents, run $p$r"
    $PY run.py --exp $EXP --system $p --run $p$r --conds "r0-spec-pb-search,$CONDS" --jobs ${JOBS:-6} >> $L/notes2.log 2>&1
  done
done
stamp "second design, notes conditions: done"
