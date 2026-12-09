#!/usr/bin/env python3
"""The second reflection design (reflect2.py) in one table: every kept set of notes with its size, its score on its own
practice group (two annotations with the notes, against the two without) and on the Chinese test documents.

  python3 notes2_report.py --exp full-sonnet        -> experiments/<name>/analysis/notes2.md, notes2.json
Run score.py first: the test scores are read from analysis/scores.json.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402

LABELS = ["r1", "r2-git", "r3-git", "r2-rw", "r3-rw", "final"]


def main():
    exp = expdir.pick()
    mat = expdir.materials(exp)
    table = {}
    try:
        table = json.load(open(os.path.join(exp, "analysis", "scores.json")))["table"].get("zh", {})
    except (OSError, ValueError):
        pass
    groups = {g["group"]: g for g in json.load(open(os.path.join(mat, "reflection2", "groups.json"), encoding="utf-8"))["groups"]}
    conds = {c["notes"]: c["name"] for c in expdir.config(exp)["conditions"] if c.get("notes_root") == "reflection2"}
    root = os.path.join(exp, "reflection2")
    rows = []
    for variant in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        if variant == "base":
            continue
        method, group = variant.split("-", 1)
        for label in LABELS:
            d = os.path.join(root, variant, label)
            if not os.path.exists(os.path.join(d, "notes.md")):
                continue
            notes = open(os.path.join(d, "notes.md"), encoding="utf-8").read().strip()
            row = {"method": method, "group": group, "sentences": groups.get(group, {}).get("sentences"), "notes": label,
                   "bullets": len(re.findall(r"^[-*•]\s+", notes, flags=re.M)), "chars": len(notes)}
            if os.path.exists(os.path.join(d, "info.json")):
                info = json.load(open(os.path.join(d, "info.json")))
                row.update({k: info[k] for k in ("added", "modified", "deleted", "rejected", "candidates", "annotations", "reflections") if k in info})
            if os.path.exists(os.path.join(d, "train.json")):
                t = json.load(open(os.path.join(d, "train.json")))
                row["train"], row["train_without_notes"] = t["mean"], t["mean_without_notes"]
            s = table.get(conds.get("%s/%s" % (variant, label)))
            if s:
                row["test"], row["test_sd"], row["test_runs"] = s.get("comp"), s.get("comp_sd"), s.get("runs")
            rows.append(row)
    f = lambda x: "" if x is None else ("%.1f" % x if isinstance(x, float) else str(x))
    base = table.get("r0-spec-pb-search") or {}
    out = ["# Notes of the second reflection design", "",
           "Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. "
           "`train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations "
           "without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.", "",
           "Test without notes (`r0-spec-pb-search`): %s ± %s (%s runs)." % (f(base.get("comp")), f(base.get("comp_sd")), f(base.get("runs"))), "",
           "| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        edits = "%s/%s/%s" % (r["added"], r["modified"], r["deleted"]) if "added" in r else ""
        out.append("| %s |" % " | ".join(f(x) for x in (r["method"], r["group"], r["sentences"], r["notes"], r["bullets"], r["chars"], edits,
                                                         r.get("train_without_notes"), r.get("train"), r.get("test"), r.get("test_sd"), r.get("test_runs"))))
    os.makedirs(os.path.join(exp, "analysis"), exist_ok=True)
    open(os.path.join(exp, "analysis", "notes2.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    json.dump(rows, open(os.path.join(exp, "analysis", "notes2.json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(out))


if __name__ == "__main__":
    main()
