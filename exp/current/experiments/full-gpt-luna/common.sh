# Shared by the run scripts of this folder: the experiment's name, the log folder, one copy of a script at a time.
cd "$(dirname "$0")/../.." || exit 1
EXP=$(basename "$(dirname "$0")")
L=experiments/$EXP/logs
mkdir -p $L experiments/$EXP/runs experiments/$EXP/reflection experiments/$EXP/analysis
PY=${PYTHON:-python3}
if grep -q '"model": "<' experiments/$EXP/config.json; then
  echo "experiments/$EXP/config.json: fill in \"model\" and \"reflector\": \"model\" first (CODEX_TASK.md, step 0)"; exit 1
fi
only_one() {            # only_one <name>: stop if this script is already running for this experiment
  PIDFILE=$L/$1.pid
  if [ -e $PIDFILE ] && kill -0 "$(cat $PIDFILE)" 2>/dev/null; then
    echo "$1 is already running for $EXP (pid $(cat $PIDFILE)): not started again"; exit 1
  fi
  echo $$ > $PIDFILE
  trap 'rm -f '$PIDFILE EXIT
}
stamp() { echo "$(date '+%F %T') $*" | tee -a $L/driver.log; }
