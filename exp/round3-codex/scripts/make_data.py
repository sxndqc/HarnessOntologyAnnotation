"""Build data/ for round 3: the document list, the blind inputs, the training chunks and their gold.

    python3 scripts/make_data.py

Only the shared task's test set and its *clean* training data are used (resources/training/training-clean,
which leaves out english_umr-0001 and english_umr-0003: they are the same texts as the test files en-0006
and en-0008). Writes:

  data/docs.json        every document a run can annotate:
                          kind "test"   the 30 test files (gold: data/gold_st22, the UMR 2.2 test-gold);
                                        "aggregate": false for en-0008 (its text is in the full guidelines)
                          kind "chunk"  five-sentence pieces of the clean training documents of zh and en,
                                        renumbered 1-5 (gold: data/gold_chunks), split "train" or "dev"
  data/input/<doc>.txt  the blind input, one sentence per line (test files: copied from review-round2)
  data/gold_chunks/     the gold of every chunk: its sentence graphs and the document-level relations whose
                        ends are all inside the chunk, variables renumbered (s16p -> s1p)
  data/splits.json      which training documents give train and dev chunks

Run it again after changing the split; it rewrites everything it makes.
"""
import json
import os
import re
import shutil
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R2 = os.path.join(os.path.dirname(PKG), "review-round2")
sys.path.insert(0, os.path.join(PKG, "lib"))
import umrdoc  # noqa: E402

CHUNK = 5
TRAIN = os.path.join(PKG, "resources", "training", "training-clean")
# Which clean training documents give the chunks the reflection learns from (train) and the chunks it is
# checked on (dev). Chinese: the four last documents are dev. English: english_umr-0004 is the only long clean
# document left; its last 41 sentences are dev.
SPLITS = {
    "zh": {"train": ["chinese_umr-%04d" % i for i in range(1, 17)],
           "dev": ["chinese_umr-%04d" % i for i in range(17, 21)]},
    "en": {"train": ["english_umr-0002", "english_umr-0004:1-100"],
           "dev": ["english_umr-0004:101-141"]},
}
DIRS = {"zh": "chinese", "en": "english"}
EXCLUDED = {"english_umr-0001": "same text as the test file en-0006",
            "english_umr-0003": "same text as the test file en-0008"}


def renumber(text, old2new):
    def f(m):
        n = int(m.group(1))
        return "s%d" % old2new[n] if n in old2new else m.group(0)
    return re.sub(r"\bs(\d+)(?=[a-z])", f, text)


def chunks_of(lang, spec):
    """[(chunk id, [sentences])] of 'doc' or 'doc:first-last' (sentence numbers of the file)."""
    name, _, rng = spec.partition(":")
    doc = umrdoc.load(os.path.join(TRAIN, DIRS[lang], name + ".umr"))
    sents = doc["sents"]
    if rng:
        a, b = (int(x) for x in rng.split("-"))
        sents = [s for s in sents if a <= s["index"] <= b]
    sents = [s for s in sents if s["words"]]
    out = []
    for k in range(0, len(sents), CHUNK):
        part = sents[k:k + CHUNK]
        if len(part) < 2 and out:           # a last piece of one sentence joins the one before
            out[-1][2].extend(part)
            continue
        cid = "%s-%s-c%02d" % (lang, name.split("_umr-")[1], part[0]["index"])
        out.append((cid, name, part))
    return out


def chunk_gold(part):
    old2new = {s["index"]: k for k, s in enumerate(part, 1)}
    items, lines = [], []
    for s in part:
        k = old2new[s["index"]]
        graph, align, _ = umrdoc.sentence_sections(s["index"], s["gold"][umrdoc.SECTIONS[0]],
                                                   s["gold"][umrdoc.SECTIONS[1]], strict=False)
        keep = []
        for t in umrdoc.read_doc(s["gold"][umrdoc.SECTIONS[2]]):
            ends = [x for x in (t[1], t[3]) if umrdoc.VAR.match(x)]
            if all(int(umrdoc.VAR.match(x).group(1)) in old2new for x in ends):
                keep.append(t)
        docrel = umrdoc.render_doc(s["index"], keep)
        head = re.sub(r"(#\s*::\s*snt)\d+", lambda m: m.group(1) + str(k), s["head"])
        items.append((head, {umrdoc.SECTIONS[0]: renumber(graph, old2new),
                             umrdoc.SECTIONS[1]: renumber(align, old2new),
                             umrdoc.SECTIONS[2]: renumber(docrel, old2new)}))
        lines.append(" ".join(s["words"]))
    return umrdoc.render(items), lines


