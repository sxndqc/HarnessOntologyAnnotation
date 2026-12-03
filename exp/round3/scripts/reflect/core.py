"""What the reflection experiments (E1c, E3c) share: annotate chunks or test files with a candidate text, score
them, describe the errors for a reflector, ask a reflector, check what it wrote.

The annotator is the round's Codex runner (pipeline/run_codex.py, whole-document sessions, model r1 unless
--runs says otherwise) on a condition of config.json with the candidate put into its {notes} or
{search_policy} block. The reflector is `codex exec` with no tools (a text-in, text-out call in an empty
directory), model and effort from REFLECTOR (default gpt-6.1-sol, high).

With FAKE=1 nothing calls Codex: the annotation is the gold with every third :aspect value changed, and the
reflector answers with a fixed small edit. This is only for testing the plumbing (python3 scripts/reflect/
gepa_run.py ... with FAKE=1); its numbers mean nothing.
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace

PKG = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EXP = os.path.dirname(PKG)
sys.path.insert(0, os.path.join(PKG, "pipeline"))
sys.path.insert(0, os.path.join(PKG, "lib"))
import common as C  # noqa: E402
import run_codex as RC  # noqa: E402
import ancast_run as A  # noqa: E402
import umrdoc  # noqa: E402

FAKE = os.environ.get("FAKE") == "1"
REFLECTOR = {"model": os.environ.get("REFLECTOR_MODEL", "gpt-6.1-sol"),
             "effort": os.environ.get("REFLECTOR_EFFORT", "high")}
LEAK_ZH, LEAK_WORDS = 8, 6          # a copied run this long (characters without spaces / words) is a leak
GUIDE_COPY = 120                    # characters (spaces ignored) copied from the guidelines = a restatement
_lock = threading.Lock()


def doc(name):
    return next(d for d in C.DOCS if d["doc"] == name)


def docs(set_name):
    return C.docs(set_name)


# ------------------------------------------------------------------ annotate

def annotate(cond_name, ds, block, text, out_label, model_key="r1", jobs=None):
    """Annotate the documents ds with `text` in the condition's block ("notes" or "search_policy").
    Output: runs/<cond>/<model>-<out_label>/<doc>.umr (kept: a candidate is never annotated twice).
    Returns {doc: path of the .umr or None}."""
    cond = dict(next(c for c in C.CONFIG["conditions"] + EXTRA_CONDS if c["name"] == cond_name))
    model = next(m for m in C.CONFIG["models"] if m["key"] == model_key)
    out_dir = os.path.join(C.RUNS, cond["name"], C.label(model) + "-" + out_label)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "_%s.md" % block)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")
    a = SimpleNamespace(redo=False, dry_run=False, keep_work=False, out_label=out_label,
                        notes=path if block == "notes" else None, search_policy=path if block == "search_policy" else None)

    def one(d):
        p = os.path.join(out_dir, d["doc"] + ".umr")
        if not os.path.exists(p):
            if FAKE:
                fake_answer(d, p, text)
            else:
                RC.whole_document(model, cond, d, a)
        return d["doc"], (p if os.path.exists(p) else None)
    with ThreadPoolExecutor(jobs or C.CONFIG["jobs"]) as ex:
        return dict(ex.map(one, ds))


# conditions only the reflection scripts use (config.json "reflection_conditions"), and the others
EXTRA_CONDS = C.CONFIG.get("reflection_conditions", [])


def fake_answer(d, p, cand=""):
    """FAKE=1: the gold, with every m-th :aspect value changed, m = 2 + the candidate's length mod 4 (to test
    the plumbing only: different candidates get different scores)."""
    text = open(C.gold_path(d), encoding="utf-8").read()
    k, every = [0], 2 + len(cand.strip()) % 4

    def f(m):
        k[0] += 1
        return m.group(0) if k[0] % every else ":aspect state"
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(re.sub(r":aspect \w+", f, text))


# ------------------------------------------------------------------ score

def judge_units(pred, gold):
    """umrjudge units (exp/judges/umrjudge.py), without the three checks round 2 dropped."""
    sys.path.insert(0, os.path.join(PKG, "vendor", "umrancast"))
    sys.path.insert(0, os.path.join(EXP, "judges"))
    import umrjudge
    spec = umrjudge.load_spec()
    try:
        units = umrjudge.judge_file(pred, gold, spec)["units"]
    except Exception as e:
        return [], {"error": str(e)[:300]}
    units = [u for u in units if u.get("check") not in ("a_granularity", "f_wiki", "g_reentrancy")]
    for u in units:
        u["credit"] = umrjudge.credit_of(u, spec)
    return units, umrjudge.score(units, spec)


def score(d, pred):
    """{"comp", "sent", "judge": {check: F}, "units": [units that are not correct]} of one document."""
    if pred is None:
        return {"comp": 0.0, "sent": 0.0, "judge": {}, "units": [], "error": "no answer"}
    gold = C.gold_path(d)
    r = A.pair(pred, gold)
    units, js = judge_units(pred, gold)
    return {"comp": r["doc"].get("comp") or 0.0, "sent": r["doc"].get("sent") or 0.0,
            "judge": {k: (v.get("score") if isinstance(v, dict) else None) for k, v in (js or {}).items()},
            "units": [u for u in units if u.get("verdict") != "correct"]}


def _by_sentence(path):
    if not path or not os.path.exists(path):
        return {}
    try:
        return {x["index"]: x for x in umrdoc.load(path)["sents"]}
    except Exception:
        return {}


def feedback(d, pred, s, max_units=120):
    """What the reflector sees of one annotated chunk: sentence by sentence the words, the annotation and the
    gold (sentence-level graph and the sentence's document-level part), then the errors the judge found."""
    P, G = _by_sentence(pred), _by_sentence(C.gold_path(d))
    g0, g2 = umrdoc.SECTIONS[0], umrdoc.SECTIONS[2]
    out = ["## Chunk %s (from %s; AnCast++ comprehensive %.1f)" % (d["doc"], d.get("source", ""), s["comp"])]
    if not P:
        out.append("(the annotator gave no usable annotation)")
    for k in sorted(G):
        p = P.get(k, {"gold": {g0: "(none)", g2: "(none)"}})
        out += ["### Sentence %d: %s" % (k, " ".join(G[k]["words"])),
                "Annotation:", "```", p["gold"][g0] or "(none)", p["gold"][g2] or "(no document-level part)", "```",
                "Gold:", "```", G[k]["gold"][g0], G[k]["gold"][g2] or "(no document-level part)", "```"]
    out.append("### Errors found by the judge (sentence | check | verdict | gold -> annotation | detail)")
    bad = s["units"]
    for u in bad[:max_units]:
        detail = u.get("detail") or ""
        if detail.replace(" ", "") == ("%s->%s" % (u.get("gold"), u.get("pred"))).replace(" ", ""):
            detail = ""
        out.append("%s | %s | %s | %s -> %s%s" % (u.get("sent", "doc"), u.get("check"), u.get("verdict"),
                                                   u.get("gold") or "-", u.get("pred") or "-", (" | " + detail) if detail else ""))
    if len(bad) > max_units:
        out.append("... (%d more)" % (len(bad) - max_units))
    if not bad:
        out.append("(none)")
    return "\n".join(out)


# ------------------------------------------------------------------ the reflector

def reflect_call(prompt, out_path):
    """One text-in, text-out call of the reflector (codex exec with no tools, in an empty directory)."""
    if os.path.exists(out_path):
        return open(out_path, encoding="utf-8").read()
    if FAKE:
        text = FAKE_REFLECTION
    else:
        w = tempfile.mkdtemp(prefix="reflector-")
        try:
            cx = C.CONFIG["codex"]
            cmd = [cx["bin"]] + cx["exec_args"] + cx.get("clean_args", [])
            cmd = [x for x in cmd if x not in ("workspace-write",)]
            if "--sandbox" in cmd:
                cmd[cmd.index("--sandbox") + 1:cmd.index("--sandbox") + 1] = ["read-only"]
            cmd += [cx["model_flag"], REFLECTOR["model"], cx["cd_flag"], w, cx["last_message_flag"],
                    os.path.join(w, "last.txt"), "-c", cx["effort_override"].format(effort=REFLECTOR["effort"]), "-"]
            p = subprocess.run(cmd, input="Answer in text only; do not run commands or edit files.\n\n" + prompt,
                               capture_output=True, text=True, env=RC.codex_env(), timeout=3600)
            text = open(os.path.join(w, "last.txt"), encoding="utf-8").read() if os.path.exists(
                os.path.join(w, "last.txt")) else ""
            if not text.strip():
                raise RuntimeError("the reflector gave no answer: " + (p.stdout + p.stderr)[-500:])
        finally:
            shutil.rmtree(w, ignore_errors=True)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(out_path[:-3] + ".prompt.md", "w", encoding="utf-8") as f:
        f.write(prompt)
    return text


FAKE_REFLECTION = """The annotation writes the wrong aspect for completed past events.

```text
- A completed event in the past (了, 过, a past date) has `:aspect performance`, not `state`.
```

```diff
@@ -0,0 +1 @@
+- A completed event in the past (了, 过, a past date) has `:aspect performance`, not `state`.
```
Commit message: performance aspect for completed past events
"""


# ------------------------------------------------------------------ what a candidate may not contain

def plain(t):
    return re.sub(r"\s+", "", t)


_protected = {}


def protected_texts(lang):
    """The texts a candidate must not copy from, one sentence per line, words separated by spaces: every test
    file (all languages), and the training chunks of the language."""
    if lang not in _protected:
        test = "\n".join(" ".join(x["words"]) for d in C.DOCS if d["kind"] == "test" for x in C.load_input(d)["sents"])
        train = "\n".join(" ".join(x["words"]) for d in C.DOCS if d["kind"] == "chunk" and d["lang"] == lang
                          for x in C.load_input(d)["sents"])
        _protected[lang] = (test, train)
    return _protected[lang]


def copied(new_text, protected, lang):
    """The first piece of new_text copied from protected: LEAK_ZH characters for Chinese (spaces ignored, a
    piece with at least one Chinese character), LEAK_WORDS words otherwise; '' if none."""
    if lang == "zh":
        t, prot = plain(new_text), plain(protected)
        for i in range(0, max(0, len(t) - LEAK_ZH + 1)):
            piece = t[i:i + LEAK_ZH]
            if re.search(r"[\u4e00-\u9fff]", piece) and piece in prot:
                return piece
        return ""
    words = re.findall(r"\w+", new_text.lower())
    prot = " " + " ".join(re.findall(r"\w+", protected.lower())) + " "
    for i in range(0, max(0, len(words) - LEAK_WORDS + 1)):
        piece = " ".join(words[i:i + LEAK_WORDS])
        if " " + piece + " " in prot:
            return piece
    return ""


_guide = {}


def restates_guideline(new_text):
    """A piece of GUIDE_COPY characters (spaces ignored) the candidate copied from the full or the abridged
    guidelines; '' if none. Notes are to add what the guidelines do not say, not to repeat them."""
    if not _guide:
        for g in ("umr_guidelines.md", "umr_guidelines_abridged.md"):
            _guide[g] = plain(open(os.path.join(PKG, "resources", "guidelines", g), encoding="utf-8").read())
    t = plain(new_text)
    for i in range(0, max(0, len(t) - GUIDE_COPY + 1), 20):
        piece = t[i:i + GUIDE_COPY]
        if any(piece in g for g in _guide.values()):
            return piece
    return ""


def check_candidate(text, lang, constraint, max_chars):
    """Problems that make a candidate inadmissible (a list; empty = admissible)."""
    problems = []
    if len(text) > max_chars:
        problems.append("longer than %d characters (%d)" % (max_chars, len(text)))
    test, train = protected_texts(lang)
    c = copied(text, test, lang)
    if c:
        problems.append("copies a test text: %r" % c)
    if constraint == "rules":
        c = copied(text, train, lang)
        if c:
            problems.append("copies a training text (rules only): %r" % c)
    g = restates_guideline(text)
    if g:
        problems.append("copies the guidelines (%d+ characters): %r" % (GUIDE_COPY, g[:60]))
    return problems


CONSTRAINT = {
    "rules": "Write general rules only. Do not record details: no specific words, names, sentences or annotations of "
             "these sentences, and no examples taken from them; describe each case by its kind (a verb of saying "
             "with a clause object, a noun modified by a measure phrase). Short schematic patterns such as X 的 Y or "
             "(x / ...-01 :ARG0 ...) are fine. A rule that copies a piece of a training sentence is rejected.",
    "cases": "Record cases: for each problem, write the concrete case from these sentences (the words, and the "
             "correct annotation fragment, a line or two) under a heading for its kind; keep cases short, and merge "
             "or drop old ones when the notes get near their size limit.",
    "free": "Write whatever will help most on other documents: rules, cases, or both.",
}


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with _lock, open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def rng(seed):
    return random.Random(seed)
