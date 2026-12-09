"""How complete an experiment is: the runs, notes and evaluations that exist against those the design asks for.

    python3 codex_status.py --exp full-gpt-sol [--brief main|reflection|notes] [--missing]

Counts only; reads no gold file and changes nothing. Expected: every main condition (not a notes condition) and
every notes condition of materials/<name>/design.json, on its documents (a condition may be limited to some
languages), under every system prompt, runs_per_system_prompt times. Second reflection design (reflection2, notes2):
the 36 annotations without notes, 13 variants (read and diff on six groups, GEPA), and the test runs of every set of
notes that exists (a third round exists only where the second improved) and of r0-spec-pb-search. Earlier design
(reflection, notes; optional): per variant 8 sets of notes (4 stages x 2 rounds), each with a train.json, and
reflection/none/all/train.json.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp")
    ap.add_argument("--brief", choices=["main", "reflection2", "notes2", "reflection", "notes"])
    ap.add_argument("--missing", action="store_true", help="list what is missing")
    a = ap.parse_args()
    exp = expdir.pick()
    cfg = expdir.config(exp)
    runs = ["%sr%d" % (p, k) for k in range(1, cfg.get("runs_per_system_prompt", 2) + 1) for p in cfg["system_prompts"]]
    langs = lambda c: c.get("langs") or sorted({d.split("-")[0] for d in cfg["docs"]})
    part = {"main": {"want": 0, "have": 0, "failed": 0, "problem": 0}, "notes": {"want": 0, "have": 0, "failed": 0, "problem": 0},
            "notes2": {"want": 0, "have": 0, "failed": 0, "problem": 0}}
    missing = []
    for c in cfg["conditions"]:
        second = c.get("notes_root") == "reflection2" or c["name"] == "r0-spec-pb-search"
        if c.get("baseline") and not second:
            continue
        if c.get("notes_root") == "reflection2" and not os.path.exists(os.path.join(exp, "reflection2", c["notes"], "notes.md")):
            continue                                  # no such notes (yet, or no third round)
        p = part["notes2" if second else "notes" if c.get("extra") == "notes" else "main"]
        for r in runs:
            for d in cfg["docs"]:
                if d.split("-")[0] not in langs(c):
                    continue
                base = os.path.join(exp, "runs", c["name"], r, d)
                p["want"] += 1
                if os.path.exists(base + ".umr"):
                    p["have"] += 1
                    try:
                        p["problem"] += 1 if json.load(open(base + ".meta.json", encoding="utf-8")).get("problem") else 0
                    except (OSError, ValueError):
                        p["problem"] += 1
                else:
                    missing.append("%s/%s/%s" % (c["name"], r, d))
                    p["failed"] += os.path.exists(base + ".failed.json")
    variants = sorted({c["notes"].split("/")[0] for c in cfg["conditions"] if c.get("extra") == "notes" and not c.get("notes_root")})
    labels = sorted({c["notes"].split("/")[1] for c in cfg["conditions"] if c.get("extra") == "notes" and not c.get("notes_root")})
    ref = {"notes_want": len(variants) * len(labels), "notes_have": 0, "train_want": len(variants) * len(labels) + 1, "train_have": 0,
           "variants_done": 0, "variants": len(variants)}
    for v in variants:
        ref["variants_done"] += os.path.exists(os.path.join(exp, "reflection", v, "info.json"))
        for l in labels:
            for f, k in (("notes.md", "notes_have"), ("train.json", "train_have")):
                if os.path.exists(os.path.join(exp, "reflection", v, l, f)):
                    ref[k] += 1
                else:
                    missing.append("reflection/%s/%s/%s" % (v, l, f))
    if os.path.exists(os.path.join(exp, "reflection", "none", "all", "train.json")):
        ref["train_have"] += 1
    else:
        missing.append("reflection/none/all/train.json")
    line = {k: "%d of %d runs, %d without an answer (.failed.json), %d kept with a problem" % (
        v["have"], v["want"], v["failed"], v["problem"]) for k, v in part.items()}
    line["reflection"] = "%d of %d variants finished, %d of %d sets of notes, %d of %d train.json" % (
        ref["variants_done"], ref["variants"], ref["notes_have"], ref["notes_want"], ref["train_have"], ref["train_want"])
    v2 = sorted({c["notes"].split("/")[0] for c in cfg["conditions"] if c.get("notes_root") == "reflection2"})
    r2 = os.path.join(exp, "reflection2")
    base = sum(os.path.exists(os.path.join(r2, "base", run, d + ".json")) for run in ("run1", "run2")
               for d in sorted({x[:-4] for x in os.listdir(os.path.join(expdir.materials(exp), "reflection", "input"))}))
    sets = sum(os.path.exists(os.path.join(r2, c["notes"], "notes.md")) for c in cfg["conditions"] if c.get("notes_root") == "reflection2")
    line["reflection2"] = "%d of 36 annotations without notes, %d of %d variants finished, %d sets of notes" % (
        base, sum(os.path.exists(os.path.join(r2, v, "info.json")) for v in v2), len(v2), sets)
    missing += ["reflection2/%s/info.json" % v for v in v2 if not os.path.exists(os.path.join(r2, v, "info.json"))]
    if a.brief:
        return print(line[a.brief])
    print("%s (model %s, harness %s)" % (os.path.basename(exp), cfg.get("model"), cfg.get("harness", "claude -p")))
    print("runs:", ", ".join(runs))
    for k in ("main", "reflection2", "notes2"):
        print("%-11s %s" % (k, line[k]))
    print("earlier reflection design (optional):")
    for k in ("reflection", "notes"):
        print("%-11s %s" % (k, line[k]))
    if a.missing:
        print("\n".join(missing))
    else:
        print("%d missing items (--missing lists them)" % len(missing))


if __name__ == "__main__":
    main()
