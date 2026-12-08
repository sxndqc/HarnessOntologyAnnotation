"""Build the per-language and per-document examples of a material set (materials/<name>/prepared).

    python3 prepare.py --materials full

Gold examples come from the clean training data only (resources/training/training-clean),
without english_umr-0001 and -0003 (the texts of the test files en-0006 and en-0008) and without any sentence
whose text is a test sentence.

- fewshot/fixed-<lang>.md: K sentences chosen greedily to cover as many different labels as possible.
- fewshot/retr-<doc>.md: K training sentences found by BM25 with the sentences of the document as queries, at most one
  per sentence of the document.
- both end with the same passage of PASSAGE consecutive sentences with its document-level relations.
"""
import glob
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("SP_RESOURCES", os.path.join(HERE, "resources"))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import umrdoc  # noqa: E402
from tools import search  # noqa: E402

EXP = expdir.pick()
CONFIG = json.load(open(os.path.join(EXP, "design.json" if os.path.exists(os.path.join(EXP, "design.json")) else "config.json"), encoding="utf-8"))
MAT = EXP
K, PASSAGE = 10, 5
TRAIN = os.path.join(HERE, "resources", "training", "training-clean")
SKIP_DOCS = {"english_umr-0001", "english_umr-0003"}
DIRS = {"zh": "chinese", "en": "english", "cs": "czech", "arp": "arapaho", "nv": "navajo"}
COMMON = {":ARG0", ":ARG1", ":ARG2", ":ARG3", ":ARG4", ":ARG5", ":name", ":aspect", ":temporal", ":modal", ":coref"}


def plain(s):
    return re.sub(r"\s+", "", s)


def test_texts():
    out = set()
    for p in glob.glob(os.path.join(MAT, "data", "input", "*.txt")):
        out |= {plain(l) for l in open(p, encoding="utf-8-sig") if l.strip()}
    return out


def labels(graph, doc_level=""):
    """The labels of an annotation, for coverage."""
    out = set()
    for rel in re.findall(r"(?<=\s)(:[A-Za-z][\w-]*)", graph):
        rel = re.sub(r"-of$", "", rel)
        if not re.match(r":(op|snt|ARG)\d", rel):
            out.add(rel)
    out |= set(re.findall(r"/ ([a-z][a-z-]*-9[12])\b", graph))
    out |= set(re.findall(r"/ ([a-z]+-(?:quantity|entity))\b", graph))
    for a, v in re.findall(r":(aspect|modal-strength|mode|polarity|refer-person|refer-number|degree)\s+([^\s()]+)", graph):
        out.add("%s %s" % (a, v))
    for _, rel, _ in umrdoc.DOC_TRIPLE.findall(doc_level):
        out.add(":" + rel)
    return out - COMMON


def training(lang):
    skip = test_texts()
    docs = []
    for p in sorted(glob.glob(os.path.join(TRAIN, DIRS[lang], "*.umr"))):
        d = umrdoc.load(p)
        if d["name"] in SKIP_DOCS:
            continue
        d["sents"] = [s for s in d["sents"] if plain(" ".join(s["words"])) not in skip and s["gold"][umrdoc.SECTIONS[0]]]
        docs.append(d)
    return docs


def tidy(graph):
    return graph.replace("\t", "    ").strip()


def show_sentence(s, number=None):
    doc = [t for t in umrdoc.DOC_TRIPLE.findall(s["gold"][umrdoc.SECTIONS[2]])]
    own = "s%d" % s["index"]
    inside = [(a, r, b) for a, r, b in doc if all(not umrdoc.VAR.match(x) or x.startswith(own) and not x[len(own)].isdigit() for x in (a, b))]
    out = ["Sentence: " + " ".join(s["words"]), "", tidy(s["gold"][umrdoc.SECTIONS[0]])]
    if inside:
        out += ["", "Document-level relations among its own nodes: " + " ".join("(%s :%s %s)" % t for t in inside)]
    return "\n".join(out)


def passage(docs):
    """The first PASSAGE sentences of the first document that has that many in a row from sentence 1, in the answer's format."""
    for d in docs:
        ss = [s for s in d["sents"] if s["index"] <= PASSAGE]
        if len(ss) < PASSAGE:
            continue
        keep = {"s%d" % s["index"] for s in ss}
        groups = {"temporal": [], "modal": [], "coref": []}
        for s in ss:
            text = s["gold"][umrdoc.SECTIONS[2]]
            for g in groups:
                m = re.search(r":%s\s*\(((?:\s*\([^()]*\))*)\s*\)" % g, text)
                for t in umrdoc.DOC_TRIPLE.findall(m.group(1)) if m else []:
                    ok = all(not umrdoc.VAR.match(x) or re.match(r"s\d+", x).group(0) in keep for x in (t[0], t[2]))
                    if ok and t not in groups[g]:
                        groups[g].append(t)
        out = ["Input:", ""] + ["%d\t%s" % (s["index"], " ".join(s["words"])) for s in ss] + ["", "Answer:", ""]
        for s in ss:
            out += ["# ::snt %d" % s["index"], "# sentence level graph:", tidy(s["gold"][umrdoc.SECTIONS[0]]), ""]
        out += ["# document level relations:", "(d / document"]
        for g, ts in groups.items():
            if ts:
                out.append("    :%s (%s)" % (g, "\n        ".join("(%s :%s %s)" % t for t in ts)))
        out[-1] += ")"
        return d["name"], "\n".join(out)
    raise SystemExit("no passage")


