"""search_annotations and search_guidelines (copied from ai-native-annotator.github.io data/skillparse/web_tools/search.py;
here plain Python: files read from disk, the sentences to leave out set with set_skip).

    search_annotations(language, keywords)  gold UMR annotations of whole sentences that contain the
                                            keywords
    search_guidelines(keywords)             the sections of the UMR guidelines that contain them

The guidelines are the web repo's data/skillparse/resources/guidelines/umr_guidelines.md ($SP_RESOURCES, by
default the sibling checkout). The gold is the shared task's training data (UMR 2.2 training-clean only;
the dirty part is not used; $UMR22, by default exp/.cache/umr22), or with GOLD_SOURCE=web the web repo's gold.json.

The test documents (set_skip: their names, and the texts of the document being annotated, since
english_umr-0005 and -0007 are one text) are never returned: their answers must not leak.
"""
import json
import os
import re

MAX_RESULTS = 10
MAX_TEXT = 6000                 # characters of one returned annotation or section
CHUNK = 3000                    # a guideline section longer than this is returned in passages
LANGS = {"zh": "zh", "chinese": "zh", "中文": "zh", "汉语": "zh", "en": "en", "english": "en", "英文": "en", "英语": "en",
         "uz": "uz", "uzbek": "uz", "o'zbek": "uz", "oʻzbek": "uz", "o'zbekcha": "uz",
         "arp": "arp", "arapaho": "arp", "nv": "nv", "navajo": "nv", "la": "la", "latin": "la",
         "cs": "cs", "czech": "cs", "it": "it", "italian": "it"}
GOLD = ("zh", "en", "arp", "nv", "la", "cs")    # the languages there is training data for (not Italian)
_cache = {}
_skip = {"docs": set(), "texts": set()}


def set_skip(docs=(), texts=()):
    """Gold sentences search_annotations never returns: every sentence of these documents and these
    sentence texts (spaces ignored)."""
    _skip["docs"] = set(docs)
    _skip["texts"] = {_plain(t) for t in texts}


def search_annotations(language: str, keywords: list[str], max_results: int = 3) -> dict:
    """Find how a case is annotated: gold UMR annotations of whole sentences.

    language: "zh" (Chinese) or "en" (English).
    keywords: words or pieces to look for, matched anywhere in a sentence or its annotation:
    words of the text (e.g. "发生", "wanted to"), concepts ("have-org-role-91", "identity-91"),
    roles (":ARG1-of", ":manner"), attribute values (":aspect state"). Sentences with more of the
    keywords come first.
    max_results: how many gold sentences to return (at most 10).

    Returns {"gold": [{"doc", "sentence_number", "sentence", "annotation"}], where annotation is
    the sentence's whole annotation (words, sentence-level graph, alignment, document-level
    annotation); "found": how many gold sentences matched in all}.
    """
    lang = _lang(language)
    if lang is None:
        return {"gold": [], "error": f"language must be zh, en, cs, it, la, arp or nv, not {language!r}"}
    if lang not in GOLD:
        return {"gold": [], "found": 0, "note": f"there is no gold data for {language!r}"}
    words = _keywords(keywords)
    if not words:
        return {"gold": [], "error": "give at least one keyword"}
    n = _count(max_results, 3)
    skip = _skip["texts"]
    gold, left_out = [], 0
    for rec, low in _gold(lang, words):
        hits = _hits(low, words, lowered=True)
        if not hits[0]:
            continue
        if rec["doc"] in _skip["docs"] or _plain(rec["text"]) in skip:
            left_out += 1
            continue
        gold.append((hits, len(rec["annotation"]), rec))
    gold.sort(key=lambda x: (-x[0][0], -x[0][1], x[1]))
    out = {
        "gold": [{"doc": r["doc"], "sentence_number": r["snt"], "sentence": r["text"],
                  "annotation": _clip(r["annotation"])} for _, _, r in gold[:n]],
        "found": len(gold),
    }
    if left_out:
        out["left_out"] = f"{left_out} matching sentences of the test documents are not shown"
    return out


