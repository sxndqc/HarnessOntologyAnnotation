"""Macro-averaged Smatch and the three document-level scores, for every condition of an experiment.

    python3 score_overall.py --exp full-sonnet    -> analysis/overall.json, analysis/overall.md

Smatch is the per-sentence "Smatch Score" that AnCast++ writes for each sentence pair. A document's figure is the
mean over its gold sentences (a sentence AnCast++ could not score counts 0); a run's figure is the mean over the
documents, as for the other scores; a condition's figure is the mean over its runs, ± their standard deviation.
Modality, temporal and coreference are AnCast++'s document-level F scores, and comp is its comprehensive score.
Reads analysis/scores.json (score.py), so nothing is rescored.
"""
import json
import os
import re
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402

EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)
DOCS = CONFIG["docs"]
LANGS = list(dict.fromkeys(d.split("-")[0] for d in DOCS))
# documents that are run and scored but kept out of the groups (design.json "docs_apart"); they form the group "apart"
APART = [d for d in CONFIG.get("docs_apart", []) if d in DOCS]
IN = [d for d in DOCS if d not in APART]
GROUPS = [("all", IN)] + [(l, [d for d in IN if d.split("-")[0] == l]) for l in LANGS] + ([("apart", APART)] if APART else [])
METRICS = ["smatch", "modal", "temporal", "coref", "comp"]


def gold_sentences(d):
    text = open(os.path.join(MAT, "data", "gold", d + ".umr"), encoding="utf-8").read()
    return len(re.findall(r"(?m)^# sentence level graph", text))


def main():
    files = json.load(open(os.path.join(EXP, "analysis", "scores.json"), encoding="utf-8"))["files"]
    n = {d: gold_sentences(d) for d in DOCS}
    table, unscored, total = {}, 0, 0
    for c, runs in files.items():
        for g, ds in GROUPS:
            rows = []
            for r, per in runs.items():
                if any(d not in per or per[d]["error"] for d in ds):
                    continue
                row = {m: st.mean([per[d]["ancast"].get(m) or 0.0 for d in ds]) for m in METRICS[1:]}
                row["smatch"] = st.mean([sum(s.get("smatch") or 0.0 for s in per[d]["sentences"].values()) / n[d] for d in ds])
                if g == "all" or len(GROUPS) == 2:
                    total += sum(n[d] for d in ds)
                    unscored += sum(n[d] - len(per[d]["sentences"]) for d in ds)
                rows.append(row)
            if rows:
                cell = {"runs": len(rows)}
                for m in METRICS:
                    xs = [r[m] for r in rows]
                    cell[m] = round(st.mean(xs), 1)
                    if len(xs) > 1:
                        cell[m + "_sd"] = round(st.stdev(xs), 1)
                table.setdefault(g, {})[c] = cell
    json.dump({"table": table, "sentences": total, "unscored_sentences": unscored},
              open(os.path.join(EXP, "analysis", "overall.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    out = ["# Macro-averaged Smatch and document-level scores", "",
           "Smatch: AnCast++'s per-sentence Smatch score, averaged over the gold sentences of a document (unscored "
           "sentences count 0), then over the documents. Modality, temporal, coreference and comp: AnCast++ F, mean over "
           "the documents. Mean over the runs ± their standard deviation.", "",
           "Sentences AnCast++ did not score: %d of %d." % (unscored, total), ""]
    for g, ds in GROUPS:
        if g not in table:
            continue
        out += ["## %s (%d documents)" % (g, len(ds)), "", "| condition | runs | Smatch (macro) | modality | temporal | coref | comp |", "|---|---|---|---|---|---|---|"]
        for c in sorted(table[g]):
            v = table[g][c]
            out.append("| %s | %d | %s |" % (c, v["runs"], " | ".join("%.1f%s" % (v[m], " ± %.1f" % v[m + "_sd"] if m + "_sd" in v else "") for m in METRICS)))
        out.append("")
    open(os.path.join(EXP, "analysis", "overall.md"), "w", encoding="utf-8").write("\n".join(out))


if __name__ == "__main__":
    main()
