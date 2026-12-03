"""The gold examples of E3a (few-shot), from the clean training data only.

    python3 scripts/fewshot.py            # writes resources/fewshot/fixed/<lang>.md, resources/fewshot/retrieved/<doc>.md

fixed      one set per language (zh, en), the same for every document: up to FIXED_N training sentences chosen
           greedily to cover as many kinds of construction as possible (abstract concepts, entity types, roles,
           attribute values, document-level relation types, each counted once), sentences of 6-40 tokens, at
           most two from one document; then one whole short training document with its document-level
           relations (zh: chinese_umr-0012, 8 sentences; en: english_umr-0002, 2 sentences).
retrieved  one set per test document: for each of its sentences the RETR_K training sentences that share the
           most words with it (Chinese: character bigrams, other languages: lower-cased words without
           punctuation; Jaccard), each training sentence once per document, at most RETR_MAX in all; each with
           its own part of the document-level annotation.

The training files are those of resources/training/training-clean (english_umr-0001 and -0003 are not
there: they are the test texts en-0006 and en-0008). Training sentences whose text equals a sentence of
any test file are never used. Chunks of the reflection experiments are not affected (they do not use
few-shot examples).
"""
import json
import os
import re
import sys
from collections import Counter

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "lib"))
import umrdoc  # noqa: E402

TRAIN = os.path.join(PKG, "resources", "training", "training-clean")
DIRS = {"zh": "chinese", "en": "english"}
FIXED_N = {"zh": 12, "en": 12}
WHOLE = {"zh": "chinese_umr-0012", "en": "english_umr-0002"}
RETR_K, RETR_MAX = 3, 60
STOP = set("the a an of to and in on at for is was were be been are it that this with as by from or not "
           "he she they we you i his her their its our your".split())


def plain(t):
    return re.sub(r"\s+", "", t)


def load_lang(lang, test_texts):
    out = []
    folder = os.path.join(TRAIN, DIRS[lang])
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".umr"):
            continue
        doc = umrdoc.load(os.path.join(folder, name))
        for s in doc["sents"]:
            text = " ".join(s["words"])
            if not s["words"] or plain(text) in test_texts:
                continue
            g = s["gold"][umrdoc.SECTIONS[0]]
            if not g.strip() or "(" not in g:
                continue
            out.append({"doc": doc["name"], "index": s["index"], "words": s["words"], "text": text, "graph": g.strip(),
                        "docrel": s["gold"][umrdoc.SECTIONS[2]].strip()})
    return out


def features(ex):
    g, d = ex["graph"], ex["docrel"]
    f = set()
    f |= {"concept:" + c for c in re.findall(r"/ ([a-z][a-z-]*-9\d)\b", g)}             # abstract predicates
    f |= {"type:" + c for c in re.findall(r"/ ([a-z][a-z-]*)\s*\n?\s*:name", g)}         # entity types
    f |= {"role:" + r for r in re.findall(r"(:[A-Za-z][\w-]*)", g) if not r.startswith(":op")}
    f |= {"attr:" + a + " " + v for a, v in re.findall(r"(:aspect|:refer-number|:refer-person|:polarity|:mode|"
                                                         r":degree|:modal-strength)\s+([\w-]+)", g)}
    f |= {"doc:" + r for r in re.findall(r":(before|after|contained|overlap|depends-on|same-entity|same-event|"
                                         r"subset-of|full-affirmative|partial-affirmative|neutral-affirmative|"
                                         r"neutral-negative|partial-negative|full-negative|unspecified)\b", d)}
    return f


def fmt(ex, head="Example"):
    return ("### %s (%s, sentence %d)\n\n```\nWords: %s\n\n# sentence level graph:\n%s\n\n"
            "# document level annotation (this sentence's part):\n%s\n```\n" % (
                head, ex["doc"], ex["index"], ex["text"], ex["graph"], ex["docrel"] or "(none)"))


