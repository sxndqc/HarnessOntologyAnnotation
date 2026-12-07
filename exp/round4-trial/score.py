"""Scores of the trial: AnCast++ (document scope and per sentence) and juːmæʧ of every run, with round 3's
Sonnet runs of the one-line guideline, the old abridged guideline and its guideline search as references.

    python3 score.py    -> analysis/scores.json, analysis/scores.md
"""
import json
import os
import statistics as st
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R2 = os.path.join(EXP, "review-round2")
R3 = os.path.join(EXP, "round3")
sys.path.insert(0, os.path.join(R2, "pipeline"))
import ancast_run as A  # noqa: E402
import jumach as J  # noqa: E402

A.CACHE = os.path.join(HERE, "analysis", ".cache", "ancast")
CONFIG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
DOCS = CONFIG["docs"]
GROUPS = [("all", DOCS), ("zh", [d for d in DOCS if d.startswith("zh")]), ("en", [d for d in DOCS if d.startswith("en")])]
METRICS = ["comp", "sent", "modal", "temporal", "coref"]
REF = [("s0-oneline", "g0-oneline (round 3, 10 runs)"), ("s1-abridged", "old abridged (round 3, 10 runs)"),
       ("s2-guideline-search", "one-line + search (round 3, 10 runs)")]


def gold(d):
    return os.path.join(R3, "data", "gold", d + ".umr")


def main():
    pairs = []
    for c in sorted(os.listdir(os.path.join(HERE, "runs"))):
        for r in sorted(os.listdir(os.path.join(HERE, "runs", c))):
            for d in DOCS:
                p = os.path.join(HERE, "runs", c, r, d + ".umr")
                if os.path.exists(p):
                    pairs.append((c, r, d, p))
    with ThreadPoolExecutor(4) as pool:
        res = list(pool.map(lambda x: A.pair(x[3], gold(x[2])), pairs))
    files = {}
    for (c, r, d, p), a in zip(pairs, res):
        try:
            ju = J.one(p, gold(d))
        except Exception:
            ju = None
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
                row = {m: st.mean([per[d]["ancast"].get(m) or 0.0 for d in ds]) for m in METRICS}
                cs = [per[d]["jumach"] for d in ds]
                if all(cs):
                    k, gd, pr = (sum(x[i] for x in cs) for i in range(3))
                    row["jumach"] = 200.0 * k / (gd + pr) if gd + pr else 0.0
                row["lookups"] = st.mean([per[d]["lookups"] for d in ds])
                rows.append(row)
            if rows:
                table.setdefault(g, {})[c] = {"runs": len(rows), **{m: round(st.mean([r[m] for r in rows if m in r]), 1) for m in rows[0]}}
    ref = json.load(open(os.path.join(R3, "analysis", "ancast.json"), encoding="utf-8"))["data"]
    refs = {}
    for g, key in (("all", "test"), ("zh", "test-zh"), ("en", "test-en")):
        for c, _ in REF:
            refs.setdefault(g, {})[c] = {m: [round(st.mean(v), 1), round(st.stdev(v), 1)] for m, v in ref[key][c].items()}
    os.makedirs(os.path.join(HERE, "analysis"), exist_ok=True)
    json.dump({"table": table, "reference": refs, "files": files}, open(os.path.join(HERE, "analysis", "scores.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    order = [c["name"] for c in CONFIG["conditions"]]
    out = ["# Trial scores (Claude Sonnet 5.5, effort medium)", "",
           "AnCast++ F (mean over the documents) and juːmæʧ (counts summed). Trial conditions: the runs each has. "
           "Reference rows: round 3, mean ± sd of 10 runs on the same documents.", ""]
    for g, ds in GROUPS:
        out += ["## %s (%s)" % (g, ", ".join(ds)), "", "| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |", "|---|---|---|---|---|---|---|---|---|"]
        for c, label in REF:
            v = refs[g][c]
            out.append("| %s | 10 | %s | |" % (label, " | ".join("%.1f ± %.1f" % tuple(v[m]) for m in METRICS + ["jumach"])))
        for c in order:
            v = table.get(g, {}).get(c)
            if v:
                out.append("| %s | %d | %s | %.1f |" % (c, v["runs"], " | ".join("%.1f" % v[m] if m in v else "" for m in METRICS + ["jumach"]), v["lookups"]))
        out.append("")
    open(os.path.join(HERE, "analysis", "scores.md"), "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
