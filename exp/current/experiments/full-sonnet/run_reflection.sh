#!/bin/bash
# The reflection experiments with Claude Sonnet 5.5 (Chinese): six variants of note taking (gepa, diff, read x free,
# induce) over the practice documents of materials/full/reflection, in four cumulative stages, two rounds per stage.
# The notes kept after every round are then used (a) on the practice documents seen so far and (b) on the test
# documents. Usage: run_reflection.sh [--guide] ; test runs: system prompts and runs in TESTS (default "p1:r1").
# Stops when logs/STOPPED appears (usage_guard.py).
cd "$(dirname "$0")/../.." || exit 1
EXP=full-sonnet
GUIDE=$1
TESTS=${TESTS:-"p1:r1"}
L=experiments/$EXP/logs
VARIANTS="diff-free diff-induce read-free read-induce gepa-free gepa-induce"
for v in $VARIANTS; do
  nohup python3 reflect.py --exp $EXP --method ${v%-*} --style ${v#*-} $GUIDE >> $L/reflect-$v.log 2>&1 &
done
save() {
  python3 score.py --exp $EXP > /dev/null 2>&1; python3 score_fine.py --exp $EXP > /dev/null 2>&1
  for k in 1 2 3 4 5; do
    (cd ../.. && git add -A exp/current/experiments/$EXP && git commit -qm "full-sonnet: reflection, $1

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Wr8Rn2aD196BHPYDDQRvHL" && git push -q origin HEAD:claude/adoring-hamilton-1ndwa9) && break
    sleep 20
  done
}
python3 reflect.py --exp $EXP --train none >> $L/reflect-train.log 2>&1 &
while true; do
  [ -e $L/STOPPED ] && exit 0
  running=$(pgrep -fc "reflect.py --exp $EXP --method")
  # the conditions whose notes exist
  CONDS=$(python3 - <<'P'
import json, os
d = json.load(open("materials/full/design.json"))
print(",".join(c["name"] for c in d["conditions"] if c.get("extra") == "notes"
               and os.path.exists(os.path.join("experiments/full-sonnet/reflection", c["notes"], "notes.md"))))
P
)
  for v in $VARIANTS; do python3 reflect.py --exp $EXP --train $v >> $L/reflect-train.log 2>&1; done
  if [ -n "$CONDS" ]; then
    for t in $TESTS; do
      python3 run.py --exp $EXP --system ${t%:*} --run ${t%:*}${t#*:} --conds "$CONDS" --jobs 4 >> $L/notes.log 2>&1
    done
  fi
  save "notes on training and test documents"
  [ "$running" = 0 ] && break
  sleep 120
done