def fixed(lang, pool):
    cand = [e for e in pool if 6 <= len(e["words"]) <= 40 and e["doc"] != WHOLE[lang]]
    feats = {id(e): features(e) for e in cand}
    chosen, covered, per_doc = [], set(), Counter()
    while len(chosen) < FIXED_N[lang]:
        best = max((e for e in cand if e not in chosen and per_doc[e["doc"]] < 2),
                   key=lambda e: (len(feats[id(e)] - covered), -len(e["words"])), default=None)
        if best is None or not (feats[id(best)] - covered):
            break
        chosen.append(best)
        covered |= feats[id(best)]
        per_doc[best["doc"]] += 1
    whole = [e for e in pool if e["doc"] == WHOLE[lang]]
    parts = ["Sentences chosen to cover the main kinds of construction (%d), then a whole short document." % len(chosen)]
    parts += [fmt(e) for e in chosen]
    parts.append("### A whole short document (%s, %d sentences), with its document-level relations\n" % (
        WHOLE[lang], len(whole)))
    parts += [fmt(e, "Sentence") for e in whole]
    return "\n".join(parts), {"sentences": [(e["doc"], e["index"]) for e in chosen], "whole": WHOLE[lang],
                              "features_covered": len(covered)}


def keys(lang, words):
    if lang == "zh":
        chars = [c for c in "".join(words) if not re.match(r"[\W\d_]", c)]
        return {a + b for a, b in zip(chars, chars[1:])}
    return {w.lower() for w in words if re.search(r"\w", w) and w.lower() not in STOP}


def retrieved(lang, pool, doc):
    idx = [(e, keys(lang, e["words"])) for e in pool]
    used, parts = set(), []
    for s in doc["sents"]:
        k = keys(lang, s["words"])
        if not k:
            continue
        scored = sorted(((len(k & ke) / len(k | ke), e) for e, ke in idx if ke and (e["doc"], e["index"]) not in used),
                        key=lambda x: -x[0])[:RETR_K]
        for sc, e in scored:
            if sc <= 0 or len(used) >= RETR_MAX:
                continue
            used.add((e["doc"], e["index"]))
            parts.append(fmt(e, "For sentence %d: example" % s["index"]))
    return "\n".join(parts) or "(no training sentence shares words with this document)", sorted(used)


def main():
    docs = json.load(open(os.path.join(PKG, "data", "docs.json"), encoding="utf-8"))["docs"]
    tests = [d for d in docs if d["kind"] == "test"]
    test_texts = set()
    for d in tests:
        for line in open(os.path.join(PKG, "data", "input", d["doc"] + ".txt"), encoding="utf-8"):
            if line.strip():
                test_texts.add(plain(line))
    os.makedirs(os.path.join(PKG, "resources", "fewshot", "fixed"), exist_ok=True)
    os.makedirs(os.path.join(PKG, "resources", "fewshot", "retrieved"), exist_ok=True)
    report = {}
    for lang in ("zh", "en"):
        pool = load_lang(lang, test_texts)
        text, info = fixed(lang, pool)
        open(os.path.join(PKG, "resources", "fewshot", "fixed", lang + ".md"), "w", encoding="utf-8").write(text + "\n")
        report["fixed/" + lang] = dict(info, chars=len(text), pool=len(pool))
        for d in tests:
            if d["lang"] != lang:
                continue
            doc = umrdoc.load_blind(os.path.join(PKG, "data", "input", d["doc"] + ".txt"))
            text, used = retrieved(lang, pool, doc)
            open(os.path.join(PKG, "resources", "fewshot", "retrieved", d["doc"] + ".md"), "w",
                 encoding="utf-8").write(text + "\n")
            report["retrieved/" + d["doc"]] = {"examples": len(used), "chars": len(text)}
    json.dump(report, open(os.path.join(PKG, "resources", "fewshot", "report.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for k, v in report.items():
        print(k, {x: y for x, y in v.items() if x != "sentences"})


if __name__ == "__main__":
    main()
