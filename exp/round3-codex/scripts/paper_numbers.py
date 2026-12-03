"""The numbers of the paper: analysis/scores.json (pipeline/score.py) and reflect/ -> analysis/r3numbers.tex.

    python3 scripts/paper_numbers.py                     # writes analysis/r3numbers.tex
    python3 scripts/paper_numbers.py --paper ../../../harness-reflect-paper
                                                         # and copies it to <paper>/tables/r3numbers.tex

The paper is its own repository (harness-reflect-paper, synced with Overleaf); analysis/r3numbers.tex
is the copy kept here, committed with the scores it comes from.

The paper reads every number with \\res{setting}{group}{metric} (main.tex); a number this file does not define
is printed as a red TBD, so the paper compiles before every experiment is done. Each line here is
\\setres{setting}{group}{metric}{value}.

  setting   st-orange, st-sema (the shared-task systems' released outputs), a condition (g1-abridged, g3-search, d2-fewshot-retr, s3-all-clean, ...; g0-oneline and
            g2-full-file are round 2's runs, g0-oneline-round2 and g2-full-file-round2, until the round-3 runs
            are there: then \\setres{<setting>}{all}{fromround2}{1} is not written), or a reflection checkpoint <trajectory>-k<k> / <trajectory>-best
            (reflect/manifest.json; the empty notes: notes-empty), or an ablation tag (notes_test.py --tag)
  group     a test language (zh en cs it la arp nv), zhen (the 19 zh and en files that count), all (the 29
            files that count; en-0008 never counts), en0008 (that file alone), dev (reflection: the dev
            chunks), train (reflection: the minibatches)
  metric    jm (juːmæʧ), comp sent modal temporal coref (AnCast++), j-<check> (umrjudge F1, e.g. j-c_aspect):
            the mean of the two wordings r1 and r2; the same with -r1 / -r2 for one wording; d-<metric> the
            difference to g1-abridged (the abridged-guidelines baseline) in the same group, for an ablation tag
            to the best notes of its trajectory (<trajectory>-best);
            reflection only: kept, tried (proposals kept / tried), chars (size of the notes)

One decimal everywhere; differences with a sign.
"""
import argparse
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "pipeline"))
import common as C  # noqa: E402

OUT = os.path.join(PKG, "analysis", "r3numbers.tex")
BY_NAME = {d["doc"]: d for d in C.DOCS}
BASE = "g1-abridged"
METRICS = ("jm", "comp", "sent", "modal", "temporal", "coref")
# settings whose round-2 runs are used while the round-3 runs are missing (config.json "reuse_from_round2")
FALLBACK = {"g0-oneline": "g0-oneline-round2", "g2-full-file": "g2-full-file-round2"}


def reference(setting):
    """What d-<metric> of a setting is relative to: an ablation tag (ablate-<trajectory>-no-<domain>,
    ablate-<trajectory>-only-A34) to the best notes of its trajectory, everything else to g1-abridged."""
    m = re.match(r"^ablate-(.+)-(no-[a-z-]+|only-A\d+)$", setting)
    return "%s-best" % m.group(1) if m else BASE


def f1(c, g, p):
    pr, rc = (c / p if p else 0), (c / g if g else 0)
    return 100 * 2 * pr * rc / (pr + rc) if pr + rc else 0.0


def groups_of(doc):
    d = BY_NAME[doc]
    if d["kind"] != "test":
        return []
    if not d.get("aggregate", True):
        return ["en0008"]
    out = [d["lang"], "all"]
    if d["lang"] in ("zh", "en"):
        out.append("zhen")
    return out


def scores(files):
    """{group: {metric: value}} of one system's files."""
    by = {}
    for doc, r in files.items():
        for g in groups_of(doc):
            by.setdefault(g, []).append(r)
    out = {}
    for g, rs in by.items():
        row = {}
        js = [r["jumach"] for r in rs if r.get("jumach")]
        row["jm"] = f1(*[sum(x) for x in zip(*js)]) if js else None
        for k in METRICS[1:]:
            xs = [r["ancast"].get(k) for r in rs if r["ancast"].get(k) is not None]
            row[k] = sum(xs) / len(xs) if xs else None
        tot = {}
        for r in rs:
            for check, v in (r.get("judge") or {}).items():
                if not check.startswith("_"):
                    t = tot.setdefault(check, [0.0, 0, 0.0, 0])
                    for i in range(4):
                        t[i] += v[i]
        for check, (gc, gn, pc, pn) in tot.items():
            rec, pre = (gc / gn if gn else None), (pc / pn if pn else None)
            if rec is not None and pre is not None:
                row["j-" + check] = 100 * 2 * rec * pre / (rec + pre) if rec + pre else 0.0
            elif rec is not None or pre is not None:
                row["j-" + check] = 100 * (rec if rec is not None else pre)
        out[g] = row
    return out


