"""Reflection: the model writes notes from practice on training passages with their gold, and the notes are then
given to it (after the specification) when it annotates the test documents.

    python3 reflect.py --materials full --build                       the practice documents (materials/<name>/reflection)
    python3 reflect.py --exp full-sonnet --method diff --style free    learn the notes of one variant
    python3 reflect.py --exp full-sonnet --show diff free              print one reflection prompt and stop

The practice material is whole documents of the clean training data, in stages (STAGES): the first stage has
about 50 sentences, the second adds about 50 (100 in all), the third about 100 (200), the last the rest (all 527
Chinese sentences). The notes of a stage start from the notes of the stage before it, and the notes at the end of
every stage are kept (n050, n100, n200, n527), so the test documents can be annotated with each of them.

Three methods, the same documents for all:

- gepa   the model annotates documents with its current notes and sees its annotation next to the gold; the notes
         are evolved by DSPy's GEPA (candidates, minibatches, Pareto selection), one GEPA run per stage, started from
         the notes of the stage before, with as many annotations as the other methods' passes (see GEPA_CALLS).
- diff   in every stage ROUNDS passes over its documents: the model annotates a document with its current notes, a
         script lists every difference from the gold, and the model rewrites its notes from that list.
- read   the same passes, but the model never annotates: it reads the document with its gold and rewrites its notes.

Two styles of notes for each: free (specific mistakes or general rules, as the model sees fit) and induce
(nothing copied from the passages, only general rules). The notes are a list of bullet points; no length is
set, the prompt only says that notes are read in full before every annotation and that too long ones may be hard
to follow. Every reflection call has the guideline search tool (with the search guide when --guide is given).

Output, in experiments/<name>/reflection/<method>-<style>/: n050/notes.md ... n527/notes.md (the notes at the end of
every stage), steps/ (the notes after every reflection, the prompts, the annotations and their scores), log.jsonl.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import umrdoc  # noqa: E402

ROUNDS = 2
# whole documents, chosen so that the sentences add up to about 50, 100, 200 and to all of them
STAGES = {"zh": [("n050", ["0008", "0009", "0010", "0012", "0013"]),                      # 10+10+12+8+13 = 53
                 ("n100", ["0014", "0015", "0016"]),                                      # +13+18+15 = 99
                 ("n200", ["0017", "0018", "0011", "0003"]),                              # +16+29+25+31 = 200
                 ("n527", ["0005", "0006", "0001", "0004", "0002", "0007"])]}             # +40+35+51+59+60+82 = 527
FILES = {"zh": "chinese/chinese_umr-%s.umr"}
GEPA_CALLS, GEPA_BATCH = 3, 3      # annotations of a GEPA run: GEPA_CALLS x the documents of the stage (one to score the
                                   # starting notes on all of them, two passes' worth to improve them)
PID = r"\b([a-z]+-t\d{4})\b"
STYLES = {
    "free": "Write whatever will help you most: a specific mistake you made (with the word or construction it was "
            "about) or a general rule, as you judge best.",
    "induce": "Do not copy anything from the practice documents into the notes: no sentence, no word of them, no "
              "piece of their annotation. Every bullet must be a general rule that would hold for other documents.",
}
NO_NOTES = "(no notes yet)"


def read(*parts):
    return open(os.path.join(*parts), encoding="utf-8").read().strip()


# ------------------------------------------------------------------ the practice documents (material, shared by all models)

def build(mat):
    """The documents of STAGES as blind input and as gold, and stages.json."""
    train = os.path.join(HERE, "resources", "training", "training-clean")
    out = os.path.join(mat, "reflection")
    os.makedirs(os.path.join(out, "input"), exist_ok=True)
    os.makedirs(os.path.join(out, "gold"), exist_ok=True)
    stages, total = [], 0
    for lang, plan in STAGES.items():
        for label, names in plan:
            docs = []
            for n in names:
                pid = "%s-t%s" % (lang, n)
                text = open(os.path.join(train, FILES[lang] % n), encoding="utf-8-sig").read()
                blocks = [b for b in re.split(r"^#{20,}\s*$", text, flags=re.M) if re.search(r"^Words:", b, re.M)]
                open(os.path.join(out, "gold", pid + ".umr"), "w", encoding="utf-8").write(text)
                open(os.path.join(out, "input", pid + ".txt"), "w", encoding="utf-8").write(
                    "\n".join(" ".join(re.search(r"^Words:[ \t]*(.*)$", b, re.M).group(1).split()) for b in blocks) + "\n")
                docs.append({"doc": pid, "sentences": len(blocks)})
                total += len(blocks)
            stages.append({"stage": label, "lang": lang, "docs": docs, "sentences_so_far": total})
    json.dump(stages, open(os.path.join(out, "stages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for s in stages:
        print(s["stage"], s["sentences_so_far"], [d["doc"] for d in s["docs"]])


def stages(mat):
    return [(s["stage"], [d["doc"] for d in s["docs"]]) for s in
            json.load(open(os.path.join(mat, "reflection", "stages.json"), encoding="utf-8"))]


def gold_text(mat, pid):
    """The gold of a passage in the form the model writes its own answers in."""
    doc = umrdoc.load(os.path.join(mat, "reflection", "gold", pid + ".umr"))
    out, triples = [], {"temporal": [], "modal": [], "coref": []}
    for s in doc["sents"]:
        out += ["# ::snt %d" % s["index"], "# sentence level graph:", s["gold"][umrdoc.SECTIONS[0]].replace("\t", "    ").strip(), ""]
        text = s["gold"][umrdoc.SECTIONS[2]]
        for g in triples:
            m = re.search(r":%s\s*\(((?:\s*\([^()]*\))*)\s*\)" % g, text)
            if m:
                triples[g] += ["(%s :%s %s)" % t for t in umrdoc.DOC_TRIPLE.findall(m.group(1))]
    out += ["# document level relations:", "(d / document"]
    for g, ts in triples.items():
        if ts:
            out.append("    :%s (%s)" % (g, "\n        ".join(ts)))
    out[-1] += ")"
    return "\n".join(out)


# ------------------------------------------------------------------ annotate a passage with the notes, and score it

class Runner:
    """What needs the experiment's settings: annotating with notes, scoring, the reflection call."""

    def __init__(self, exp, variant, guide, system="p1"):
        import run                                   # reads --exp from the command line, as this script does
        import scoring
        self.run, self.scoring = run, scoring
        self.exp, self.mat = exp, expdir.materials(exp)
        self.config = expdir.config(exp)
        self.dir = os.path.join(exp, "reflection", variant)
        self.guide, self.system = guide, system
        os.makedirs(os.path.join(self.dir, "steps"), exist_ok=True)
        self.spec = read(HERE, "resources", "umr_specification.md")

    def log(self, **kw):
        with open(os.path.join(self.dir, "log.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.strftime("%F %T"), **kw}, ensure_ascii=False) + "\n")

    def stopped(self):
        return os.path.exists(os.path.join(self.exp, "logs", "STOPPED"))

    def claude(self, prompt, tools=(), log=None, model=None, effort=None):
        """One call of the claude CLI; waits through short rate limits. -> (text, meta)"""
        for attempt in range(80):
            if self.stopped():
                raise SystemExit("logs/STOPPED: the usage limit was reached")
            text, meta = self.run.call(prompt, list(tools), log or os.devnull, os.devnull, 3600, self.system, model=model, effort=effort)
            if text is not None and text.strip():
                return text, meta
            self.log(event="call failed", error=str(meta.get("error"))[:200])
            limited = any(w in str(meta.get("error")).lower() for w in ("limit", "overloaded", "rate", "429", "529"))
            if not limited and attempt >= 2:
                raise RuntimeError("no answer: %s" % meta.get("error"))
            time.sleep(600 if limited else 30)
        raise RuntimeError("no answer after waiting")

    def annotate(self, pid, notes, tag, tools=()):
        """The model's annotation of a passage with these notes -> (answer text, comp score 0-100, pred path)."""
        doc = umrdoc.load_blind(os.path.join(self.mat, "reflection", "input", pid + ".txt"))
        prompt = self.run.task({"name": "practice", "guideline": "spec", "extra": "notes", "tools": list(tools)}, doc, notes=notes)
        for attempt in range(3):                      # as run.py does on the test documents: a bad answer is asked for again
            text, meta = self.claude(prompt, tools=tools, log=os.path.join(self.dir, "steps", "%s.%s.calls.jsonl" % (tag, pid)) if tools else None)
            problem = self.run.check(doc, text)[0]
            if problem is None:
                break
            self.log(event="bad answer", tag=tag, passage=pid, attempt=attempt + 1, problem=str(problem)[:200])
        umr, report = umrdoc.parse_answer(doc, text)
        pred = os.path.join(self.dir, "steps", "%s.%s.umr" % (tag, pid))
        open(pred, "w", encoding="utf-8").write(umr)
        open(pred[:-4] + ".raw.txt", "w", encoding="utf-8").write(text)
        try:
            score = self.scoring.ancast(pred, os.path.join(self.mat, "reflection", "gold", pid + ".umr"))["doc"].get("comp") or 0.0
        except Exception as e:
            score = 0.0
            self.log(event="score failed", passage=pid, error=str(e)[:200])
        self.log(event="annotate", tag=tag, passage=pid, score=score, minutes=round(meta["seconds"] / 60, 1),
                 out_tokens=meta["usage"]["output_tokens"], cost=meta.get("list_cost_usd"))
        return text, score, pred

    def reflect(self, method, style, notes, items, tag):
        """Rewrite the notes from the practice material. items: [{"passage", "answer"?, "pred"?}] -> new notes"""
        prompt = reflection_prompt(self, method, style, notes, items)
        open(os.path.join(self.dir, "steps", tag + ".prompt.md"), "w", encoding="utf-8").write(prompt)
        calls = os.path.join(self.dir, "steps", tag + ".calls.jsonl")
        text, meta = self.claude(prompt, tools=["search_guidelines"], log=calls)
        new = clean_notes(text)
        if not new:
            self.log(event="reflection without notes", tag=tag)
            new = notes
        open(os.path.join(self.dir, "steps", tag + ".notes.md"), "w", encoding="utf-8").write(new + "\n")
        lookups = sum(1 for _ in open(calls, encoding="utf-8")) if os.path.exists(calls) else 0
        self.log(event="reflect", tag=tag, passages=[i["passage"] for i in items], bullets=bullets(new), chars=len(new),
                 lookups=lookups, minutes=round(meta["seconds"] / 60, 1), out_tokens=meta["usage"]["output_tokens"],
                 cost=meta.get("list_cost_usd"))
        return new


def clean_notes(text):
    """The bullet list of an answer: code fences and any lines before the first bullet dropped."""
    text = re.sub(r"^\s*```\w*\s*$", "", text, flags=re.M).strip()
    lines = text.split("\n")
    first = next((k for k, l in enumerate(lines) if re.match(r"^\s*[-*•]\s+", l)), None)
    return "\n".join(lines[first:]).strip() if first is not None else ""


def bullets(notes):
    return len(re.findall(r"^[-*•]\s+", notes, flags=re.M))


# ------------------------------------------------------------------ the differences between an annotation and the gold

def triples(sent):
    """The relations of a sentence graph with the variables replaced by their concepts: {(parent, role, child)}."""
    import penman
    graph = sent["gold"][umrdoc.SECTIONS[0]].strip()
    if not graph:
        return None, {}
    try:
        g = penman.decode(graph)
    except Exception:
        return None, {}
    concept = {s: t for s, _, t in g.instances()}
    out = []
    for s, r, t in g.triples:
        if r == ":instance":
            out.append((str(t), "", ""))
        else:
            out.append((str(concept.get(s, s)), r, str(concept.get(t, t))))
    return out, concept


def doc_triples(sent, concepts):
    out = []
    for a, r, b in umrdoc.DOC_TRIPLE.findall(sent["gold"][umrdoc.SECTIONS[2]]):
        name = lambda v: "%s(%s)" % (concepts[v], re.match(r"s\d+", v).group(0)) if v in concepts else v
        out.append((name(a), ":" + r, name(b)))
    return out


def minus(a, b):
    left = list(a)
    for x in b:
        if x in left:
            left.remove(x)
    return left


def show(t):
    return t[0] if not t[1] else "%s %s %s" % t


def differences(pred_path, gold_path, cap=14):
    """A list of every difference, sentence by sentence, then for the document-level relations."""
    pred, gold = umrdoc.load(pred_path), umrdoc.load(gold_path)
    ps = {s["index"]: s for s in pred["sents"]}
    lines, pc, gc, pd, gd = [], {}, {}, [], []
    for g in gold["sents"]:
        gt, c = triples(g)
        gc.update(c)
        p = ps.get(g["index"])
        pt, c = triples(p) if p else (None, {})
        pc.update(c)
        if gt is None:
            continue
        if pt is None:
            lines.append("Sentence %d: your graph is missing or cannot be read." % g["index"])
            continue
        miss, extra = minus(gt, pt), minus(pt, gt)
        if miss or extra:
            lines.append("Sentence %d (%s)" % (g["index"], " ".join(g["words"])[:80]))
            for label, xs in (("the gold has, you do not", miss), ("you have, the gold does not", extra)):
                if xs:
                    lines.append("  %s: %s%s" % (label, "; ".join(show(t) for t in xs[:cap]),
                                                 " ... (%d more)" % (len(xs) - cap) if len(xs) > cap else ""))
    for g in gold["sents"]:
        gd += doc_triples(g, gc)
        if g["index"] in ps:
            pd += doc_triples(ps[g["index"]], pc)
    miss, extra = minus(gd, pd), minus(pd, gd)
    if miss or extra:
        lines.append("Document-level relations (a node is written concept(sentence))")
        for label, xs in (("the gold has, you do not", miss), ("you have, the gold does not", extra)):
            if xs:
                lines.append("  %s: %s%s" % (label, "; ".join("(%s %s %s)" % t for t in xs[:cap * 2]),
                                             " ... (%d more)" % (len(xs) - cap * 2) if len(xs) > cap * 2 else ""))
    return "\n".join(lines) if lines else "No difference."


# ------------------------------------------------------------------ the reflection prompt

def reflection_prompt(R, method, style, notes, items):
    what = {"gepa": "documents you annotated, each with your annotation and its gold annotation",
            "diff": "a document you annotated, with your annotation, its gold annotation and a list of every difference between the two",
            "read": "a document with its gold annotation"}[method]
    parts = ["You are learning to annotate documents in Uniform Meaning Representation (UMR) and you keep notes for yourself. "
             "Below are the specification you annotate by, your current notes, and practice material: %s. Rewrite your notes "
             "so that your next annotations of other documents come closer to the gold." % what,
             "## Specification\n\n" + R.spec,
             "## Your current notes\n\n" + (notes or NO_NOTES)]
    for k, it in enumerate(items, 1):
        pid = it["passage"]
        doc = umrdoc.load_blind(os.path.join(R.mat, "reflection", "input", pid + ".txt"))
        head = "## Practice document%s" % (" %d" % k if len(items) > 1 else "")
        block = [head, "The document, one sentence per line: the sentence number, a tab, its words.\n\n" + umrdoc.input_lines(doc)]
        if method != "read":
            block.append("### Your annotation (made with your current notes)\n\n" + it["answer"].strip())
        block.append("### Gold annotation\n\n" + gold_text(R.mat, pid))
        if method == "diff":
            block.append("### Differences\n\nRelations are written with concepts in place of variables: `parent :role child`; "
                         "a concept alone is a node.\n\n" + differences(it["pred"], os.path.join(R.mat, "reflection", "gold", pid + ".umr")))
        parts.append("\n\n".join(block))
    tool = ("You have one tool, `search_guidelines`, which searches the full UMR guidelines. The gold was annotated by "
            "these guidelines, and the specification above is only a short extract of them. Before you write the notes, look "
            "up the points where the gold does something you did not expect or cannot explain from the specification: the "
            "guidelines give the rule behind it, and a rule you have read serves you better than one you guess from a single "
            "document.")
    if R.guide:
        tool += "\n\n" + read(HERE, "prompts", "search_guide.md")
    parts.append("## Tool\n\n" + tool)
    first = {"gepa": "Compare your annotations with the gold and work out what you keep getting wrong and what the gold does instead.",
             "diff": "Go through the differences and sort them: which are the same mistake made several times, which are one-off. "
                     "For each kind of mistake, decide what would have to stand in your notes for you not to make it again.",
             "read": "Study how the gold annotates this document: what it does that the specification alone would not have told you."}[method]
    how = ("Work in three steps.\n\n1. " + first + "\n2. Call `search_guidelines` for the points you found, one search per "
           "point, and read what the guidelines say about them. Do this before you write: do not skip this step.\n"
           "3. Write the notes.")
    parts.append("## How to write the notes\n\n" + how + "\n\n"
                 "- The notes are a list of bullet points: every line of the list starts with `- ` and makes one point.\n"
                 "- " + STYLES[style] + "\n"
                 "- You rewrite the whole list every time: keep what still holds, correct or drop what the gold contradicts, "
                 "add what is new, merge points that say the same.\n"
                 "- The notes come after the specification; do not repeat what the specification already says.\n"
                 "- You will read the notes in full before every annotation. Notes that grow too long may become hard to follow.\n\n"
                 "Your final message is the new notes and nothing else: the complete list, starting with its first bullet.")
    return "\n\n".join(parts) + "\n"


# ------------------------------------------------------------------ the three methods

def keep(R, label, notes, info):
    os.makedirs(os.path.join(R.dir, label), exist_ok=True)
    open(os.path.join(R.dir, label, "notes.md"), "w", encoding="utf-8").write(notes + "\n")
    json.dump({**info, "bullets": bullets(notes), "chars": len(notes)}, open(os.path.join(R.dir, label, "info.json"), "w"), indent=1)


def sequential(R, method, style):
    """diff and read: in every stage ROUNDS passes over its documents, the notes rewritten after every document."""
    state = os.path.join(R.dir, "state.json")
    st = json.load(open(state)) if os.path.exists(state) else {"step": 0, "notes": ""}
    k = 0
    for label, ids in stages(R.mat):
        for r in range(1, ROUNDS + 1):
            for pid in ids:
                k += 1
                if k <= st["step"]:
                    continue
                tag = "%03d" % k
                item = {"passage": pid}
                if method == "diff":
                    item["answer"], item["score"], item["pred"] = R.annotate(pid, st["notes"], tag)
                st["notes"] = R.reflect(method, style, st["notes"], [item], tag)
                st["step"] = k
                if pid == ids[-1]:                    # the notes as they stand after this round
                    keep(R, "%s-r%d" % (label, r), st["notes"], {"method": method, "style": style, "search_guide": R.guide,
                                                                 "stage": label, "round": r, "docs": ids})
                json.dump(st, open(state, "w"), ensure_ascii=False)
                print(time.strftime("%H:%M:%S"), os.path.basename(R.dir), label, "round %d" % r, pid, "score %s" % item.get("score"),
                      "%d bullets, %d chars" % (bullets(st["notes"]), len(st["notes"])), flush=True)
    json.dump({"done": True}, open(os.path.join(R.dir, "info.json"), "w"))


# ------------------------------------------------------------------ git-style refinement: edits to the notes, never a rewrite

def edit_prompt(R, style, notes, item, history):
    pid = item["passage"]
    doc = umrdoc.load_blind(os.path.join(R.mat, "reflection", "input", pid + ".txt"))
    gold = os.path.join(R.mat, "reflection", "gold", pid + ".umr")
    parts = ["You are learning to annotate documents in Uniform Meaning Representation (UMR) and you keep notes for yourself, "
             "as a file under version control. Below are the specification you annotate by, your current notes, the edits made "
             "to them so far, and a practice document you annotated with these notes, with its gold annotation and a list of "
             "every difference between the two. Decide which edits to the notes would bring your next annotations of other "
             "documents closer to the gold.",
             "## Specification\n\n" + R.spec,
             "## Your current notes\n\n" + (notes or NO_NOTES)]
    if history:
        parts.append("## Edits so far (most recent last)\n\n" + "\n".join(
            "- %s %s: %s" % (h["status"], h["op"], h["why"]) for h in history[-15:]))
    parts.append("\n\n".join([
        "## Practice document",
        "The document, one sentence per line: the sentence number, a tab, its words.\n\n" + umrdoc.input_lines(doc),
        "### Your annotation (made with your current notes)\n\n" + item["answer"].strip(),
        "### Gold annotation\n\n" + gold_text(R.mat, pid),
        "### Differences\n\nRelations are written with concepts in place of variables: `parent :role child`; "
        "a concept alone is a node.\n\n" + differences(item["pred"], gold)]))
    parts.append("## Tools\n\nYou have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated "
                 "by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets "
                 "(senses and numbered roles) of a lemma; language is \"zh\".")
    parts.append("## How to work\n\n"
                 "1. Go through the differences and find the problems: which are the same mistake made several times, which "
                 "are one-off, and which come from a point of your notes that is wrong or misleading.\n"
                 "2. Call `search_guidelines` for the problems you found, one search per problem, and `propbank_lookup` where "
                 "a problem is about a sense or its roles. Do this before you write: do not skip this step.\n"
                 "3. Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or "
                 "too narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold "
                 "contradicts, that repeats the specification or another point, or that did not help).\n\n"
                 "- The notes are a list of bullet points: every line starts with `- ` and makes one point.\n"
                 "- " + STYLES[style] + "\n"
                 "- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make "
                 "few edits, each for a problem you found.\n"
                 "- The notes come after the specification; do not repeat what the specification already says.\n"
                 "- You will read the notes in full before every annotation. Notes that grow too long may become hard to follow.\n\n"
                 "## Your answer\n\n"
                 "First a section `## Problems`: the problems you found, one bullet each. Then a section `## Edits` holding one "
                 "JSON list in a ```json block and nothing after it. Each edit is an object:\n\n"
                 "- `{\"op\": \"modify\", \"old\": \"<a whole line of the notes, copied exactly>\", \"new\": \"- <the line as it should read>\", \"why\": \"<one line, like a commit message>\"}`\n"
                 "- `{\"op\": \"add\", \"new\": \"- <the new line>\", \"why\": \"...\"}`\n"
                 "- `{\"op\": \"delete\", \"old\": \"<a whole line of the notes, copied exactly>\", \"why\": \"...\"}`\n\n"
                 "An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.")
    return "\n\n".join(parts) + "\n"


def apply_edits(notes, edits):
    """-> (new notes, [the edits with their status])"""
    lines = [l for l in notes.split("\n") if l.strip()]
    out = []
    for e in edits if isinstance(edits, list) else []:
        if not isinstance(e, dict):
            continue
        op, old, new = e.get("op"), (e.get("old") or "").strip(), " ".join((e.get("new") or "").split())
        rec = {"op": op, "why": " ".join(str(e.get("why") or "").split())[:300], "old": old, "new": new, "status": "applied"}
        if new and not re.match(r"^[-*•]\s+", new):
            new = "- " + new
        hits = [k for k, l in enumerate(lines) if l.strip() == old]
        if op == "add" and new:
            lines.append(new)
        elif op in ("modify", "delete") and len(hits) == 1 and (new or op == "delete"):
            if op == "modify":
                lines[hits[0]] = new
            else:
                del lines[hits[0]]
        else:
            rec["status"] = "rejected"
        out.append(rec)
    return "\n".join(lines), out


def git(R, style):
    """Git-style refinement: in every stage ROUNDS passes over its documents; after every document the model
    finds the problems in the differences from the gold and proposes edits (modify, add, delete) to the notes."""
    state = os.path.join(R.dir, "state.json")
    st = json.load(open(state)) if os.path.exists(state) else {"step": 0, "notes": "", "history": []}
    k = 0
    for label, ids in stages(R.mat):
        for r in range(1, ROUNDS + 1):
            for pid in ids:
                k += 1
                if k <= st["step"]:
                    continue
                tag = "%03d" % k
                item = {"passage": pid}
                item["answer"], item["score"], item["pred"] = R.annotate(pid, st["notes"], tag)
                prompt = edit_prompt(R, style, st["notes"], item, st["history"])
                open(os.path.join(R.dir, "steps", tag + ".prompt.md"), "w", encoding="utf-8").write(prompt)
                calls = os.path.join(R.dir, "steps", tag + ".calls.jsonl")
                text, meta = R.claude(prompt, tools=["search_guidelines", "propbank_lookup"], log=calls)
                open(os.path.join(R.dir, "steps", tag + ".answer.md"), "w", encoding="utf-8").write(text)
                m = re.search(r"```json\s*(.*?)```", text, re.S) or re.search(r"(\[\s*\{.*\}\s*\]|\[\s*\])", text, re.S)
                try:
                    edits = json.loads(m.group(1)) if m else []
                except ValueError:
                    edits = []
                    R.log(event="edits unreadable", tag=tag)
                st["notes"], done = apply_edits(st["notes"], edits)
                for d in done:
                    d.update(step=k, passage=pid)
                st["history"] += done
                open(os.path.join(R.dir, "steps", tag + ".notes.md"), "w", encoding="utf-8").write(st["notes"] + "\n")
                tools = [json.loads(l).get("tool") for l in open(calls, encoding="utf-8")] if os.path.exists(calls) else []
                count = lambda op, status="applied": sum(1 for d in done if d["op"] == op and d["status"] == status)
                R.log(event="reflect", tag=tag, passages=[pid], bullets=bullets(st["notes"]), chars=len(st["notes"]),
                      lookups=len(tools), guideline_lookups=tools.count("search_guidelines"), propbank_lookups=tools.count("propbank_lookup"),
                      modified=count("modify"), added=count("add"), deleted=count("delete"),
                      rejected=sum(1 for d in done if d["status"] == "rejected"),
                      minutes=round(meta["seconds"] / 60, 1), out_tokens=meta["usage"]["output_tokens"], cost=meta.get("list_cost_usd"))
                st["step"] = k
                if pid == ids[-1]:
                    keep(R, "%s-r%d" % (label, r), st["notes"], {"method": "git", "style": style, "search_guide": R.guide,
                                                                 "stage": label, "round": r, "docs": ids})
                json.dump(st, open(state, "w"), ensure_ascii=False)
                json.dump(st["history"], open(os.path.join(R.dir, "commits.json"), "w"), ensure_ascii=False, indent=1)
                print(time.strftime("%H:%M:%S"), os.path.basename(R.dir), label, "round %d" % r, pid, "score %.1f" % item["score"],
                      "+%d ~%d -%d (%d rejected)" % (count("add"), count("modify"), count("delete"), sum(1 for d in done if d["status"] == "rejected")),
                      "%d bullets, %d chars" % (bullets(st["notes"]), len(st["notes"])), flush=True)
    json.dump({"done": True}, open(os.path.join(R.dir, "info.json"), "w"))


def gepa(R, style):
    """The notes evolved by DSPy's GEPA. The student's instruction is the notes; its one predictor is answered by
    the claude CLI with the experiment's own prompt (specification, notes, output format, passage)."""
    import dspy
    from dspy import lm15
    counter = {"annotate": 0, "reflect": 0}
    answers = {}

    class Engine:
        """DSPy's request for the predictor -> the experiment's own annotation call."""

        def complete(self, request):
            text = "\n".join(p.text for m in request.messages for p in m.parts if hasattr(p, "text"))
            system = request.system if isinstance(request.system, str) else "\n".join(getattr(p, "text", "") for p in (request.system or ()))
            pid = re.findall(PID, text)[-1]
            m = re.search(r"<notes>\n?(.*?)\n?</notes>", system + "\n" + text, re.S)
            notes = m.group(1).strip() if m else ""
            notes = "" if notes == NO_NOTES else notes
            counter["annotate"] += 1
            answer, score, pred = R.annotate(pid, notes, "g%03d" % counter["annotate"])
            answers[(pid, answer)] = (score, pred)
            out = "[[ ## annotation ## ]]\n%s\n\n[[ ## completed ## ]]" % answer
            return lm15.Response(id=None, model="claude-cli", message=lm15.Message(role="assistant", parts=(lm15.TextPart(text=out),)),
                                 finish_reason="stop", usage=lm15.Usage())

    lm = dspy.BaseLM(model="claude-cli", cache=False, num_retries=1, engine=Engine())
    dspy.configure(lm=lm, adapter=dspy.ChatAdapter())

    class Annotate(dspy.Signature):
        passage: str = dspy.InputField()
        annotation: str = dspy.OutputField()

    wrap = lambda notes: "<notes>\n%s\n</notes>" % (notes or NO_NOTES)

    def metric(gold, pred, trace=None, pred_name=None, pred_trace=None):
        score, _ = answers.get((gold.passage, pred.annotation), (0.0, None))
        return dspy.Prediction(score=score / 100.0, feedback="AnCast++ score against the gold: %.1f" % score)

    def propose(candidate, reflective_dataset, components_to_update):
        out = {}
        for name in components_to_update:
            m = re.search(r"<notes>\n?(.*?)\n?</notes>", candidate[name], re.S)
            notes = m.group(1).strip() if m else ""
            notes = "" if notes == NO_NOTES else notes
            items = []
            for ex in reflective_dataset[name]:
                pid = re.findall(PID, json.dumps(ex["Inputs"], ensure_ascii=False))[-1]
                gen = ex["Generated Outputs"]
                items.append({"passage": pid, "answer": gen["annotation"] if isinstance(gen, dict) else str(gen)})
            counter["reflect"] += 1
            out[name] = wrap(R.reflect("gepa", style, notes, items, "r%03d" % counter["reflect"]))
        return out

    def unwrap(text):
        m = re.search(r"<notes>\n?(.*?)\n?</notes>", text, re.S)
        notes = m.group(1).strip() if m else ""
        return "" if notes == NO_NOTES else notes

    notes = ""
    for stage, ids in stages(R.mat):
      for r in range(1, ROUNDS + 1):                  # one round = one GEPA iteration: a reflection on a minibatch, then the check
        label = "%s-r%d" % (stage, r)
        done = os.path.join(R.dir, label, "notes.md")
        if os.path.exists(done):
            notes = open(done, encoding="utf-8").read().strip()
            continue
        before = dict(counter)
        batch = min(GEPA_BATCH, len(ids))
        train = [dspy.Example(passage=p).with_inputs("passage") for p in ids]
        student = dspy.Predict(Annotate.with_instructions(wrap(notes)))
        opt = dspy.GEPA(metric=metric, max_metric_calls=len(ids) + 2 * batch, reflection_minibatch_size=batch,
                        instruction_proposer=propose, candidate_selection_strategy="pareto", use_merge=False,
                        skip_perfect_score=False, num_threads=3, track_stats=True, log_dir=os.path.join(R.dir, "gepa", label), seed=r)
        best = opt.compile(student, trainset=train, valset=train)
        notes = unwrap(best.signature.instructions)
        info = {"method": "gepa", "style": style, "search_guide": R.guide, "stage": stage, "round": r, "docs": ids,
                "annotations": counter["annotate"] - before["annotate"], "reflections": counter["reflect"] - before["reflect"]}
        try:
            res = best.detailed_results
            info["candidates"] = len(res.candidates)
            info["scores_on_the_stage"] = [round(100 * s, 1) for s in res.val_aggregate_scores]
            info["best_candidate"] = res.best_idx
        except Exception as e:
            info["stats_error"] = str(e)[:200]
        keep(R, label, notes, info)
        print(time.strftime("%H:%M:%S"), os.path.basename(R.dir), label, json.dumps(info)[:300], flush=True)
    json.dump({"done": True}, open(os.path.join(R.dir, "info.json"), "w"))


def on_training(R, jobs=4):
    """Every kept set of notes used on all the practice documents seen up to its stage -> <label>/train.json.
    The variant "none" is the specification without notes on all the practice documents."""
    from concurrent.futures import ThreadPoolExecutor
    seen, plan = [], []
    for stage, ids in stages(R.mat):
        seen = seen + ids
        for r in range(1, ROUNDS + 1):
            plan.append(("%s-r%d" % (stage, r), list(seen)))
    if os.path.basename(R.dir) == "none":
        plan = [("all", list(seen))]
    only = os.environ.get("TRAIN_ONLY", "")              # e.g. "n050-r2,n527-r2": only these sets of notes
    for label, ids in plan:
        if only and label not in only.split(","):
            continue
        out = os.path.join(R.dir, label, "train.json")
        path = os.path.join(R.dir, label, "notes.md")
        if os.path.exists(out) or (label != "all" and not os.path.exists(path)):
            continue
        notes = open(path, encoding="utf-8").read().strip() if label != "all" else ""
        os.makedirs(os.path.join(R.dir, label), exist_ok=True)
        with ThreadPoolExecutor(jobs) as ex:
            res = list(ex.map(lambda p: R.annotate(p, notes, "train-" + label), ids))
        scores = {p: round(x[1], 1) for p, x in zip(ids, res)}
        json.dump({"docs": scores, "mean": round(sum(scores.values()) / len(scores), 1)}, open(out, "w"), indent=1)
        print(time.strftime("%H:%M:%S"), os.path.basename(R.dir), label, "on its training documents:", json.load(open(out))["mean"], flush=True)


BASE_TOOLS = ("propbank_lookup", "search_guidelines")


def base(R, jobs=5):
    """Every practice document annotated without notes, with the specification and both tools -> <doc>.json"""
    from concurrent.futures import ThreadPoolExecutor
    ids = [p for _, x in stages(R.mat) for p in x]

    def one(pid):
        out = os.path.join(R.dir, pid + ".json")
        if os.path.exists(out):
            return
        text, score, pred = R.annotate(pid, "", "base", tools=BASE_TOOLS)
        json.dump({"score": round(score, 1)}, open(out, "w"))
        print(time.strftime("%H:%M:%S"), "base", os.path.basename(R.dir), pid, "%.1f" % score, flush=True)
    with ThreadPoolExecutor(jobs) as ex:
        list(ex.map(one, ids))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp")
    ap.add_argument("--materials")
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--method", choices=["gepa", "diff", "read", "git"])
    ap.add_argument("--style", choices=sorted(STYLES))
    ap.add_argument("--guide", action="store_true", help="give the search guide with the search tool")
    ap.add_argument("--train", metavar="VARIANT", help="use the kept notes of a variant (or 'none') on their training documents")
    ap.add_argument("--base", metavar="RUN", help="annotate every practice document with the specification, PropBank and "
                    "guideline search, without notes (reflection2/base/<RUN>)")
    ap.add_argument("--show", nargs=2, metavar=("METHOD", "STYLE"))
    a = ap.parse_args()
    if a.build:
        return build(expdir.pick())
    exp = expdir.pick()
    if a.show:
        R = Runner(exp, "show", a.guide)
        pid = stages(R.mat)[0][1][0]
        gold = os.path.join(R.mat, "reflection", "gold", pid + ".umr")
        item = {"passage": pid, "answer": gold_text(R.mat, pid), "pred": gold}
        if a.show[0] == "git":                       # the git method has its own prompt
            return print(edit_prompt(R, a.show[1], "", item, []))
        print(reflection_prompt(R, a.show[0], a.show[1], "", [item]))
        return
    if a.base:
        return base(Runner(exp, os.path.join("..", "reflection2", "base", a.base), False))
    if a.train:
        return on_training(Runner(exp, a.train, a.guide))
    R = Runner(exp, "%s-%s" % (a.method, a.style), a.guide)
    if os.path.exists(os.path.join(R.dir, "info.json")):
        return print("done already:", R.dir)
    if a.method == "git":
        return git(R, a.style)
    (gepa(R, a.style) if a.method == "gepa" else sequential(R, a.method, a.style))


if __name__ == "__main__":
    main()
