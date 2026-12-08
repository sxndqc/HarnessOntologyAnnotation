"""Stop the runs when the subscription's usage reaches a limit.

    python3 usage_guard.py --exp trial-sonnet [--limit 0.80] [--every 180]

Every --every seconds one minimal claude call is made and the utilization of every rate-limit window it reports
(rate_limit_event of --output-format stream-json) is read. At --limit or above, or when a window is no longer
"allowed", run.py and its claude calls are killed and logs/STOPPED is written; run.py does not start while that
file exists. The guard ends when no run.py is left.
"""
import argparse
import json
import os
import subprocess
import tempfile
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402

EXP = expdir.pick()
STOP = os.path.join(EXP, "logs", "STOPPED")
MARK = "--system-prompt"          # every claude call of run.py has it; the guard's own call does not


def usage():
    cmd = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--strict-mcp-config", "--setting-sources", "",
           "--output-format", "stream-json", "--verbose", "Say OK."]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=tempfile.gettempdir()).stdout
    except subprocess.TimeoutExpired:
        return None
    worst, bad = None, False
    for line in out.splitlines():
        if '"rate_limit_event"' not in line:
            continue
        info = json.loads(line).get("rate_limit_info", {})
        bad = bad or info.get("status") not in (None, "allowed", "allowed_warning") or info.get("isUsingOverage")
        for w in (info.get("unifiedWindows") or {}).values():
            if w.get("utilization") is not None:
                worst = max(worst or 0.0, w["utilization"])
    return (1.0 if bad else worst)


def running():
    return subprocess.run(["pgrep", "-f", "python3 run.py"], capture_output=True, text=True).stdout.split()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", help="the experiment folder under experiments/")
    ap.add_argument("--limit", type=float, default=0.80)
    ap.add_argument("--every", type=int, default=180)
    a = ap.parse_args()
    log = open(os.path.join(EXP, "logs", "usage.log"), "a")
    misses = 0
    while True:
        u = usage()
        log.write("%s %s\n" % (time.strftime("%H:%M:%S"), u))
        log.flush()
        misses = misses + 1 if u is None else 0
        if (u is not None and u >= a.limit) or misses >= 3:          # three unreadable checks in a row: stop to be safe
            open(STOP, "w").write("%s usage %s\n" % (time.strftime("%F %T"), u))
            subprocess.run(["pkill", "-f", "python3 run.py"])
            subprocess.run(["pkill", "-f", MARK])
            log.write("STOPPED\n")
            return
        if not running():
            return
        time.sleep(a.every)


if __name__ == "__main__":
    main()