def fixed(pool):
    chosen, covered = [], set()
    cands = [(d, s, labels(s["gold"][umrdoc.SECTIONS[0]], s["gold"][umrdoc.SECTIONS[2]])) for d, s in pool if 6 <= len(s["words"]) <= 30]
    while len(chosen) < K and cands:
        cands.sort(key=lambda c: (-len(c[2] - covered), len(c[1]["words"])))
        d, s, ls = cands.pop(0)
        chosen.append((d, s))
        covered |= ls
    return chosen


def tokens(words, lang):
    return {w.lower() for w in words if re.search(r"\w", w)}


K1, B = 1.5, 0.75


def retrieved(pool, doc, lang):
    """K training sentences for a document by BM25: each sentence of the document is a query (its different words),
    each training sentence a candidate. A pair's score is the BM25 score divided by the most the query could get
    (the sum of its words' weights), so that long and short sentences of the document compare. The K best pairs are
    kept, with at most one example per sentence of the document and no training sentence twice."""
    bags = [[w.lower() for w in t["words"] if re.search(r"\w", w)] for _, t in pool]
    n, avg = len(bags), sum(map(len, bags)) / max(1, len(bags))
    df = {}
    for bag in bags:
        for w in set(bag):
            df[w] = df.get(w, 0) + 1
    idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}
    pairs = []
    for s in doc["sents"]:
        q = tokens(s["words"], lang)
        top = sum(idf.get(w, 0) for w in q) * (K1 + 1)
        if not top:
            continue
        for k, bag in enumerate(bags):
            score = 0.0
            for w in q & set(bag):
                f = bag.count(w)
                score += idf[w] * f * (K1 + 1) / (f + K1 * (1 - B + B * len(bag) / avg))
            if score:
                pairs.append((score / top, s["index"], k))
    pairs.sort(key=lambda p: -p[0])
    chosen, used_s, used_k = [], set(), set()
    for sim, snt, k in pairs:
        if snt in used_s or k in used_k:
            continue
        chosen.append((pool[k][0], pool[k][1], sim, snt))
        used_s.add(snt)
        used_k.add(k)
        if len(chosen) == K:
            break
    return chosen[::-1]                                  # the most similar last


def main():
    os.makedirs(os.path.join(MAT, "prepared", "fewshot"), exist_ok=True)
    report = {}
    for lang in [l for l in DIRS if any(n.split("-")[0] == l for n in CONFIG["docs"])]:
        docs = training(lang)
        pname, ptext = passage(docs)
        pool, texts = [], set()                      # a sentence text once, also when a document repeats it
        for d in docs:
            for s in d["sents"]:
                key = plain(" ".join(s["words"]))
                if (d["name"] == pname and s["index"] <= PASSAGE) or key in texts:
                    continue
                texts.add(key)
                pool.append((d["name"], s))
        tail = "\n\n### A passage with its document-level relations (%s, sentences 1-%d)\n\n%s\n" % (pname, PASSAGE, ptext)
        fx = fixed(pool)
        open(os.path.join(MAT, "prepared", "fewshot", "fixed-%s.md" % lang), "w", encoding="utf-8").write(
            "\n\n".join("### Example %d (%s, sentence %d)\n\n%s" % (k, d, s["index"], show_sentence(s)) for k, (d, s) in enumerate(fx, 1)) + tail)
        report["fixed-" + lang] = [(d, s["index"]) for d, s in fx]
        for name in CONFIG["docs"]:
            if name.split("-")[0] != lang:
                continue
            doc = umrdoc.load_blind(os.path.join(MAT, "data", "input", name + ".txt"))
            rt = retrieved(pool, doc, lang)
            open(os.path.join(MAT, "prepared", "fewshot", "retr-%s.md" % name), "w", encoding="utf-8").write(
                "\n\n".join("### Example %d (%s, sentence %d)\n\n%s" % (k, d, s["index"], show_sentence(s)) for k, (d, s, _, _) in enumerate(rt, 1)) + tail)
            report["retr-" + name] = [(d, s["index"], round(sim, 2), snt) for d, s, sim, snt in rt]
        report["pool-" + lang] = len(pool)
    json.dump(report, open(os.path.join(MAT, "prepared", "prepare.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, v in report.items():
        print(k, json.dumps(v, ensure_ascii=False)[:300])


if __name__ == "__main__":
    main()
