"""Score every output of round 3 (and the reused round-2 runs) against its gold, three ways.

    python3 pipeline/score.py [--jobs 6] [--set test|chunks|all] [--conds g1-abridged,d4-notes]

  juːmæʧ     ufal/umrtools compare_umr.pl (vendor/umrtools): counts (correct, gold, predicted) per file;
             a language's score is the F1 of the counts summed over its files (as micro_average.pl).
  AnCast++   pipeline/ancast_run.py: per file comprehensive, sentence, modal, temporal, coref F; a language's
             score is the mean over its files.
  umrjudge   exp/judges/umrjudge.py: per check, units of the gold side and of the prediction side with their
             credit; a language's F1 per check is computed from the units summed over its files.

What is scored: every folder runs/<condition>/<label>/ with <doc>.umr files (label: the model run, e.g.
gpt-6.1-sol-medium-r1, with a suffix for the reflection and checkpoint runs: -t<hash of the notes>), and the
folders of config.json "reuse_from_round2" (round 2's s0-oneline and s1-full, the test files only). The gold is
data/docs.json "gold_file" (test files: UMR 2.2 test-gold; chunks: data/gold_chunks). A test file with
"aggregate": false (en-0008) is scored and listed but left out of the language's score.

Results are cached per (prediction, gold) contents in analysis/.cache/score/. Writes analysis/scores.json:
  {"files": {system: {doc: {"ancast": {...}, "jumach": [c, g, p], "judge": {check: [gold credit, gold n,
   pred credit, pred n]}}}},
   "systems": {system: {lang: {"n", "jumach", "comp", "sent", "modal", "temporal", "coref", "judge": {check: F1}}}}}
and analysis/scores.md (per language: every system, and the mean of the two wordings r1/r2 of a setting).
A system is "<condition>/<label>".
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ancast_run as A  # noqa: E402
import common as C  # noqa: E402

EXP = os.path.dirname(C.PKG)
SCRIPT = os.path.join(C.PKG, "vendor", "umrtools", "compare_umr.pl")
CACHE = os.path.join(C.ANALYSIS, ".cache", "score")
BY_NAME = {d["doc"]: d for d in C.DOCS}
_spec = {}


def systems(want_conds=None):
    """[(system name, folder)]: runs/<cond>/<label>/, the reused round-2 folders, round 1's pilot folders
    (config.json "pilot_round1", one subfolder per model) and the shared-task systems."""
    out = []
    if os.path.isdir(C.RUNS):
        for cond in sorted(os.listdir(C.RUNS)):
            if want_conds and cond not in want_conds:
                continue
            for label in sorted(os.listdir(os.path.join(C.RUNS, cond))):
                f = os.path.join(C.RUNS, cond, label)
                if os.path.isdir(f) and any(x.endswith(".umr") for x in os.listdir(f)):
                    out.append(("%s/%s" % (cond, label), f))
    for name, rel in list(C.CONFIG.get("reuse_from_round2", {}).items()) + list(C.CONFIG.get("pilot_round1", {}).items()):
        if want_conds and name not in want_conds:
            continue
        base = os.path.normpath(os.path.join(C.PKG, rel))
        for label in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            if os.path.isdir(os.path.join(base, label)):
                out.append(("%s/%s" % (name, label), os.path.join(base, label)))
    for name, rel in C.CONFIG.get("reference_systems", {}).items():
        if want_conds and name not in want_conds:
            continue
        folder = os.path.normpath(os.path.join(C.PKG, rel))
        if os.path.isdir(folder):
            out.append(("%s/release" % name, folder))
    return out


def sha(path):
    return hashlib.sha1(open(path, "rb").read()).hexdigest()


def jumach(pred, gold):
    try:
        p = subprocess.run(["perl", SCRIPT, "GOLD", gold, "SYS", pred, "--tsv"], capture_output=True, text=True,
                           timeout=1800)
    except subprocess.TimeoutExpired:
        return None
    for line in p.stdout.splitlines():
        cells = line.split("\t")
        if len(cells) >= 6 and cells[0].strip().startswith("ju"):
            return [int(cells[3]), int(cells[4]), int(cells[5])]
    return None


def judge(pred, gold):
    """{check: [gold-side credit, gold-side units, prediction-side credit, prediction-side units]}."""
    sys.path.insert(0, os.path.join(C.PKG, "vendor", "umrancast"))
    sys.path.insert(0, os.path.join(EXP, "judges"))
    import umrjudge
    if not _spec:
        _spec["s"] = umrjudge.load_spec()
    spec = _spec["s"]
    try:
        units = umrjudge.judge_file(pred, gold, spec)["units"]
    except Exception as e:
        return {"_error": str(e)[:300]}
    gs, ps = spec["scoring"]["gold_side"], spec["scoring"]["pred_side"]
    out = {}
    for u in units:
        r = out.setdefault(u["check"], [0.0, 0, 0.0, 0])
        c = umrjudge.credit_of(u, spec)
        if u["verdict"] in gs:
            r[0] += c
            r[1] += 1
        if u["verdict"] in ps:
            r[2] += c
            r[3] += 1
    return out


def one(pred, gold):
    key = sha(pred) + sha(gold)
    path = os.path.join(CACHE, key + ".json")
    if os.path.exists(path):
        try:
            return json.load(open(path, encoding="utf-8"))
        except ValueError:
            pass
    r = {"ancast": A.pair(pred, gold)["doc"], "jumach": jumach(pred, gold), "judge": judge(pred, gold)}
    os.makedirs(CACHE, exist_ok=True)
    tmp = "%s.%d.tmp" % (path, os.getpid())
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(r, f)
    os.replace(tmp, path)
    return r


def f1(c, g, p):
    pr, rc = (c / p if p else 0), (c / g if g else 0)
    return round(100 * 2 * pr * rc / (pr + rc), 2) if pr + rc else 0.0


def aggregate(files):
    """{lang: scores} of one system (its files with "aggregate" true)."""
    by_lang = {}
    for doc, r in files.items():
        d = BY_NAME[doc]
        if d["kind"] == "test" and not d.get("aggregate", True):
            continue
        key = d["lang"] if d["kind"] == "test" else "%s-%s-chunks" % (d["lang"], d["split"])
        by_lang.setdefault(key, []).append(r)
    out = {}
    for lang, rs in sorted(by_lang.items()):
        row = {"n": len(rs)}
        js = [r["jumach"] for r in rs if r.get("jumach")]
        row["jumach"] = f1(*[sum(x) for x in zip(*js)]) if js else None
        for k in ("comp", "sent", "modal", "temporal", "coref"):
            xs = [r["ancast"].get(k) for r in rs if r["ancast"].get(k) is not None]
            row[k] = round(sum(xs) / len(xs), 2) if xs else None
        tot = {}
        for r in rs:
            for check, v in (r.get("judge") or {}).items():
                if check.startswith("_"):
                    continue
                t = tot.setdefault(check, [0.0, 0, 0.0, 0])
                for i in range(4):
                    t[i] += v[i]
        jf = {}
        for check, (gc, gn, pc, pn) in tot.items():
            rec, pre = (gc / gn if gn else None), (pc / pn if pn else None)
            if rec is None or pre is None:
                jf[check] = round(100 * (pre if rec is None else rec), 2) if (rec, pre) != (None, None) else None
            else:
                jf[check] = round(100 * 2 * rec * pre / (rec + pre), 2) if rec + pre else 0.0
        row["judge"] = jf
        out[lang] = row
    return out


def setting(name):
    """The setting of a system: the same name with the wording r1/r2 taken out."""
    return re.sub(r"-r[12](?=$|-)", "-r*", name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--set", default="all", choices=["test", "chunks", "all"])
    ap.add_argument("--conds", default="")
    a = ap.parse_args()
    want = {x for x in a.conds.split(",") if x} or None
    tasks = []
    for name, folder in systems(want):
        for f in sorted(os.listdir(folder)):
            doc = f[:-4]
            if not f.endswith(".umr") or doc not in BY_NAME:
                continue
            d = BY_NAME[doc]
            if (a.set == "test" and d["kind"] != "test") or (a.set == "chunks" and d["kind"] != "chunk"):
                continue
            tasks.append((name, doc, os.path.join(folder, f), C.gold_path(d)))
    print("%d files to score" % len(tasks), flush=True)
    with ThreadPoolExecutor(a.jobs) as pool:
        res = list(pool.map(lambda t: one(t[2], t[3]), tasks))
    files = {}
    for (name, doc, _, _), r in zip(tasks, res):
        files.setdefault(name, {})[doc] = r
    out = {"files": files, "systems": {n: aggregate(fs) for n, fs in files.items()}}
    groups = {}
    for n in out["systems"]:
        groups.setdefault(setting(n), []).append(n)
    out["settings"] = {}
    for s, ns in groups.items():
        langs = set.intersection(*[set(out["systems"][n]) for n in ns])
        row = {}
        for lang in langs:
            rows = [out["systems"][n][lang] for n in ns]
            row[lang] = {"runs": ns, "n": rows[0]["n"]}
            for k in ("jumach", "comp", "sent", "modal", "temporal", "coref"):
                xs = [r[k] for r in rows if r[k] is not None]
                row[lang][k] = round(sum(xs) / len(xs), 2) if len(xs) == len(rows) else None
        out["settings"][s] = row
    with open(os.path.join(C.ANALYSIS, "scores.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    L = ["# Scores (pipeline/score.py)", "",
         "juːmæʧ: F1 of the counts summed over a language's files; AnCast++: mean over the files "
         "(comprehensive, sentence, modal, temporal, coref). en-0008 is left out of en. Settings: the mean of the "
         "wordings r1 and r2 (both must be there).", ""]
    langs = sorted({lang for s in out["settings"].values() for lang in s})
    for lang in langs:
        L += ["## " + lang, "", "| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |",
              "|---|---|---|---|---|---|---|---|---|"]
        for s in sorted(out["settings"]):
            r = out["settings"][s].get(lang)
            if not r:
                continue
            L.append("| %s | %d | %s | %s | %s | %s | %s | %s | %d |" % (
                s, r["n"], *["–" if r[k] is None else "%.2f" % r[k] for k in ("jumach", "comp", "sent", "modal",
                                                                            "temporal", "coref")], len(r["runs"])))
        L.append("")
    with open(os.path.join(C.ANALYSIS, "scores.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()
