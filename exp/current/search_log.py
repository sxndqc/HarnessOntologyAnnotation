"""What the model looked up, and how the sentences it looked something up for differ from the others.

    python3 search_log.py --exp trial-sonnet    -> analysis/search_log.json, analysis/search_log.md   (after score.py)

Per tool condition: lookups per document, the commonest keywords, the guideline sections returned, and the
sentences the calls were made for (the `sentences` argument). Sentences with and without a lookup are compared
by length, by their AnCast sentence score under g1-spec (how hard they are without the tool) and by the change
of that score from g1-spec to the tool condition.
"""
import collections
import glob
import json
import os
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import umrdoc  # noqa: E402

EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)          # the documents and the prepared examples
BASE = "g1-spec"


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(st.mean(xs), 1) if xs else None


def main():
    scores = json.load(open(os.path.join(EXP, "analysis", "scores.json"), encoding="utf-8"))["files"]
    words = {d: {s["index"]: len(s["words"]) for s in umrdoc.load_blind(os.path.join(MAT, "data", "input", d + ".txt"))["sents"]}
             for d in CONFIG["docs"] if d not in CONFIG.get("docs_apart", [])}   # the documents kept apart are not counted
    out, md = {}, ["# Lookups of the trial", ""]
    for cond in [c for c in CONFIG["conditions"] if c.get("tools")]:
        name = cond["name"]
        per_doc, keys, heads, rows, no_snt, total = {}, collections.Counter(), collections.Counter(), [], 0, 0
        for p in sorted(glob.glob(os.path.join(EXP, "runs", name, "*", "*.meta.json"))):
            run, doc = p.split(os.sep)[-2], os.path.basename(p)[:-10]
            if doc not in words:
                continue
            log = p[:-10] + ".calls.jsonl"
            calls = [json.loads(l) for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
            per_doc["%s/%s" % (run, doc)] = len(calls)
            looked = collections.Counter()
            for c in calls:
                total += 1
                a = c["args"]
                ks = a.get("keywords") or a.get("lemmas") or []
                for k in ([ks] if isinstance(ks, (str, int)) else ks):      # a model sometimes sends one word, not a list
                    keys[str(k).lower()] += 1
                for h in c.get("returned", []) if c["tool"] == "search_guidelines" else []:
                    heads[h.split(" > ")[-1]] += 1
                sn = a.get("sentences") or []
                snts = [s for s in ([sn] if isinstance(sn, int) else sn if isinstance(sn, list) else []) if isinstance(s, int)]
                no_snt += not snts
                for s in set(snts):
                    looked[s] += 1
            mine = scores.get(name, {}).get(run, {}).get(doc, {}).get("sentences", {})
            base = scores.get(BASE, {}).get(run, {}).get(doc, {}).get("sentences", {})
            for s, n in words[doc].items():
                a, b = (mine.get(str(s)) or {}).get("ancast"), (base.get(str(s)) or {}).get("ancast")
                rows.append({"doc": doc, "snt": s, "words": n, "lookups": looked.get(s, 0), "score": a, "base": b,
                             "diff": None if a is None or b is None else round(a - b, 1)})
        if not per_doc:
            continue
        yes, no = [r for r in rows if r["lookups"]], [r for r in rows if not r["lookups"]]
        cmp_ = {k: {"sentences": len(v), "words": mean([r["words"] for r in v]), "score_under_%s" % BASE: mean([r["base"] for r in v]),
                    "score": mean([r["score"] for r in v]), "change": mean([r["diff"] for r in v])} for k, v in (("with_lookup", yes), ("without", no))}
        out[name] = {"lookups_per_doc": per_doc, "calls": total, "calls_without_sentences": no_snt, "keywords": keys.most_common(40),
                     "sections_returned": heads.most_common(30), "compare": cmp_, "sentences": rows}
        md += ["## " + name, "", "Lookups per document: " + ", ".join("%s %d" % kv for kv in per_doc.items()) + ".",
               "Calls: %d, of which %d gave no sentence numbers." % (total, no_snt), "",
               "Commonest keywords: " + ", ".join("%s (%d)" % kv for kv in keys.most_common(25)) + ".", ""]
        if heads:
            md += ["Sections returned most: " + "; ".join("%s (%d)" % kv for kv in heads.most_common(15)) + ".", ""]
        md += ["| sentences | n | words | AnCast under %s | AnCast here | change |" % BASE, "|---|---|---|---|---|---|"]
        for k, v in cmp_.items():
            md.append("| %s | %d | %s | %s | %s | %s |" % (k.replace("_", " "), v["sentences"], v["words"], v["score_under_%s" % BASE], v["score"], v["change"]))
        md.append("")
    json.dump(out, open(os.path.join(EXP, "analysis", "search_log.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(EXP, "analysis", "search_log.md"), "w", encoding="utf-8").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
