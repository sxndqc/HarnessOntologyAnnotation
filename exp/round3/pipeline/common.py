"""Paths, the configuration and the documents of round 3, shared by the pipeline scripts (from review-round2,
with named document sets and the gold of data/docs.json "gold_file")."""
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "lib"))
sys.path.insert(0, PKG)

CONFIG = json.load(open(os.path.join(PKG, "config.json"), encoding="utf-8"))
DOCS = json.load(open(os.path.join(PKG, "data", "docs.json"), encoding="utf-8"))["docs"]
RUNS = os.path.join(PKG, "runs")
ANALYSIS = os.path.join(PKG, "analysis")


def label(m):
    """The run folder of an entry of config.json "models": gpt-6.1-sol-medium-r1 (model, effort, run)."""
    return "-".join(x for x in (m["model"], m["effort"], m.get("run", "")) if x)


def conditions(names=""):
    want = [x for x in names.split(",") if x]
    out = [c for c in CONFIG["conditions"] if not want or c["name"] in want or c["key"] in want]
    if want and len(out) != len(want):
        raise SystemExit("unknown condition in %r (have: %s)" % (names, ", ".join(c["name"] for c in CONFIG["conditions"])))
    return out


def models(names=""):
    want = [x for x in names.split(",") if x]
    out = [m for m in CONFIG["models"] if not want or m["model"] in want or m["key"] in want]
    if want and len(out) != len(want):
        raise SystemExit("unknown run in %r (have: %s)" % (names, ", ".join(m["key"] for m in CONFIG["models"])))
    return out


def docs(names=""):
    want = [x for x in names.split(",") if x and x != "all"]
    if len(want) == 1 and doc_set(want[0]) is not None:     # a named set: test, test-zhen, chunks-zh-train, ...
        return doc_set(want[0])
    out = [d for d in DOCS if not want or d["doc"] in want]
    if want and len(out) != len(want):
        raise SystemExit("unknown document in %r" % names)
    return out


def doc_set(name):
    """A named set of documents (config.json "docs" of a condition, or --docs):
    test        the 30 test files of the shared task
    test-zhen   the 20 Chinese and English test files
    test-zh, test-en, ...   the test files of one language
    chunks-zh-train, chunks-zh-dev, chunks-en-train, chunks-en-dev   training chunks
    all         every document of data/docs.json"""
    if name in ("all", ""):
        return list(DOCS)
    if name == "test":
        return [d for d in DOCS if d["kind"] == "test"]
    if name == "test-zhen":
        return [d for d in DOCS if d["kind"] == "test" and d["lang"] in ("zh", "en")]
    if name.startswith("test-"):
        return [d for d in DOCS if d["kind"] == "test" and d["lang"] == name[5:]]
    m = re.match(r"^chunks-(\w+)-(train|dev)$", name)
    if m:
        return [d for d in DOCS if d["kind"] == "chunk" and d["lang"] == m.group(1) and d["split"] == m.group(2)]
    return None


def cond_docs(cond, ds):
    """The documents of ds a condition runs on (its "docs": a set name of doc_set, or a list of names)."""
    want = cond.get("docs", "test")
    names = {d["doc"] for d in (doc_set(want) if isinstance(want, str) else [x for x in DOCS if x["doc"] in want])}
    return [d for d in ds if d["doc"] in names]


def lang_label(lang):
    """How a task description names the language: zh and en as before, others with their name."""
    return CONFIG.get("lang_labels", {}).get(lang, lang)


def systems():
    """[(key 's3/r1', condition, model entry, run dir)] in the order of config.json: condition / run."""
    return [("%s/%s" % (c["key"], m["key"]), c, m, os.path.join(RUNS, c["name"], label(m)))
            for c in CONFIG["conditions"] for m in CONFIG["models"]]


def gold_path(d):
    """The gold a document is scored against: data/gold_st22 (UMR 2.2 test-gold) for a test file,
    data/gold_chunks for a training chunk (docs.json "gold_file")."""
    return os.path.join(PKG, d["gold_file"])


def load_input(d):
    """The document as a model gets it: the tokens of the gold file, nothing else."""
    import umrdoc
    return umrdoc.load_blind(os.path.join(PKG, "data", "input", d["doc"] + ".txt"))
