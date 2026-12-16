#!/bin/bash
# The reflection experiments, second design (reflect2.py), Chinese only. This is the design to run; run_reflection.sh
# (the earlier, progressive design) is optional.
#   1. every practice document annotated twice without notes, with the specification, the PropBank lookup and the
#      guideline search (experiments/<name>/reflection2/base/run1, run2: 36 annotations)
#   2. the notes: read and diff on the six groups of materials/full/reflection2/groups.json, GEPA on all documents.
#      The annotator is config.json "model"; the REFLECTOR (who compares with the gold and writes the notes) is
#      config.json "reflector" (the newest astra model). After every round the group is annotated twice with the notes
#      (<variant>/<notes>/train.json).
# Usage: run_reflection2.sh        PAR=3: variants at a time;  ALLOW_PARTIAL=1: do not stop if a variant did not finish
# Everything resumes from the files that exist; finished variants (info.json) are skipped. Never two copies at a time.
# GEPA needs the python package dspy (requirements.txt). No scoring of the test runs, no git here.
. "$(dirname "$0")/common.sh"
only_one reflection2
mkdir -p experiments/$EXP/reflection2
if grep -A3 '"reflector"' experiments/$EXP/config.json | grep -q '"model": "<'; then
  echo "experiments/$EXP/config.json: fill in \"reflector\": \"model\" first (CODEX_TASK.md, step 0)"; exit 1
fi
if pgrep -f "reflect2\?.py --exp $EXP " > /dev/null; then
  echo "a reflect process of $EXP is still running (pgrep -fl 'reflect.*--exp $EXP'): wait for it or stop it first"; exit 1
fi
stamp "reflection2, step 1: the practice documents twice without notes"
$PY reflect.py --exp $EXP --base run1 >> $L/reflect2-base.log 2>&1 &
$PY reflect.py --exp $EXP --base run2 >> $L/reflect2-base.log 2>&1 &
wait
N=$(ls experiments/$EXP/reflection2/base/run1/*.json experiments/$EXP/reflection2/base/run2/*.json 2>/dev/null | wc -l)
[ "$N" -eq 36 ] || { stamp "reflection2, step 1: NOT FINISHED ($N of 36; see $L/reflect2-base.log; start this script again)"; exit 2; }

stamp "reflection2, step 2: the notes (read and diff on six groups, GEPA on all documents)"
GROUPS_="g050a g050b g100a g100b n200 n527"
{ for g in $GROUPS_; do echo "read $g"; done; for g in $GROUPS_; do echo "diff $g"; done; echo "gepa n527"; } |
  xargs -P ${PAR:-3} -L 1 sh -c "$PY reflect2.py --exp $EXP --method \$0 --group \$1 >> $L/reflect2-\$0-\$1.log 2>&1"
MISSING=""
for g in $GROUPS_; do for m in read diff; do [ -e experiments/$EXP/reflection2/$m-$g/info.json ] || MISSING="$MISSING $m-$g"; done; done
[ -e experiments/$EXP/reflection2/gepa-n527/info.json ] || MISSING="$MISSING gepa-n527"
if [ -n "$MISSING" ]; then
  stamp "reflection2: NOT FINISHED:$MISSING (see $L/reflect2-<method>-<group>.log; start this script again to resume)"
  [ -n "$ALLOW_PARTIAL" ] || exit 2
fi
stamp "reflection2: done"
