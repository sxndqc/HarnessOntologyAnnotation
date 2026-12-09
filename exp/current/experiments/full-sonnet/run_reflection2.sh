#!/bin/bash
# The second reflection design (reflect2.py), Chinese. Usage: run_reflection2.sh        PAR=3 variants at a time
# 1. all practice documents annotated twice without notes (specification + PropBank lookup + guideline search)
# 2. read and diff on the six groups of materials/full/reflection2/groups.json, GEPA on all documents;
#    the reflector is config.json "reflector". Everything resumes; finished variants are skipped.
cd "$(dirname "$0")/../.." || exit 1
EXP=full-sonnet; L=experiments/$EXP/logs
if pgrep -f "reflect2?.py --exp $EXP " > /dev/null; then echo "a reflect process of $EXP is still running"; exit 1; fi
python3 reflect.py --exp $EXP --base run1 >> $L/reflect2-base.log 2>&1 &
python3 reflect.py --exp $EXP --base run2 >> $L/reflect2-base.log 2>&1 &
wait
GROUPS_="g050a g050b g100a g100b n200 n527"
{ for g in $GROUPS_; do echo "read $g"; done; for g in $GROUPS_; do echo "diff $g"; done; echo "gepa n527"; } |
  xargs -P ${PAR:-3} -L 1 sh -c 'python3 reflect2.py --exp '$EXP' --method $0 --group $1 >> '$L'/reflect2-$0-$1.log 2>&1'
python3 notes2_report.py --exp $EXP > /dev/null
