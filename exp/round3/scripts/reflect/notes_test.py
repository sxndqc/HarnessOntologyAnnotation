"""E3c on the test files: annotate the test files of a language with notes, from a trajectory or from a file.

    python3 scripts/reflect/notes_test.py --name gepa-notes-zh-rules               # checkpoints 0, 1, 2, 4, best
    python3 scripts/reflect/notes_test.py --name git-notes-zh-cases --ks 0,1,2,3,best
    python3 scripts/reflect/notes_test.py --all                                     # every trajectory in reflect/
    python3 scripts/reflect/notes_test.py --notes analysis/items/ablate/zh-no-roles.md --lang zh --tag ablate-no-roles
    python3 scripts/reflect/notes_test.py --notes reflect/gepa-notes-zh-rules/best.md --lang zh --tag s3notes-gepa-rules --cond s3-all-notes

A trajectory's checkpoint k is candidate k of a GEPA run (reflect/<name>/candidates/<k>.md, in the order GEPA
found them; GEPA keeps a candidate only when it did better than its parent on a minibatch) or version k of a
git-edit run (reflect/<name>/versions/<k>.md, after the k-th kept commit); "best" is reflect/<name>/best.md.
Checkpoints that do not exist are skipped, and so is one whose text an earlier one already has.

Condition d4-notes (config.json "reflection_conditions"), on test-<lang> (the language of the trajectory),
with both wordings (r1, r2; --runs). The output folder is named by the hash of the notes, so the same text is
annotated once whatever trajectory it comes from: runs/d4-notes/<model>-t<hash>/. The empty notes (checkpoint
0 of every trajectory) give runs/d4-notes/<model>-t<hash of "">/, the baseline of E3c.

Writes reflect/manifest.json: for every text annotated, its hash and where it comes from ({"t1a2b3c4d":
[{"name", "k"} or {"file", "tag"}]}); analysis scripts and paper_numbers.py read it.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import gepa_run as G  # noqa: E402

MANIFEST = os.path.join(core.PKG, "reflect", "manifest.json")


def checkpoints(name, ks):
    base = os.path.join(core.PKG, "reflect", name)
    run = json.load(open(os.path.join(base, "run.json"), encoding="utf-8"))
    folder = "versions" if os.path.isdir(os.path.join(base, "versions")) else "candidates"
    out, seen = [], set()
    for k in ks:
        p = os.path.join(base, "best.md") if k == "best" else os.path.join(base, folder, "%s.md" % k)
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read().strip()
        if text in seen:
            continue
        seen.add(text)
        out.append((k, text))
    return run, out


def record(h, entry):
    m = json.load(open(MANIFEST, encoding="utf-8")) if os.path.exists(MANIFEST) else {}
    if entry not in m.setdefault(h, []):
        m[h].append(entry)
    core.write_json(MANIFEST, m)


def run_text(text, lang, runs, entry, cond="d4-notes"):
    h = G.text_hash(text)
    label = ("fake-" if core.FAKE else "") + "t" + h
    record(label, entry)
    ds = core.docs("test-" + lang)
    for r in runs:
        paths = core.annotate(cond, ds, "notes", text, label, r)
        miss = [k for k, v in paths.items() if v is None]
        print("%s %s %s: %d/%d documents%s" % (entry.get("name") or entry.get("tag"), entry.get("k", ""), r,
                                              len(ds) - len(miss), len(ds), (" (missing: %s)" % ",".join(miss)) if miss else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", default=None, help="a trajectory in reflect/")
    ap.add_argument("--all", action="store_true", help="every trajectory in reflect/ (not fake-*)")
    ap.add_argument("--ks", default="0,1,2,4,best")
    ap.add_argument("--notes", default=None, help="a notes file (with --lang and --tag)")
    ap.add_argument("--lang", choices=["zh", "en"], default=None)
    ap.add_argument("--tag", default=None)
    ap.add_argument("--runs", default="r1,r2")
    ap.add_argument("--cond", default="d4-notes", help="d4-notes (default) or s3-all-notes (with --notes)")
    a = ap.parse_args()
    runs = [x for x in a.runs.split(",") if x]
    if a.notes:
        if not (a.lang and a.tag):
            raise SystemExit("--notes needs --lang and --tag")
        text = open(a.notes if os.path.isabs(a.notes) else os.path.join(core.PKG, a.notes), encoding="utf-8").read()
        run_text(text, a.lang, runs, {"file": a.notes, "tag": a.tag, "cond": a.cond}, a.cond)
        return
    names = [a.name] if a.name else []
    if a.all:
        base = os.path.join(core.PKG, "reflect")
        names = sorted(n for n in os.listdir(base) if os.path.exists(os.path.join(base, n, "run.json"))
                       and not n.startswith("fake") and json.load(open(os.path.join(base, n, "run.json")))["target"] == "notes")
    if not names:
        raise SystemExit("give --name, --all or --notes")
    ks = [x if x == "best" else int(x) for x in a.ks.split(",")]
    for n in names:
        run, cps = checkpoints(n, ks)
        for k, text in cps:
            run_text(text, run["lang"], runs, {"name": n, "k": k})


if __name__ == "__main__":
    main()
