#!/bin/bash
# The main conditions of the full run with Claude Sonnet 5.5: every condition of materials/full, each of the three
# system prompts, two runs each. Usage: run_main.sh <languages, e.g. zh or "en cs arp nv"> <runs, e.g. "r1 r2">
# Results are scored and pushed after every pass. Stops when logs/STOPPED appears (usage_guard.py).
cd "$(dirname "$0")/../.." || exit 1
EXP=full-sonnet
LANGS=${1:-zh}
RUNS=${2:-"r1 r2"}
DOCS=$(python3 - "$LANGS" <<'P'
import json, sys
docs = json.load(open("materials/full/design.json"))["docs"]
print(",".join(d for d in docs if d.split("-")[0] in sys.argv[1].split()))
P
)
save() {
  python3 score.py --exp $EXP > /dev/null 2>&1; python3 score_fine.py --exp $EXP > /dev/null 2>&1; python3 search_log.py --exp $EXP > /dev/null 2>&1
  for k in 1 2 3 4 5; do
    (cd ../.. && git add -A exp/current/experiments/$EXP && git commit -qm "full-sonnet: $1

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Wr8Rn2aD196BHPYDDQRvHL" && git push -q origin HEAD:claude/adoring-hamilton-1ndwa9) && break
    sleep 20
  done
}
for r in $RUNS; do
  for p in p1 p2 p3; do
    [ -e experiments/$EXP/logs/STOPPED ] && exit 0
    python3 run.py --exp $EXP --system $p --run $p$r --conds all --docs "$DOCS" --jobs 6 >> experiments/$EXP/logs/main.log 2>&1
    save "main conditions, $LANGS, run $p$r"
  done
done
