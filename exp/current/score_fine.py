"""Fine-grained scores of every run of an experiment: the checks of judges/umrjudge (the revised judge, without
granularity, wiki and reentrancy), one small question each (was the event node found, is its concept right, its
aspect, its core arguments, the temporal, modal and coreference relations, ...).

    python3 score_fine.py --exp full-sonnet [--jobs 4]    -> analysis/fine.json, analysis/fine.md

For a run and a group of documents the judge's units of the documents are pooled and each check is scored once
(F1, with recall and precision in fine.json). A condition's figure is the mean over its runs, ± their standard
deviation. Results are cached by the contents of the two files (.cache/umrjudge).
"""
import argparse
import contextlib
import hashlib
import io
import json
import os
import statistics as st
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
sys.path.insert(0, os.path.join(HERE, "judges"))
import expdir  # noqa: E402

EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)          # the documents and the prepared examples
DOCS = CONFIG["docs"]
LANGS = list(dict.fromkeys(d.split("-")[0] for d in DOCS))
# documents that are run and scored but kept out of the groups (design.json "docs_apart"); they form the group "apart"
APART = [d for d in CONFIG.get("docs_apart", []) if d in DOCS]
IN = [d for d in DOCS if d not in APART]
GROUPS = [("all", IN)] + [(l, [d for d in IN if d.split("-")[0] == l]) for l in LANGS] + ([("apart", APART)] if APART else [])
CACHE = os.path.join(HERE, ".cache", "umrjudge")
KEEP = ("check", "verdict", "credit")


def one(t):
    pred, gold = t
    key = hashlib.sha256(open(pred, "rb").read() + b"\0" + open(gold, "rb").read()).hexdigest()
    cached = os.path.join(CACHE, key + ".json")
    if os.path.exists(cached):
        return json.load(open(cached))
    import umrjudge
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        try:
            units = umrjudge.judge_file(pred, gold, umrjudge.load_spec())["units"]
            res = {"units": [{k: u[k] for k in KEEP if k in u} for u in units]}
        except Exception as e:
            res = {"error": "%s: %s" % (type(e).__name__, str(e)[:200])}
    os.makedirs(CACHE, exist_ok=True)
    tmp = "%s.%d.tmp" % (cached, os.getpid())
    json.dump(res, open(tmp, "w"))
    os.replace(tmp, cached)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    import umrjudge
    spec = umrjudge.load_spec()
    checks = [c["id"] for c in spec["checks"]]
    pairs = []
    for c in sorted(os.listdir(os.path.join(EXP, "runs"))):
        for r in sorted(os.listdir(os.path.join(EXP, "runs", c))):
            for d in DOCS:
                p = os.path.join(EXP, "runs", c, r, d + ".umr")
                if os.path.exists(p):
                    pairs.append((c, r, d, p))
    with ProcessPoolExecutor(a.jobs) as pool:
        res = list(pool.map(one, [(p, os.path.join(MAT, "data", "gold", d + ".umr")) for _, _, d, p in pairs], chunksize=2))
    got = {}
    for (c, r, d, _), x in zip(pairs, res):
        got.setdefault(c, {}).setdefault(r, {})[d] = x
    table, errors = {}, []
    for c, runs in got.items():
        for g, ds in GROUPS:
            rows = []
            for r, per in runs.items():
                bad = [d for d in ds if d in per and "error" in per[d]]
                errors += ["%s %s %s: %s" % (c, r, d, per[d]["error"]) for d in bad if g == "all"]
                if any(d not in per for d in ds) or bad:
                    continue
                s = umrjudge.score([u for d in ds for u in per[d]["units"]], spec)
                rows.append({k: {m: (None if s[k][m] is None else 100 * s[k][m]) for m in ("score", "recall", "precision")} for k in checks})
            if rows:
                cell = {"runs": len(rows)}
                for k in checks:
                    for m in ("score", "recall", "precision"):
                        xs = [r[k][m] for r in rows if r[k][m] is not None]
                        if xs:
                            cell[k if m == "score" else k + "_" + m] = round(st.mean(xs), 1)
                            if m == "score" and len(xs) > 1:
                                cell[k + "_sd"] = round(st.stdev(xs), 1)
                table.setdefault(g, {})[c] = cell
    os.makedirs(os.path.join(EXP, "analysis"), exist_ok=True)
    json.dump({"checks": checks, "table": table, "errors": errors}, open(os.path.join(EXP, "analysis", "fine.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    names = [c["name"] for c in CONFIG["conditions"] if c["name"] in got]
    out = ["# Fine-grained scores (umrjudge)", "", "F1 of each check, the units of the group's documents pooled; mean over the runs "
           "± their standard deviation. A run counts for a group only if it has all its documents.", ""]
    for g, ds in GROUPS:
        if g not in table:
            continue
        out += ["## %s (%d documents)" % (g, len(ds)), "", "| check | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
        out.append("| runs | " + " | ".join(str(table[g].get(c, {}).get("runs", "")) for c in names) + " |")
        for k in checks:
            cells = []
            for c in names:
                v = table[g].get(c, {})
                cells.append("%.1f%s" % (v[k], " ± %.1f" % v[k + "_sd"] if k + "_sd" in v else "") if k in v else "")
            out.append("| %s | %s |" % (k, " | ".join(cells)))
        out.append("")
    if errors:
        out += ["Not judged:", ""] + ["- " + e for e in errors]
    open(os.path.join(EXP, "analysis", "fine.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out[:40]))


if __name__ == "__main__":
    main()
