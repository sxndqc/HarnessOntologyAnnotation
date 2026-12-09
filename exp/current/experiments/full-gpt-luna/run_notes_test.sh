#!/bin/bash
# The test documents (Chinese, 15) with every set of notes that exists (64 conditions d4-gepa-..., d5-diff-...,
# d6-read-..., d7-git-...), each of the three system prompts, two runs each. Run it after run_reflection.sh.
# Usage: run_notes_test.sh [runs, default "r1 r2"]      JOBS=6 calls at a time
# Finished documents are skipped, so the script can be started again as it is. No scoring, no git here.
. "$(dirname "$0")/common.sh"
only_one notes
RUNS=${1:-"r1 r2"}
CONDS=$($PY - $EXP <<'P'
import json, os, sys
d = json.load(open("materials/full/design.json"))
print(",".join(c["name"] for c in d["conditions"] if c.get("extra") == "notes"
               and os.path.exists(os.path.join("experiments", sys.argv[1], "reflection", c["notes"], "notes.md"))))
P
)
[ -z "$CONDS" ] && { echo "no notes yet: run run_reflection.sh first"; exit 1; }
for r in $RUNS; do
  for p in p1 p2 p3; do
    stamp "notes conditions on the test documents, run $p$r"
    $PY run.py --exp $EXP --system $p --run $p$r --conds "$CONDS" --jobs ${JOBS:-6} >> $L/notes.log 2>&1
  done
done
stamp "notes conditions: done ($($PY codex_status.py --exp $EXP --brief notes))"
