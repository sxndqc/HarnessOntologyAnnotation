#!/bin/bash
# The nine main conditions on the two English test documents added later (en-0006, en-0008), six runs.
cd "$(dirname "$0")/../.."
C=g0-oneline,g1-spec,g2-full-ctx,g3-search,g3-search-guide,l1-propbank,d1-fewshot-fixed,d2-fewshot-retr,d3-gold-search
for pass in 1 2; do
for p in p1 p2 p3; do for r in r1 r2; do
  [ -e experiments/full-sonnet/logs/STOPPED ] && exit 0
  python3 run.py --exp full-sonnet --conds $C --docs en-0006,en-0008 --system $p --run $p$r --jobs 9 >> experiments/full-sonnet/logs/en-added.log 2>&1
done; done; done
echo DONE >> experiments/full-sonnet/logs/en-added.log
