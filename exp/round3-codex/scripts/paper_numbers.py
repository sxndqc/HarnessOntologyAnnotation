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

Also the numbers of the other round-3 study, exp/round3 (Claude Sonnet 5.5 through the claude CLI, ten runs per
setting on four test documents cut to 25 sentences; its own scoring in exp/round3/analysis/ancast.json), under
settings that start with sn- (sonnet_numbers below):

  setting   sn-s0 sn-s1 sn-s2g sn-s2p sn-s3 (its five settings), sn-m1r1 ... sn-m3r2 (s3 with the skill of
            reflection method 1-3 after round 1-2), sn-pmh1 ... sn-pmh4 (s3 with the paper-method skill after
            training document 1-4); a test sn-<a>-<b> (b compared with a)
  group     all (the four test documents), zh, en (two each), train (the four training documents, original
            gold), trainrev (the same against the model-revised gold)
  metric    comp sent modal temporal coref jm j-<check> (mean over the runs), <metric>-sd, n (runs); for a test
            <metric>-d (b minus a), -lo -hi (Welch 95% interval), -p (exact permutation test), -ph (Holm),
            p values with their relation ("= 0.051", "< 0.001");
            for a skill chars, bullets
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
# round 1's model folders (config.json "pilot_round1")
PILOT_MODELS = {"claude-opus-5-5-v2": "opus", "gpt-6.1-sol-medium": "gpt", "claude-code": "cc"}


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
    if cond.startswith("pilot-"):     # round 1's pilot: one run per model, three documents
        return ["%s-%s" % (cond, PILOT_MODELS.get(label, label))], "release"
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
    if round(x, 1) == 0:
        x = 0.0             # no "-0.0"
    s = ("%+.1f" if signed else "%.1f") % x
    return s.replace("-", "$-$") if signed else s


SONNET = os.path.join(os.path.dirname(PKG), "round3")
SN_COND = {"s0-oneline": "s0", "s1-abridged": "s1", "s2-guideline-search": "s2g", "s2-propbank-search": "s2p",
           "s3-full-two-tool": "s3"}
SN_GROUP = {"test": "all", "test-zh": "zh", "test-en": "en", "train": "train", "train-rev": "trainrev"}
SN_METRIC = {"comp": "comp", "sent": "sent", "modal": "modal", "temporal": "temporal", "coref": "coref", "jumach": "jm"}


def sn_name(cond):
    """sn-<short name> of an exp/round3 condition (s3-full-two-tool+m1-r1 -> sn-m1r1)."""
    if "+" in cond:
        return "sn-" + cond.split("+", 1)[1].replace("-", "")
    return "sn-" + SN_COND[cond]


def fmt_p(p):
    """A p value with its relation, for "$p$\\res{...}{...}{comp-ph}": "${}<{}0.001$" or "${}={}0.051$"."""
    return "${}<{}0.001$" if p < 0.001 else "${}={}%.3f$" % p


def sonnet_numbers():
    """{(setting, group, metric): text} from exp/round3/analysis/ancast.json (AnCast++, juːmæʧ, tests),
    exp/round3/analysis/scores.json (umrjudge F1 per check, j-<check>) and exp/round3/skills/*.meta.json."""
    path = os.path.join(SONNET, "analysis", "ancast.json")
    if not os.path.exists(path):
        return {}
    J = json.load(open(path, encoding="utf-8"))
    out = {}
    for g, conds in J["data"].items():
        for cond, ms in conds.items():
            n = sn_name(cond)
            for k, xs in ms.items():
                if k not in SN_METRIC or not xs:
                    continue
                m = SN_METRIC[k]
                mean = sum(xs) / len(xs)
                out[(n, SN_GROUP[g], m)] = fmt(mean)
                if len(xs) > 1:
                    sd = (sum((x - mean) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
                    out[(n, SN_GROUP[g], m + "-sd")] = fmt(sd)
                if k == "comp":
                    out[(n, SN_GROUP[g], "n")] = "%d" % len(xs)
    for g, fams in J["tests"].items():
        for fam, tests in fams.items():
            for key, t in tests.items():
                k, a, b = key.split("|")
                if k not in SN_METRIC:
                    continue
                n = "%s-%s" % (sn_name(a), sn_name(b)[3:])
                m = SN_METRIC[k]
                out[(n, SN_GROUP[g], m + "-d")] = fmt(t["d"], signed=True)
                out[(n, SN_GROUP[g], m + "-lo")] = fmt(t["lo"], signed=True)
                out[(n, SN_GROUP[g], m + "-hi")] = fmt(t["hi"], signed=True)
                out[(n, SN_GROUP[g], m + "-p")] = fmt_p(t["p_perm"])
                out[(n, SN_GROUP[g], m + "-ph")] = fmt_p(t["p_holm"])
    spath = os.path.join(SONNET, "analysis", "scores.json")
    if os.path.exists(spath):       # umrjudge F1 per check, pooled over a run's documents, mean over runs
        S = json.load(open(spath, encoding="utf-8"))
        checks = set(S["checks"])
        for g, grp in S["groups"].items():
            if g not in SN_GROUP:
                continue
            for cond, row in grp["conditions"].items():
                for k, v in row.items():
                    if k in checks and isinstance(v, dict) and v.get("mean") is not None:
                        out[(sn_name(cond), SN_GROUP[g], "j-" + k)] = fmt(v["mean"])
                        if v.get("sd") is not None:
                            out[(sn_name(cond), SN_GROUP[g], "j-%s-sd" % k)] = fmt(v["sd"])
    for meta in sorted(os.listdir(os.path.join(SONNET, "skills"))):
        if meta.endswith(".meta.json"):
            j = json.load(open(os.path.join(SONNET, "skills", meta), encoding="utf-8"))
            n = "sn-" + meta[:-len(".meta.json")].replace("-", "")
            out[(n, "all", "chars")] = "{:,}".format(j["chars"])
            out[(n, "all", "bullets")] = "%d" % j["bullets"]
    return out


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
            if run == "release":    # one run: the plain metric below is the run
                continue
            for g, row in s.items():
                for k, v in row.items():
                    values[(n, g, "%s-%s" % (k, run))] = v
        if set(runs) == {"release"}:
            for g, row in runs["release"].items():
                if n.startswith("pilot-") and g in ("all", "zhen"):     # the same files as zh
                    continue
                for k, v in row.items():
                    if n.startswith("pilot-") and k.startswith("j-"):
                        continue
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
    for (n, g, k), v in sorted(sonnet_numbers().items()):
        lines.append("\\setres{%s}{%s}{%s}{%s}" % (n, g, k, v))
    text = ("% generated by exp/round3-codex/scripts/paper_numbers.py (HarnessOntologyAnnotation) from "
            "exp/round3-codex/analysis/scores.json, exp/round3-codex/reflect/ and exp/round3/analysis/ancast.json; "
            "do not edit\n" + "\n".join(lines) + "\n")
    for out in outs:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print("%d numbers -> %s" % (len(lines), os.path.relpath(out, os.getcwd())))


if __name__ == "__main__":
    main()
