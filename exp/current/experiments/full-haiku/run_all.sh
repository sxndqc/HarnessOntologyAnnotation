#!/bin/bash
# Everything for this model, in order: main conditions, reflection (second design), its notes on the test documents,
# scoring. Can be started again as it is. Stops if the reflection did not finish (start it again to resume).
# Not run here: the earlier, progressive reflection design (run_reflection.sh, run_notes_test.sh): optional.
D="$(cd "$(dirname "$0")" && pwd)"
EXP=$(basename "$D")
"$D/run_main.sh" || exit 1
"$D/run_reflection2.sh" || exit 1
"$D/run_notes2_test.sh" || exit 1
cd "$D/../.." || exit 1
for s in score.py score_fine.py search_log.py notes2_report.py; do
  ${PYTHON:-python3} $s --exp $EXP > experiments/$EXP/logs/$s.log 2>&1 || echo "$s failed: see experiments/$EXP/logs/$s.log"
done
${PYTHON:-python3} codex_status.py --exp $EXP
