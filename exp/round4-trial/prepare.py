"""Build the per-language and per-document resources of the trial (resources/fewshot, resources/oracle).

    python3 prepare.py

Gold examples come from the clean training data only (review-round2/resources/training/training-clean),
without english_umr-0001 and -0003 (the texts of the test files en-0006 and en-0008) and without any sentence
whose text is a test sentence.

- fewshot/fixed-<lang>.md: K sentences chosen greedily to cover as many different labels as possible.
- fewshot/retr-<doc>.md: the K training sentences that share most words with a sentence of the document.
- both end with the same passage of PASSAGE consecutive sentences with its document-level relations.
- oracle/<doc>.md: the sections of the full guidelines that the labels of the document's gold call for, by the
  hand-written table ROUTES (label -> section numbers).
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R2 = os.path.join(EXP, "review-round2")
R3 = os.path.join(EXP, "round3")
os.environ.setdefault("SP_RESOURCES", os.path.join(R2, "resources"))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(R2, "lib"))
import umrdoc  # noqa: E402
from tools import search  # noqa: E402

CONFIG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
K, PASSAGE = 10, 5
TRAIN = os.path.join(R2, "resources", "training", "training-clean")
SKIP_DOCS = {"english_umr-0001", "english_umr-0003"}
DIRS = {"zh": "chinese", "en": "english"}
COMMON = {":ARG0", ":ARG1", ":ARG2", ":ARG3", ":ARG4", ":ARG5", ":name", ":aspect", ":temporal", ":modal", ":coref"}


def plain(s):
    return re.sub(r"\s+", "", s)


def test_texts():
    out = set()
    for p in glob.glob(os.path.join(R3, "data", "input", "*.txt")) + glob.glob(os.path.join(EXP, ".cache", "umr22", "test-blind", "*.txt")):
        if os.path.basename(p).startswith(("zh-0003", "zh-0011", "zh-0016", "zh-0018")):
            continue                       # round 3's copies of training documents
        out |= {plain(l) for l in open(p, encoding="utf-8-sig") if l.strip()}
    return out


def labels(graph, doc_level=""):
    """The labels of an annotation, for coverage and for the oracle."""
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


def retrieved(pool, doc, lang):
    best = {}
    for s in doc["sents"]:
        a = tokens(s["words"], lang)
        for k, (d, t) in enumerate(pool):
            b = tokens(t["words"], lang)
            sim = len(a & b) / max(1, len(a | b))
            if sim > best.get(k, (0,))[0]:
                best[k] = (sim, s["index"])
    top = sorted(best.items(), key=lambda x: -x[1][0])[:K]
    return [(pool[k][0], pool[k][1], sim, snt) for k, (sim, snt) in reversed(top)]      # the most similar last


# Which sections of the full guidelines a label of the gold calls for: (test on the label, section numbers).
# A section number names the passage(s) whose heading starts with "Part <number>." (all parts of a long section).
ALWAYS = ["3-1-1", "3-3-1", "4-1-1", "4-2", "4-2-1-1", "4-2-1-2", "4-2-2-1", "4-3", "4-3-1", "4-3-1-1", "4-3-1-6"]
ROUTES = [
    (r"^aspect state$", ["3-3-1-3", "3-1-1-3"]), (r"^aspect habitual$", ["3-3-1-2"]), (r"^aspect activity$", ["3-3-1-4"]),
    (r"^aspect (endeavor|performance)$", ["3-3-1-5"]), (r"^aspect process$", ["3-3-1-1", "3-1-1-2"]),
    (r"^(have|belong|exist|identity)-[a-z-]*9[12]$|^(have|belong|exist|identity)-91$", ["3-2-1-1-1", "3-1-3-6"]),
    (r"^named-entity$", ["3-1-2", "3-2-2-4"]),
    (r"^:quote$", ["4-3-1-3"]), (r"^:purpose$", ["4-3-1-4"]), (r"^:(condition|concessive-condition)$", ["4-3-1-5"]),
    (r"^:(neutral|partial)-(affirmative|negative)$|^:unspecified$", ["4-3-1-2", "4-3-1-1-1", "4-3-1-1-3"]),
    (r"^:full-negative$|^polarity", ["3-3-3", "4-3-1-1-1"]),
    (r"^:same-event$", ["4-1-2"]), (r"^:(contained|contains|overlap)$", ["4-2-2-2"]), (r"^:(before|after)$", ["4-2-2-1-1"]),
    (r"^:(mod|possessor|part|topic|medium|group|material|age)$", ["3-2-2-2"]),
    (r"^:(temporal|place|duration|frequency|direction|path|goal|source|start)$", ["3-2-2-3"]),
    (r"^date-entity$|^:(year|month|day|weekday|dayperiod|season|decade|century|era|time)$", ["3-2-2-1"]),
    (r"^:(quant|unit|ord|range|scale|value)$|-quantity$|^(ordinal|percentage|rate)-entity$", ["3-2-2-5", "3-3-4"]),
    (r"^:(example|polite|li|other-role)$", ["3-2-2-6"]),
    (r"^mode ", ["3-3-2"]), (r"^refer-", ["3-3-5"]), (r"^:?degree", ["3-3-6"]),
    (r"^inverse-role$", ["3-2-1-3"]),
]
DISCOURSE = r"^(contrast-91|but-91|unexpected-co-occurrence-91|correlate-91|have-condition-91|have-concession-91|:concession|:cause|:reason|:manner|:apprehensive|:pure-addition|:substitute|:subtraction)$"


def oracle(name):
    """The sections of the full guidelines that the labels of the document's gold call for (ROUTES), in the
    guidelines' order. Of the long section on discourse relations, only the passages that name a label of the gold."""
    gold = umrdoc.load(os.path.join(R3, "data", "gold", name + ".umr"))
    ls = set()
    for s in gold["sents"]:
        g = s["gold"][umrdoc.SECTIONS[0]]
        ls |= labels(g, s["gold"][umrdoc.SECTIONS[2]])
        if ":name" in g:
            ls.add("named-entity")
        if re.search(r":ARG\d-of", g):
            ls.add("inverse-role")
    want = {n: ["(every document)"] for n in ALWAYS}
    for lab in sorted(ls):
        for pat, nums in ROUTES:
            if re.search(pat, lab):
                for n in nums:
                    want.setdefault(n, []).append(lab)
    chosen = []
    for head, text, low in search._guideline_sections():
        last = head.split(" > ")[-1]
        m = re.match(r"Part ([\d-]+)\.", last)
        if head.startswith("Conventions"):
            chosen.append((head, text, ["(every document)"]))
        elif m and m.group(1) in want:
            chosen.append((head, text, want[m.group(1)]))
        elif m and m.group(1) == "3-1-6":
            hit = sorted(l for l in ls if re.search(DISCOURSE, l) and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(l), text))
            if hit:
                chosen.append((head, text, hit))
    body = "\n\n".join("### %s\n\n%s" % (h, x) for h, x, _ in chosen)
    return body, {"labels": sorted(ls), "passages": [(h.split(" > ")[-1], l) for h, _, l in chosen], "chars": len(body)}


