#!/bin/bash
# The reflection experiments (Chinese): eight variants of note taking (gepa, diff, read, git x free, induce) over the
# practice documents of materials/full/reflection, in four cumulative stages, two rounds per stage (reflect.py keeps
# the notes after every round: 8 sets per variant, 64 in all). Then every kept set of notes, and no notes ("none"),
# on the practice documents seen so far (<variant>/<stage>-r<round>/train.json, none/all/train.json).
# Usage: run_reflection.sh        TRAIN_PAR=2: how many variants are evaluated on their practice documents at a time;
#                                 ALLOW_PARTIAL=1: go on to phase 2 although a variant did not finish
# Each variant resumes from its state.json; finished ones are skipped. One process per variant, never two: the
# script refuses to start twice, and phase 2 starts only after every process of phase 1 has ended.
# GEPA needs the python package dspy (requirements.txt). No scoring of the test runs, no git here.
. "$(dirname "$0")/common.sh"
only_one reflection
VARIANTS="diff-free diff-induce read-free read-induce git-free git-induce gepa-free gepa-induce"
if pgrep -f "reflect.py --exp $EXP " > /dev/null; then
  echo "a reflect.py of $EXP is still running (pgrep -fl 'reflect.py --exp $EXP'): wait for it or stop it first"; exit 1
fi

stamp "reflection, phase 1: writing the notes ($VARIANTS)"
for v in $VARIANTS; do
  $PY reflect.py --exp $EXP --method ${v%-*} --style ${v#*-} >> $L/reflect-$v.log 2>&1 &
done
$PY reflect.py --exp $EXP --train none >> $L/reflect-train-none.log 2>&1 &
wait
MISSING=""
for v in $VARIANTS; do [ -e experiments/$EXP/reflection/$v/info.json ] || MISSING="$MISSING $v"; done
if [ -n "$MISSING" ]; then
  stamp "reflection, phase 1: NOT FINISHED:$MISSING (see $L/reflect-<variant>.log; start this script again to resume)"
  [ -n "$ALLOW_PARTIAL" ] || exit 2      # ALLOW_PARTIAL=1: go on with the notes that exist
fi

stamp "reflection, phase 2: every set of notes on its practice documents"
echo $VARIANTS | tr ' ' '\n' | xargs -P ${TRAIN_PAR:-2} -I{} sh -c "$PY reflect.py --exp $EXP --train {} >> $L/reflect-train-{}.log 2>&1"
$PY reflect.py --exp $EXP --train none >> $L/reflect-train-none.log 2>&1
stamp "reflection: done ($($PY codex_status.py --exp $EXP --brief reflection))"