def setting_names(system, manifest):
    """The settings a system (<cond>/<label>) stands for, and its wording (r1/r2)."""
    cond, label = system.split("/", 1)
    if label == "release":          # a shared-task system: one run, no wordings
        return [cond], "release"
    m = re.match(r"^.*?-(r[12])(?:-(.*))?$", label)
    if not m:
        return [], None
    run, rest = m.group(1), m.group(2)
    if not rest:
        return [cond], run
    if rest.startswith("fake"):
        return [], None
    names = []
    for e in manifest.get(rest, []):
        if "name" in e:
            names.append("%s-k%s" % (e["name"], e["k"]) if e["k"] != "best" else "%s-best" % e["name"])
            if e["k"] == 0:
                names.append("notes-empty")
        elif "tag" in e:
            names.append(e["tag"])
    return sorted(set(names)), run


def fmt(x, signed=False):
    if x is None:
        return None
    s = ("%+.1f" if signed else "%.1f") % x
    return s.replace("-", "$-$") if signed else s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", help="the paper's checkout: also write <paper>/tables/r3numbers.tex")
    a = ap.parse_args()
    outs = [OUT]
    if a.paper:
        if not os.path.exists(os.path.join(a.paper, "main.tex")):
            sys.exit("--paper %s: no main.tex there" % a.paper)
        outs.append(os.path.join(a.paper, "tables", "r3numbers.tex"))
    sc = json.load(open(os.path.join(C.ANALYSIS, "scores.json"), encoding="utf-8"))
    mpath = os.path.join(PKG, "reflect", "manifest.json")
    manifest = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
    per = {}         # setting -> run -> {group: {metric: value}}
    for system, files in sc["files"].items():
        names, run = setting_names(system, manifest)
        s = scores(files)
        for n in names:
            per.setdefault(n, {})[run] = s
    lines, values = [], {}
    for n, runs in sorted(per.items()):
        for run, s in sorted(runs.items()):
            for g, row in s.items():
                for k, v in row.items():
                    values[(n, g, "%s-%s" % (k, run))] = v
        if set(runs) == {"release"}:
            for g, row in runs["release"].items():
                for k, v in row.items():
                    values[(n, g, k)] = v
        if len(runs) == 2:
            a, b = runs["r1"], runs["r2"]
            for g in set(a) & set(b):
                for k in set(a[g]) & set(b[g]):
                    if a[g][k] is not None and b[g][k] is not None:
                        values[(n, g, k)] = (a[g][k] + b[g][k]) / 2
    for n in FALLBACK:          # round 2's runs stand in until the round-3 runs are there
        if not any(key[0] == n for key in values):
            for (m, g, k), v in list(values.items()):
                if m == FALLBACK[n]:
                    values[(n, g, k)] = v
            if any(key[0] == n for key in values):
                values[(n, "all", "fromround2")] = 1
    for (n, g, k), v in list(values.items()):
        ref = reference(n)
        if n != ref and "-r" not in k and (ref, g, k) in values and v is not None:
            values[(n, g, "d-" + k)] = v - values[(ref, g, k)]
    base = os.path.join(PKG, "reflect")
    for name in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        if name.startswith("fake"):
            continue
        lin, hist = os.path.join(base, name, "lineage.json"), os.path.join(base, name, "history.json")
        if os.path.exists(lin):
            L = json.load(open(lin, encoding="utf-8"))
            for k, v in enumerate(L["dev_mean"]):
                values[("%s-k%d" % (name, k), "dev", "comp")] = v
            values[("%s-best" % name, "dev", "comp")] = L["dev_mean"][L["best"]]
            values[(name, "all", "kept")] = len(L["dev_mean"]) - 1
            values[(name, "all", "chars")] = L["chars"][L["best"]]
            props = [x for x in os.listdir(os.path.join(base, name, "proposals")) if re.match(r"^\d+\.json$", x)]
            values[(name, "all", "tried")] = len(props)
        elif os.path.exists(hist):
            H = json.load(open(hist, encoding="utf-8"))
            for k, v in enumerate(H["dev_mean"]):
                values[("%s-k%d" % (name, k), "dev", "comp")] = v
            values[("%s-best" % name, "dev", "comp")] = H["dev_mean"][-1]
            values[(name, "all", "kept")] = len(H["versions"]) - 1
            values[(name, "all", "tried")] = len(H["history"])
            values[(name, "all", "chars")] = len(H["versions"][-1]["text"].strip())
    for (n, g, k), v in sorted(values.items()):
        if v is None:
            continue
        if k in ("kept", "tried", "chars", "fromround2"):
            val = "%d" % v
        else:
            val = fmt(v, signed=k.startswith("d-"))
        lines.append("\\setres{%s}{%s}{%s}{%s}" % (n, g, k, val))
    text = ("% generated by exp/round3-codex/scripts/paper_numbers.py (HarnessOntologyAnnotation) from "
            "exp/round3-codex/analysis/scores.json and exp/round3-codex/reflect/; do not edit\n" + "\n".join(lines) + "\n")
    for out in outs:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print("%d numbers -> %s" % (len(lines), os.path.relpath(out, os.getcwd())))


if __name__ == "__main__":
    main()