def search_guidelines(keywords: list[str], max_results: int = 3) -> dict:
    """Look a rule up in the UMR guidelines (umr4nlp/umr-guidelines, guidelines.md).

    keywords: terms to look for, e.g. "aspect", "modal strength", "have-rel-role-92", ":quant",
    "reentrancy". Passages with more of the keywords come first, then those whose heading has
    them, then those that mention them most.
    max_results: how many passages to return (at most 10).

    Returns {"sections": [{"heading": the passage's place in the guidelines ("Part 3. ... > Part
    3-3-1. Aspect"), "text": the passage (a section, or a part of a long one)}], "found": how
    many passages matched}.
    """
    words = _keywords(keywords)
    if not words:
        return {"sections": [], "error": "give at least one keyword"}
    n = _count(max_results, 3)
    found = []
    for path, text in _guideline_sections():
        hits = _hits(path + "\n" + text, words)
        if hits[0]:
            in_head = _hits(path, words)[0]
            found.append(((hits[0], in_head, hits[1] * 1000 // max(1, len(text))), len(text), path, text))
    found.sort(key=lambda x: (-x[0][0], -x[0][1], -x[0][2], x[1]))
    return {"sections": [{"heading": p, "text": _clip(t)} for _, _, p, t in found[:n]], "found": len(found)}


# ------------------------------------------------------------------ helpers

def _lang(language):
    return LANGS.get(str(language or "").strip().lower())


def _keywords(keywords):
    if isinstance(keywords, str):
        keywords = re.split(r"[,，;；\s]+", keywords)
    return [k.strip().lower() for k in (keywords or []) if isinstance(k, str) and k.strip()]


def _count(n, default):
    try:
        return max(1, min(MAX_RESULTS, int(n)))
    except (TypeError, ValueError):
        return default


def _hits(text, words, lowered=False):
    """(how many of the keywords occur, how many times in all)."""
    low = text if lowered else text.lower()
    counts = [low.count(w) for w in words]
    return sum(1 for c in counts if c), sum(counts)


def _plain(text):
    return re.sub(r"\s+", "", str(text))


def _clip(text):
    return text if len(text) <= MAX_TEXT else text[:MAX_TEXT] + "\n… (%d more characters)" % (len(text) - MAX_TEXT)


def _resources():
    """The web repo's resources folder: $SP_RESOURCES, else the sibling checkout of
    ai-native-annotator/ai-native-annotator.github.io next to this repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("SP_RESOURCES") or os.path.normpath(os.path.join(
        here, "..", "..", "..", "ai-native-annotator.github.io", "data", "skillparse", "resources"))


def _read(rel):
    """A resource file's text, from the web repo's data/skillparse/resources/ (see _resources)."""
    if rel in _cache:
        return _cache[rel]
    path = os.path.join(_resources(), rel)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    _cache[rel] = text
    return text


GOLD_DIRS = {"zh": "chinese", "en": "english", "arp": "arapaho", "nv": "navajo", "la": "latin", "cs": "czech"}


def _umr22():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.environ.get("UMR22", os.path.join(here, "..", ".cache", "umr22"))


def _gold(lang, words=()):
    """(record, its sentence and annotation in lower case) of every training sentence that can match.

    The gold is the training data of the DMR 2026 UMR parsing shared task (UMR 2.2 training-clean only;
    the dirty part is not used; read from $UMR22), as the shared task allowed; with GOLD_SOURCE=web it is the web
    repo's gold/<lang>/gold.json instead.

    The sentences of a language are kept in one file, $UMR22/.records-<lang>.jsonl, a record per line,
    made at the first call and again when the folder's files change. It is read line by line, and a
    line is parsed only when it holds one of the keywords: Czech has 160,000 sentences, too many to
    load at every call."""
    if os.environ.get("GOLD_SOURCE") == "web":
        key = "gold:" + lang
        if key not in _cache:
            _cache[key] = [(r, (r["text"] + "\n" + r["annotation"]).lower())
                           for r in json.loads(_read("gold/%s/gold.json" % lang))]
        yield from _cache[key]
        return
    files = []
    for part in ("training-clean",):   # clean only: the dirty part is not used
        folder = os.path.join(_umr22(), part, GOLD_DIRS[lang])
        files += [os.path.join(folder, name) for name in sorted(os.listdir(folder))
                  if name.endswith(".umr")] if os.path.isdir(folder) else []
    stamp = "%d:%d" % (len(files), sum(os.path.getsize(f) for f in files))
    store = os.path.join(_umr22(), ".records-%s.jsonl" % lang)
    try:
        with open(store, encoding="utf-8") as f:
            ok = f.readline().strip() == stamp
    except OSError:
        ok = False
    if not ok:
        tmp = "%s.%d.tmp" % (store, os.getpid())
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(stamp + "\n")
            for path in files:
                for r in _umr_records(path, os.path.basename(path)[:-4]):
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
        os.replace(tmp, store)
    # a keyword with a character JSON writes differently cannot be looked for in the raw line
    quick = [w for w in words if not re.search(r'["\\\n\t]', w)]
    with open(store, encoding="utf-8") as f:
        f.readline()
        for line in f:
            if quick and len(quick) == len(words):
                low = line.lower()
                if not any(w in low for w in quick):
                    continue
            r = json.loads(line)
            yield r, (r["text"] + "\n" + r["annotation"]).lower()


def _umr_records(path, doc):
    """{doc, snt, text, annotation} of every sentence block of a .umr file."""
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    out = []
    for block in re.split(r"^#{20,}\s*$", text, flags=re.M):
        m = re.search(r"#\s*::\s*snt(\d+)", block)
        words = re.search(r"^Words:\s*(.*)$", block, re.M)
        if not m or not words:
            continue
        out.append({"doc": doc, "snt": int(m.group(1)), "text": " ".join(words.group(1).split()),
                    "annotation": block.strip()})
    return out


def _guideline_sections():
    key = "guidelines"
    if key not in _cache:
        text = _read("guidelines/umr_guidelines.md")
        sections, path, body = [], [], []
        title = ""

        def close():
            # a long section is cut at paragraphs into passages of about CHUNK characters
            text = "\n".join(body).strip()
            if not text:
                return
            head = " > ".join(path) or title
            parts, cur = [], ""
            for para in re.split(r"\n\s*\n", text):
                if cur and len(cur) + len(para) > CHUNK:
                    parts.append(cur)
                    cur = ""
                cur = cur + "\n\n" + para if cur else para
            if cur:
                parts.append(cur)
            for k, part in enumerate(parts):
                sections.append((head + (" (%d/%d)" % (k + 1, len(parts)) if len(parts) > 1 else ""), part))
        for line in text.split("\n"):
            # up to three spaces before the #s, as in Markdown: 13 headings of the guidelines are indented
            # (Part 3-1-2 Named entities, 3-2-1 Participant roles, 3-2-2-x, Part 5, Part 6, ...); review-round2's
            # copy of this tool did not see them, so their text was filed under the heading before
            m = re.match(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if m:
                close()
                level = len(m.group(1))
                path = path[:level - 1] + [m.group(2)]
                body = [line]
            else:
                body.append(line)
        close()
        _cache[key] = sections
    return _cache[key]
