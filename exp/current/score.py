"""Scores of every run of an experiment (experiments/<name>/runs): AnCast++ (document scope and per sentence) and juːmæʧ.

    python3 score.py --exp trial-sonnet    -> analysis/scores.json, analysis/scores.md

A run's score on a group of documents is the mean of the documents' AnCast++ F scores; juːmæʧ sums its counts over
the documents. A condition's figure is the mean over its runs, with the standard deviation when it has several.
"""
import json
import os
import statistics as st
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import scoring  # noqa: E402

EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)          # the documents and the prepared examples
DOCS = CONFIG["docs"]
LANGS = list(dict.fromkeys(d.split("-")[0] for d in DOCS))
# documents that are run and scored but kept out of the groups (design.json "docs_apart"); they form the group "apart"
APART = [d for d in CONFIG.get("docs_apart", []) if d in DOCS]
IN = [d for d in DOCS if d not in APART]
GROUPS = [("all", IN)] + [(l, [d for d in IN if d.split("-")[0] == l]) for l in LANGS] + ([("apart", APART)] if APART else [])
METRICS = ["comp", "sent", "modal", "temporal", "coref", "jumach"]


def gold(d):
    return os.path.join(MAT, "data", "gold", d + ".umr")


def main():
    pairs = []
    for c in sorted(os.listdir(os.path.join(EXP, "runs"))):
        for r in sorted(os.listdir(os.path.join(EXP, "runs", c))):
            for d in DOCS:
                p = os.path.join(EXP, "runs", c, r, d + ".umr")
                if os.path.exists(p):
                    pairs.append((c, r, d, p))
    with ThreadPoolExecutor(4) as pool:
        res = list(pool.map(lambda x: (scoring.ancast(x[3], gold(x[2])), scoring.jumach(x[3], gold(x[2]))), pairs))
    files = {}
    for (c, r, d, p), (a, ju) in zip(pairs, res):
        meta = json.load(open(p[:-4] + ".meta.json", encoding="utf-8"))
        files.setdefault(c, {}).setdefault(r, {})[d] = {
            "ancast": a["doc"], "sentences": a["sent"], "jumach": ju, "error": a.get("error"), "lookups": meta["lookups"],
            "minutes": round(meta["seconds"] / 60, 1), "prompt_chars": meta["prompt_chars"], "out_tokens": meta["usage"]["output_tokens"],
            "thinking_tokens": meta.get("thinking_tokens"), "list_cost_usd": meta.get("list_cost_usd"), "problem": meta.get("problem")}
    table = {}
    for c, runs in files.items():
        for g, ds in GROUPS:
            rows = []
            for r, per in runs.items():
                if any(d not in per or per[d]["error"] for d in ds):
                    continue
                row = {m: st.mean([per[d]["ancast"].get(m) or 0.0 for d in ds]) for m in METRICS[:-1]}
                cs = [per[d]["jumach"] for d in ds]
                if all(cs):
                    k, gd, pr = (sum(x[i] for x in cs) for i in range(3))
                    row["jumach"] = 200.0 * k / (gd + pr) if gd + pr else 0.0
                row["lookups"] = st.mean([per[d]["lookups"] for d in ds])
                rows.append(row)
            if rows:
                cell = {"runs": len(rows)}
                for m in METRICS + ["lookups"]:
                    xs = [r[m] for r in rows if m in r]
                    if xs:
                        cell[m] = round(st.mean(xs), 1)
                        if len(xs) > 1:
                            cell[m + "_sd"] = round(st.stdev(xs), 1)
                table.setdefault(g, {})[c] = cell
    os.makedirs(os.path.join(EXP, "analysis"), exist_ok=True)
    json.dump({"table": table, "files": files, "docs": IN, "docs_apart": APART}, open(os.path.join(EXP, "analysis", "scores.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    out = ["# Scores (%s, effort %s)" % (CONFIG.get("model"), CONFIG.get("effort")), "",
           "AnCast++ F (mean over the documents) and juːmæʧ (counts summed); mean over the runs, ± the standard deviation "
           "of the runs where a condition has several.", ""]
    for g, ds in GROUPS:
        out += ["## %s (%s)" % (g, ", ".join(ds)), "", "| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |", "|---|---|---|---|---|---|---|---|---|"]
        for c in [c["name"] for c in CONFIG["conditions"]]:
            v = table.get(g, {}).get(c)
            if v:
                cells = ["%.1f%s" % (v[m], " ± %.1f" % v[m + "_sd"] if m + "_sd" in v else "") if m in v else "" for m in METRICS]
                out.append("| %s | %d | %s | %.1f |" % (c, v["runs"], " | ".join(cells), v["lookups"]))
        out.append("")
    open(os.path.join(EXP, "analysis", "scores.md"), "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