def main():
    os.makedirs(os.path.join(HERE, "resources", "fewshot"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "resources", "oracle"), exist_ok=True)
    report = {}
    for lang in ("zh", "en"):
        docs = training(lang)
        pname, ptext = passage(docs)
        pool = [(d["name"], s) for d in docs for s in d["sents"] if not (d["name"] == pname and s["index"] <= PASSAGE)]
        tail = "\n\n### A passage with its document-level relations (%s, sentences 1-%d)\n\n%s\n" % (pname, PASSAGE, ptext)
        fx = fixed(pool)
        open(os.path.join(HERE, "resources", "fewshot", "fixed-%s.md" % lang), "w", encoding="utf-8").write(
            "\n\n".join("### Example %d (%s, sentence %d)\n\n%s" % (k, d, s["index"], show_sentence(s)) for k, (d, s) in enumerate(fx, 1)) + tail)
        report["fixed-" + lang] = [(d, s["index"]) for d, s in fx]
        for name in CONFIG["docs"]:
            if not name.startswith(lang):
                continue
            doc = umrdoc.load_blind(os.path.join(R3, "data", "input", name + ".txt"))
            rt = retrieved(pool, doc, lang)
            open(os.path.join(HERE, "resources", "fewshot", "retr-%s.md" % name), "w", encoding="utf-8").write(
                "\n\n".join("### Example %d (%s, sentence %d)\n\n%s" % (k, d, s["index"], show_sentence(s)) for k, (d, s, _, _) in enumerate(rt, 1)) + tail)
            report["retr-" + name] = [(d, s["index"], round(sim, 2), snt) for d, s, sim, snt in rt]
            body, info = oracle(name)
            open(os.path.join(HERE, "resources", "oracle", name + ".md"), "w", encoding="utf-8").write(body + "\n")
            report["oracle-" + name] = info
        report["pool-" + lang] = len(pool)
    json.dump(report, open(os.path.join(HERE, "resources", "prepare.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, v in report.items():
        print(k, json.dumps(v, ensure_ascii=False)[:300])


if __name__ == "__main__":
    main()