def main():
    r2docs = json.load(open(os.path.join(R2, "data", "docs.json"), encoding="utf-8"))["docs"]
    os.makedirs(os.path.join(PKG, "data", "input"), exist_ok=True)
    gdir = os.path.join(PKG, "data", "gold_chunks")
    if os.path.isdir(gdir):
        shutil.rmtree(gdir)
    os.makedirs(gdir)
    docs = []
    for d in r2docs:
        if not d.get("test"):
            continue
        shutil.copy(os.path.join(R2, "data", "input", d["doc"] + ".txt"), os.path.join(PKG, "data", "input"))
        e = {"doc": d["doc"], "kind": "test", "lang": d["lang"], "sents": d["sents"], "tokens": d["tokens"],
             "test": True, "gold": d["gold"], "gold_file": "data/gold_st22/%s.umr" % d["doc"], "aggregate": True}
        if d["doc"] == "en-0008":
            e["aggregate"] = False
            e["why_not_aggregated"] = ("its sentences are in the full guidelines (7 of 9 verbatim) and in the clean "
                                       "training file english_umr-0003; scored and reported apart")
        if d["doc"] in ("en-0000", "cs-0000", "it-0000"):
            e["note"] = "PUD: 100 unrelated sentences, no document-level gold (AnCast++ comprehensive = sentence level)"
        docs.append(e)
    n_chunks = {}
    for lang, sp in SPLITS.items():
        for split in ("train", "dev"):
            for spec in sp[split]:
                for cid, source, part in chunks_of(lang, spec):
                    umr, lines = chunk_gold(part)
                    with open(os.path.join(gdir, cid + ".umr"), "w", encoding="utf-8") as f:
                        f.write(umr)
                    with open(os.path.join(PKG, "data", "input", cid + ".txt"), "w", encoding="utf-8") as f:
                        f.write("\n".join(lines) + "\n")
                    docs.append({"doc": cid, "kind": "chunk", "lang": lang, "split": split, "source": source,
                                 "source_sentences": [s["index"] for s in part], "sents": len(part),
                                 "tokens": sum(len(s["words"]) for s in part), "test": False,
                                 "gold": source, "gold_file": "data/gold_chunks/%s.umr" % cid})
                    n_chunks[(lang, split)] = n_chunks.get((lang, split), 0) + 1
    meta = {"_comment": "Made by scripts/make_data.py. kind test: the shared task's 30 test files (gold: UMR 2.2 "
                        "test-gold). kind chunk: five-sentence pieces of the clean training data (zh, en), for "
                        "the reflection experiments; 'gold' names the training file that search_annotations "
                        "leaves out while the chunk is annotated. 'aggregate': false = not in the language's "
                        "summed or averaged scores.",
            "excluded_training_files": EXCLUDED, "docs": docs}
    with open(os.path.join(PKG, "data", "docs.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    with open(os.path.join(PKG, "data", "splits.json"), "w", encoding="utf-8") as f:
        json.dump({"chunk_sentences": CHUNK, "splits": SPLITS, "excluded": EXCLUDED,
                   "chunks": {"%s/%s" % k: v for k, v in sorted(n_chunks.items())}}, f, ensure_ascii=False, indent=1)
    print("test files:", sum(1 for d in docs if d["kind"] == "test"))
    for k, v in sorted(n_chunks.items()):
        print("chunks %s %s: %d (%d sentences)" % (k[0], k[1], v, sum(d["sents"] for d in docs if d["kind"] == "chunk"
                                                                     and d["lang"] == k[0] and d["split"] == k[1])))


if __name__ == "__main__":
    main()
