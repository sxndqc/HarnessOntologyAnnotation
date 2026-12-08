#!/bin/bash
# The test documents with every set of notes that exists. Usage: run_notes_test.sh <system prompt> <run>, e.g. p1 r1
cd "$(dirname "$0")/../.." || exit 1
CONDS=$(python3 - <<'P'
import json, os
d = json.load(open("materials/full/design.json"))
print(",".join(c["name"] for c in d["conditions"] if c.get("extra") == "notes"
               and os.path.exists(os.path.join("experiments/full-sonnet/reflection", c["notes"], "notes.md"))))
P
)
python3 run.py --exp full-sonnet --system $1 --run $1$2 --conds "$CONDS" --jobs ${3:-5} >> experiments/full-sonnet/logs/notes.log 2>&1
