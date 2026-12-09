#!/bin/bash
# The Chinese test documents with every set of notes of the second design that exists, and without notes on the same
# base (r0-spec-pb-search). Usage: run_notes2_test.sh <system prompt> <run> [jobs], e.g. p1 r1
cd "$(dirname "$0")/../.." || exit 1
CONDS=r0-spec-pb-search,$(python3 reflect2.py --exp full-sonnet --conditions)
python3 run.py --exp full-sonnet --system $1 --run $1$2 --conds "$CONDS" --jobs ${3:-5} >> experiments/full-sonnet/logs/notes2.log 2>&1
