#!/bin/bash
# The main conditions: every condition of materials/full that is not a notes condition (9), each of the three system
# prompts, two runs each (p1r1 p2r1 p3r1 p1r2 p2r2 p3r2).
# Usage: run_main.sh [languages, default "zh en cs arp nv"] [runs, default "r1 r2"]      JOBS=6 calls at a time
# Finished documents are skipped, so the script can be started again as it is. No scoring, no git here.
. "$(dirname "$0")/common.sh"
only_one main
LANGS=${1:-"zh en cs arp nv"}
RUNS=${2:-"r1 r2"}
DOCS=$($PY - "$LANGS" <<'P'
import json, sys
docs = json.load(open("materials/full/design.json"))["docs"]
print(",".join(d for d in docs if d.split("-")[0] in sys.argv[1].split()))
P
)
for r in $RUNS; do
  for p in p1 p2 p3; do
    stamp "main conditions, $LANGS, run $p$r"
    $PY run.py --exp $EXP --system $p --run $p$r --conds all --docs "$DOCS" --jobs ${JOBS:-6} >> $L/main.log 2>&1
  done
done
stamp "main conditions: done ($($PY codex_status.py --exp $EXP --brief main))"
