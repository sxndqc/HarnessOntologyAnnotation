"""Score the answers again after one mechanical repair, next to the scores as they are.

    python3 repair_rescore.py --exp full-haiku [--runs DIR]    -> analysis/repair.json, analysis/repair.md

The repair (lib/umrdoc.py, name_bare_nodes): a node written without a variable, "(concept :role ...)", gets a
variable and keeps the word as its concept; a reference to a variable written in brackets, "(s3e)", stays a reference. AnCast++ cannot read a graph with such a node, so a document that
has them throughout scores 0. Nothing else is changed: the raw answer (<doc>.raw.txt) is read again with the same
parser, and only answers in which the repair changes something are scored again. The scores of score.py
(analysis/scores.json) are not touched; this file reports both, per condition and group of documents:
"as scored" and "repaired". --runs: the folder with the raw answers when it is not experiments/<name>/runs.
"""
import json
import os
import statistics as st
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import scoring  # noqa: E402
import umrdoc  # noqa: E402

RUNS = None
if "--runs" in sys.argv:
    i = sys.argv.index("--runs")
    RUNS = sys.argv[i + 1]
    del sys.argv[i:i + 2]
EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)
RUNS = RUNS or os.path.join(EXP, "runs")
APART = set(CONFIG.get("docs_apart", []))
METRICS = ["comp", "sent", "modal", "temporal", "coref"]


def one(item):
    c, r, d = item
    raw = os.path.join(RUNS, c, r, d + ".raw.txt")
    if not os.path.exists(raw):
        return None
    doc = umrdoc.load_blind(os.path.join(MAT, "data", "input", d + ".txt"))
    text, report = umrdoc.parse_answer(doc, open(raw, encoding="utf-8").read(), repair=True)
    done = [p for p in report["problems"] if p.endswith("without a variable given one") or p.endswith("kept as references")]
    nodes = sum(int(p.split(": ")[1].split()[0]) for p in done)
    if not nodes:
        return None
    work = tempfile.mkdtemp(prefix="repair-")
    p = os.path.join(work, d + ".umr")
    open(p, "w", encoding="utf-8").write(text)
    a = scoring.ancast(p, os.path.join(MAT, "data", "gold", d + ".umr"))
    return {"nodes": nodes, "sentences": len({p.split(":")[0] for p in done}),
            "ancast": a["doc"], "error": a.get("error")}


def main():
    scores = json.load(open(os.path.join(EXP, "analysis", "scores.json"), encoding="utf-8"))["files"]
    items = [(c, r, d) for c, runs in scores.items() for r, per in runs.items() for d in per]
    with ThreadPoolExecutor(4) as pool:
        res = list(pool.map(one, items))
    changed = {}
    for (c, r, d), x in zip(items, res):
        if x:
            x["as_scored"] = scores[c][r][d]["ancast"]
            changed.setdefault(c, {}).setdefault(r, {})[d] = x
    table = {}
    for c, runs in scores.items():
        for g in sorted({d.split("-")[0] for per in runs.values() for d in per}) + ["all"]:
            rows = {"as_scored": [], "repaired": []}
            for r, per in runs.items():
                ds = [d for d in per if d not in APART and (g == "all" or d.startswith(g + "-"))]
                if not ds or any(per[d].get("error") for d in ds):
                    continue
                rows["as_scored"].append({m: st.mean(per[d]["ancast"].get(m) or 0.0 for d in ds) for m in METRICS})
                rep = [(changed.get(c, {}).get(r, {}).get(d) or {}).get("ancast") or per[d]["ancast"] for d in ds]
                rows["repaired"].append({m: st.mean(x.get(m) or 0.0 for x in rep) for m in METRICS})
            if not rows["as_scored"]:
                continue
            n = sum(1 for r in changed.get(c, {}) for d in changed[c][r] if d not in APART and (g == "all" or d.startswith(g + "-")))
            zero = sum(1 for r, per in runs.items() for d in per if d not in APART and (g == "all" or d.startswith(g + "-"))
                       and not (per[d]["ancast"].get("comp") or 0.0))
            zero_after = sum(1 for r, per in runs.items() for d in per if d not in APART and (g == "all" or d.startswith(g + "-"))
                             and not (((changed.get(c, {}).get(r, {}).get(d) or {}).get("ancast") or per[d]["ancast"]).get("comp") or 0.0))
            entry = {"runs": len(rows["as_scored"]), "answers_repaired": n, "zero_documents": zero, "zero_documents_repaired": zero_after}
            for k, v in rows.items():
                for m in METRICS:
                    xs = [x[m] for x in v]
                    entry["%s_%s" % (k, m)] = round(st.mean(xs), 2)
                    entry["%s_%s_sd" % (k, m)] = round(st.stdev(xs), 2) if len(xs) > 1 else None
            table.setdefault(c, {})[g] = entry
    out = os.path.join(EXP, "analysis")
    json.dump({"changed": changed, "table": table}, open(os.path.join(out, "repair.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lines = ["# Scores after the repair of nodes without a variable (%s)" % CONFIG.get("model"), "",
             "AnCast++ comp, mean over documents, then mean and standard deviation over the runs. `as scored`: the figures of scores.md. "
             "`repaired`: the same answers after nodes written without a variable were given one (lib/umrdoc.py, name_bare_nodes); "
             "answers the repair does not touch keep their score. Conditions in which no answer changes are left out.", ""]
    total = sum(len(per) for runs in changed.values() for per in runs.values())
    lines += ["Answers changed by the repair: %d of %d." % (total, len(items)), ""]
    for g in sorted({g for c in table for g in table[c]}):
        rows = [(c, e) for c, x in sorted(table.items()) for gg, e in x.items() if gg == g and e["answers_repaired"]]
        if not rows:
            continue
        lines += ["## %s" % g, "", "| condition | runs | answers repaired | documents at 0, before / after | as scored | repaired | difference |",
                  "|---|---|---|---|---|---|---|"]
        for c, e in rows:
            f = lambda k: "%.1f ± %.1f" % (e[k + "_comp"], e[k + "_comp_sd"]) if e[k + "_comp_sd"] is not None else "%.1f" % e[k + "_comp"]
            lines.append("| %s | %d | %d | %d / %d | %s | %s | %+.1f |" % (c, e["runs"], e["answers_repaired"], e["zero_documents"],
                         e["zero_documents_repaired"], f("as_scored"), f("repaired"), e["repaired_comp"] - e["as_scored_comp"]))
        lines.append("")
    open(os.path.join(out, "repair.md"), "w", encoding="utf-8").write("\n".join(lines))
    print("answers changed: %d of %d -> %s" % (total, len(items), os.path.join(out, "repair.md")))


main()
