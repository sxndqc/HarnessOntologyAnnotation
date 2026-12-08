#!/usr/bin/env python3
"""The notes of the reflection experiments: size, lookups, and the score with them on the practice documents they
were written from and on the test documents -> analysis/notes.md, notes.json. Run score.py first.

  python3 notes_report.py --exp full-sonnet
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp")
    ap.parse_args()
    exp = expdir.pick()
    cfg = expdir.config(exp)
    table = json.load(open(os.path.join(exp, "analysis", "scores.json")))["table"].get("zh", {})
    ref = os.path.join(exp, "reflection")
    none = {}
    p = os.path.join(ref, "none", "all", "train.json")
    if os.path.exists(p):
        none = json.load(open(p))["docs"]
    rows = []
    for c in cfg["conditions"]:
        if c.get("extra") != "notes":
            continue
        variant, label = c["notes"].split("/")
        d = os.path.join(ref, variant, label)
        if not os.path.exists(os.path.join(d, "notes.md")):
            continue
        info = json.load(open(os.path.join(d, "info.json")))
        row = {"condition": c["name"], "variant": variant, "stage": label[:4], "round": int(label[-1]),
               "bullets": info["bullets"], "chars": info["chars"]}
        t = os.path.join(d, "train.json")
        if os.path.exists(t):
            t = json.load(open(t))
            row["train"] = t["mean"]
            if none and all(x in none for x in t["docs"]):
                row["train_without_notes"] = round(sum(none[x] for x in t["docs"]) / len(t["docs"]), 1)
            row["train_docs"] = len(t["docs"])
        s = table.get(c["name"])
        if s:
            row["test"], row["test_runs"], row["test_jumach"] = s["comp"], s["runs"], s["jumach"]
        rows.append(row)
    lookups = {}
    for v in sorted(os.listdir(ref)) if os.path.isdir(ref) else []:
        log = os.path.join(ref, v, "log.jsonl")
        if os.path.exists(log):
            e = [json.loads(l) for l in open(log) if '"event": "reflect"' in l]
            if e:
                lookups[v] = {"reflections": len(e), "lookups": sum(x["lookups"] for x in e),
                              "per_reflection": round(sum(x["lookups"] for x in e) / len(e), 1)}
    base = {k: table[k]["comp"] for k in ("g1-spec", "d1-fewshot-fixed", "d2-fewshot-retr") if k in table}
    json.dump({"rows": rows, "lookups": lookups, "test_baselines": base}, open(os.path.join(exp, "analysis", "notes.json"), "w"), indent=1)
    f = lambda x: "" if x is None else str(x)
    out = ["# Notes from reflection (Chinese)", "",
           "AnCast++ comp F, mean over the documents. *train*: the practice documents seen up to that stage, annotated with the "
           "notes; *without notes*: the same documents with the specification only; *test*: the 15 test documents "
           "(system prompt and runs as in scores.md). Test without notes (`g1-spec`): %s; with few-shot examples: fixed %s, retrieved %s."
           % (f(base.get("g1-spec")), f(base.get("d1-fewshot-fixed")), f(base.get("d2-fewshot-retr"))), ""]
    for variant in sorted({r["variant"] for r in rows}):
        lk = lookups.get(variant, {})
        out += ["## %s" % variant, "",
                "%s reflections, %s guideline lookups (%s per reflection)." % (f(lk.get("reflections")), f(lk.get("lookups")), f(lk.get("per_reflection"))), "",
                "| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |", "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            if r["variant"] == variant:
                out.append("| %s | %d | %d | %d | %s | %s | %s | %s | %s |" % (r["stage"], r["round"], r["bullets"], r["chars"], f(r.get("train_docs")),
                           f(r.get("train_without_notes")), f(r.get("train")), f(r.get("test")), f(r.get("test_runs"))))
        out.append("")
    open(os.path.join(exp, "analysis", "notes.md"), "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
