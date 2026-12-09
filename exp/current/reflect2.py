#!/usr/bin/env python3
"""Reflection, second design: notes written by a stronger model from the annotator's work on groups of practice documents.

The annotator (config.json "model") annotates with the specification, the PropBank lookup and the guideline search.
The reflector (config.json "reflector": {"model": ..., "effort": ...}) compares its annotations with the gold and
writes the notes the annotator reads afterwards, placed after the specification.

Groups (materials/<name>/reflection2/groups.json): two random groups of about 50 sentences, two of about 100, the
first 200 sentences, all 527. Every group is a separate experiment that starts from empty notes.

  base   every practice document annotated twice without notes (reflect.py --base run1 / run2)
  read   one round: the reflector reads the gold of the group and writes notes
  diff   round 1: the reflector gets, for every document of the group, the two base annotations, the gold and the
         list of differences of each, and writes notes. Then the annotator annotates the group twice with the
         notes. Round 2 changes the notes from those annotations in two ways, each its own line: "git" (edits:
         modify, add, delete, applied by a program) and "rw" (the whole list rewritten). A line gets a round 3
         only if its round-2 notes score higher on the group than the round-1 notes.
  gepa   DSPy's GEPA with its defaults (its own reflection prompt, minibatch 3, Pareto selection, merge) on all
         practice documents; the reflector is GEPA's reflection model; the feedback of a document is its AnCast++
         scores, the list of differences from the gold and the fine-grained scores. Budget: as many annotations
         of documents as one line of diff uses on all documents (three rounds, two annotations each).

Every kept set of notes is used twice on the documents of its group (train.json) and, by run.py, on the test
documents (conditions n-...; experiments/<name>/reflection2/<variant>/<label>/notes.md).

  python3 reflect2.py --exp full-sonnet --method read --group g050a
  python3 reflect2.py --exp full-sonnet --method diff --group g050a
  python3 reflect2.py --exp full-sonnet --method gepa
  python3 reflect2.py --exp full-sonnet --show diff g050a          print the first reflection prompt
  python3 reflect2.py --exp full-sonnet --conditions               the test conditions whose notes exist
"""
import argparse
import hashlib
import json
import os
import re
import statistics as st
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
sys.path.insert(0, os.path.join(HERE, "judges"))
import expdir  # noqa: E402
import umrdoc  # noqa: E402
import reflect as R1  # noqa: E402

TOOLS = R1.BASE_TOOLS                 # the annotator's tools, and the reflector's
BATCH = 300000                        # characters of practice material in one reflection call; more documents: more calls
RUNS = ("run1", "run2")               # every set of notes is used twice on its group
GEPA_ROUNDS = 3                       # the budget of GEPA: this many rounds of a diff line on all documents
CHOICE = ("Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case "
          "(particular words or a construction with the correct annotation): whichever will help most on other documents.")


def groups(mat):
    g = json.load(open(os.path.join(mat, "reflection2", "groups.json"), encoding="utf-8"))["groups"]
    return {x["group"]: [d["doc"] for d in x["docs"]] for x in g}


class Work:
    """One variant (method and group): its folder, the annotator and the reflector."""

    def __init__(self, exp, variant):
        self.R = R1.Runner(exp, os.path.join("..", "reflection2", variant), False)
        self.R.dir = os.path.normpath(self.R.dir)
        self.dir, self.mat, self.exp = self.R.dir, self.R.mat, exp
        self.reflector = self.R.config.get("reflector") or {}
        self.base = os.path.join(exp, "reflection2", "base")

    def gold(self, pid):
        return os.path.join(self.mat, "reflection", "gold", pid + ".umr")

    def base_files(self, pid):
        """The two annotations without notes -> [(answer text, .umr path)]"""
        out = []
        for run in RUNS:
            p = os.path.join(self.base, run, "steps", "base.%s" % pid)
            if not os.path.exists(p + ".umr"):
                raise SystemExit("no base annotation of %s (%s): run reflect.py --base %s first" % (pid, run, run))
            out.append((open(p + ".raw.txt", encoding="utf-8").read(), p + ".umr"))
        return out

    def annotate(self, ids, notes, label):
        """The group annotated twice with these notes -> {run: {doc: score}}, files steps/<label>.<run>.<doc>.umr"""
        done = os.path.join(self.dir, label, "train.json")
        if os.path.exists(done):
            return json.load(open(done))
        jobs = [(run, pid) for run in RUNS for pid in ids]

        def one(job):
            run, pid = job
            tag = "%s.%s" % (label, run)
            pred = os.path.join(self.dir, "steps", "%s.%s.umr" % (tag, pid))
            if os.path.exists(pred) and os.path.exists(pred[:-4] + ".raw.txt"):
                return self.R.scoring.ancast(pred, self.gold(pid))["doc"].get("comp") or 0.0
            return self.R.annotate(pid, notes, tag, tools=TOOLS)[1]
        with ThreadPoolExecutor(4) as ex:
            scores = list(ex.map(one, jobs))
        res = {"runs": {run: {pid: round(s, 1) for (r, pid), s in zip(jobs, scores) if r == run} for run in RUNS}}
        res["mean"] = round(st.mean(scores), 1)
        base = [json.load(open(os.path.join(self.base, run, pid + ".json")))["score"] for run in RUNS for pid in ids]
        res["mean_without_notes"] = round(st.mean(base), 1)
        os.makedirs(os.path.join(self.dir, label), exist_ok=True)
        json.dump(res, open(done, "w"), indent=1)
        print(time.strftime("%H:%M:%S"), os.path.basename(self.dir), label, "on its group: %.1f (without notes %.1f)"
              % (res["mean"], res["mean_without_notes"]), flush=True)
        return res

    def files(self, ids, label):
        return {pid: [(open(os.path.join(self.dir, "steps", "%s.%s.%s.raw.txt" % (label, run, pid)), encoding="utf-8").read(),
                       os.path.join(self.dir, "steps", "%s.%s.%s.umr" % (label, run, pid))) for run in RUNS] for pid in ids}

    def reflect(self, prompt, tag):
        """One call of the reflector, with the guideline search and the PropBank lookup -> (text, lookups)"""
        open(os.path.join(self.dir, "steps", tag + ".prompt.md"), "w", encoding="utf-8").write(prompt)
        calls = os.path.join(self.dir, "steps", tag + ".calls.jsonl")
        text, meta = self.R.claude(prompt, tools=list(TOOLS), log=calls, model=self.reflector.get("model"), effort=self.reflector.get("effort"))
        open(os.path.join(self.dir, "steps", tag + ".answer.md"), "w", encoding="utf-8").write(text)
        tools = [json.loads(l).get("tool") for l in open(calls, encoding="utf-8")] if os.path.exists(calls) else []
        self.R.log(event="reflect", tag=tag, chars_in=len(prompt), guideline_lookups=tools.count("search_guidelines"),
                   propbank_lookups=tools.count("propbank_lookup"), minutes=round(meta["seconds"] / 60, 1),
                   out_tokens=meta["usage"]["output_tokens"], served=meta.get("served"), cost=meta.get("list_cost_usd"))
        return text

    def keep(self, label, notes, info):
        R1.keep(self.R, label, notes, info)


# ------------------------------------------------------------------ the practice material of a prompt

def block(W, pid, answers, k):
    """One practice document: the text, the annotator's annotations with their differences from the gold, the gold."""
    doc = umrdoc.load_blind(os.path.join(W.mat, "reflection", "input", pid + ".txt"))
    out = ["## Practice document %d (%s)" % (k, pid),
           "The document, one sentence per line: the sentence number, a tab, its words.\n\n" + umrdoc.input_lines(doc)]
    for n, (text, pred) in enumerate(answers, 1):
        out.append("### The annotator's annotation, run %d\n\n%s" % (n, text.strip()))
    out.append("### Gold annotation\n\n" + R1.gold_text(W.mat, pid))
    for n, (text, pred) in enumerate(answers, 1):
        out.append("### Differences between run %d and the gold\n\n%s" % (n, R1.differences(pred, W.gold(pid))))
    return "\n\n".join(out)


def batches(blocks):
    """The documents in the order given, as many per call as fit in BATCH characters (at least one)."""
    out, cur, size = [], [], 0
    for b in blocks:
        if cur and size + len(b) > BATCH:
            out.append(cur)
            cur, size = [], 0
        cur.append(b)
        size += len(b)
    return out + ([cur] if cur else [])


def prompt(W, method, mode, notes, blocks, part, parts, history=()):
    """method: read or diff. mode: "rw" (the answer is the whole list) or "git" (the answer is a list of edits)."""
    what = ("documents with their gold annotation" if method == "read" else
            "documents the annotator annotated twice (two independent runs with the current notes, the same tools), each "
            "with the gold annotation and, for each run, a list of every difference between the run and the gold")
    p = ["An annotator, a language model, annotates documents in Uniform Meaning Representation (UMR). It works by the "
         "specification below, with a PropBank lookup and a search of the full UMR guidelines, and before every "
         "annotation it reads a list of notes. You write these notes. Below are the specification, the current notes and "
         "practice material: %s. Change the notes so that the annotator's next annotations of other documents come closer "
         "to the gold." % what,
         "## Specification\n\n" + W.R.spec,
         "## Current notes\n\n" + (notes or R1.NO_NOTES)]
    if history:
        p.append("## Edits so far (most recent last)\n\n" + "\n".join("- %s %s: %s" % (h["status"], h["op"], h["why"]) for h in history[-20:]))
    if parts > 1:
        p.append("The practice material is given to you in %d parts; this is part %d. The current notes already hold what "
                 "you wrote from the earlier parts." % (parts, part))
    p += blocks
    if method == "diff":
        p.append("In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; "
                 "a concept alone is a node.")
    p.append("## Tools\n\nYou have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by "
             "them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses "
             "and numbered roles) of a lemma; language is \"zh\".")
    first = ("Study how the gold annotates these documents: what it does that the specification alone would not have told the annotator."
             if method == "read" else
             "Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in "
             "several documents, which are one-off, and, if there are notes, which come from a point of the notes that is "
             "wrong or misleading.")
    third = ("Write the notes." if mode == "rw" else
             "Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or too "
             "narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold contradicts, that "
             "repeats the specification or another point, or that did not help).")
    rules = ["- The notes are a list of bullet points: every line starts with `- ` and makes one point.",
             "- " + CHOICE]
    if mode == "rw":
        rules.append("- You rewrite the whole list: keep what still holds, correct or drop what the gold contradicts, add what is "
                     "new, merge points that say the same.")
    else:
        rules.append("- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make "
                     "the edits the errors call for, each for an error you found.")
    rules += ["- The notes come after the specification; do not repeat what the specification already says.",
              "- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow."]
    p.append("## How to work\n\n1. " + first + "\n2. Call `search_guidelines` for the points you found, one search per point, and "
             "`propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.\n"
             "3. " + third + "\n\n" + "\n".join(rules))
    if mode == "rw":
        p.append("## Your answer\n\nYour final message is the new notes and nothing else: the complete list, starting with its first bullet.")
    else:
        p.append("## Your answer\n\nFirst a section `## Errors`: the errors you found, one bullet each. Then a section `## Edits` "
                 "holding one JSON list in a ```json block and nothing after it. Each edit is an object:\n\n"
                 "- `{\"op\": \"modify\", \"old\": \"<a whole line of the notes, copied exactly>\", \"new\": \"- <the line as it should read>\", \"why\": \"<one line, like a commit message>\"}`\n"
                 "- `{\"op\": \"add\", \"new\": \"- <the new line>\", \"why\": \"...\"}`\n"
                 "- `{\"op\": \"delete\", \"old\": \"<a whole line of the notes, copied exactly>\", \"why\": \"...\"}`\n\n"
                 "An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.")
    return "\n\n".join(p) + "\n"


def one_round(W, method, mode, notes, ids, answers, tag, history):
    """A pass over the group, in as many calls as the material needs -> (notes, edits made)"""
    blocks = [block(W, pid, answers[pid] if answers else [], k) for k, pid in enumerate(ids, 1)]
    parts = batches(blocks)
    made = []
    for n, bs in enumerate(parts, 1):
        t = "%s.part%d" % (tag, n)
        out = os.path.join(W.dir, "steps", t + ".notes.md")
        if os.path.exists(out):                       # resumed
            notes = open(out, encoding="utf-8").read().strip()
            e = os.path.join(W.dir, "steps", t + ".edits.json")
            made += json.load(open(e)) if os.path.exists(e) else []
            continue
        text = W.reflect(prompt(W, method, mode, notes, bs, n, len(parts), list(history) + made), t)
        if mode == "rw":
            new = R1.clean_notes(text)
            if not new:
                W.R.log(event="reflection without notes", tag=t)
            notes = new or notes
        else:
            m = re.search(r"```json\s*(.*?)```", text, re.S) or re.search(r"(\[\s*\{.*\}\s*\]|\[\s*\])", text, re.S)
            try:
                edits = json.loads(m.group(1)) if m else []
            except ValueError:
                edits = []
                W.R.log(event="edits unreadable", tag=t)
            notes, done = R1.apply_edits(notes, edits)
            for d in done:
                d["step"] = t
            json.dump(done, open(os.path.join(W.dir, "steps", t + ".edits.json"), "w"), ensure_ascii=False, indent=1)
            made += done
        open(out, "w", encoding="utf-8").write(notes + "\n")
    return notes, made


# ------------------------------------------------------------------ the methods

def read(W, ids):
    if not os.path.exists(os.path.join(W.dir, "r1", "notes.md")):
        notes, _ = one_round(W, "read", "rw", "", ids, None, "r1", [])
        W.keep("r1", notes, {"method": "read", "round": 1, "docs": ids})
    notes = open(os.path.join(W.dir, "r1", "notes.md"), encoding="utf-8").read().strip()
    W.annotate(ids, notes, "r1")
    json.dump({"done": True}, open(os.path.join(W.dir, "info.json"), "w"))


def diff(W, ids):
    load = lambda label: open(os.path.join(W.dir, label, "notes.md"), encoding="utf-8").read().strip()
    if not os.path.exists(os.path.join(W.dir, "r1", "notes.md")):
        notes, _ = one_round(W, "diff", "rw", "", ids, {pid: W.base_files(pid) for pid in ids}, "r1", [])
        W.keep("r1", notes, {"method": "diff", "round": 1, "docs": ids, "from": "the two annotations without notes"})
    first = W.annotate(ids, load("r1"), "r1")
    for mode in ("git", "rw"):
        prev, score, history = "r1", first["mean"], []
        for r in (2, 3):
            label = "r%d-%s" % (r, mode)
            if not os.path.exists(os.path.join(W.dir, label, "notes.md")):
                notes, made = one_round(W, "diff", mode, load(prev), ids, W.files(ids, prev), label, history)
                count = lambda op, s="applied": sum(1 for d in made if d["op"] == op and d["status"] == s)
                W.keep(label, notes, {"method": "diff", "round": r, "change": mode, "docs": ids, "from": prev,
                                      **({"added": count("add"), "modified": count("modify"), "deleted": count("delete"),
                                          "rejected": sum(1 for d in made if d["status"] == "rejected")} if mode == "git" else {})})
            h = os.path.join(W.dir, "steps", label + ".part1.edits.json")
            history += [e for n in range(1, 50) for e in (json.load(open(h.replace("part1", "part%d" % n)))
                                                          if os.path.exists(h.replace("part1", "part%d" % n)) else [])]
            res = W.annotate(ids, load(label), label)
            if r == 2 and res["mean"] <= score:
                W.R.log(event="no round 3", line=mode, round1=score, round2=res["mean"])
                print(time.strftime("%H:%M:%S"), os.path.basename(W.dir), mode, "round 2 %.1f <= round 1 %.1f: no round 3" % (res["mean"], score), flush=True)
                break
            prev = label
    json.dump({"done": True}, open(os.path.join(W.dir, "info.json"), "w"))


def fine_text(pred, gold):
    """The fine-grained judge's scores of one document, a line per check."""
    try:
        import umrjudge
        import contextlib
        import io
        spec = umrjudge.load_spec()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            s = umrjudge.score(umrjudge.judge_file(pred, gold, spec)["units"], spec)
        return "\n".join("%s: %s" % (c["id"], "-" if s[c["id"]]["score"] is None else "%.0f" % (100 * s[c["id"]]["score"])) for c in spec["checks"])
    except Exception as e:
        return "(not available: %s)" % str(e)[:100]


def gepa(W, ids):
    """DSPy's GEPA, defaults. The text it optimizes is the notes: the instruction of the one predictor, which is answered
    by the annotator through the experiment's own prompt (specification, notes, tools)."""
    import dspy
    from dspy import lm15
    from dspy.teleprompt.gepa import InstructionProposer
    SEED = "(no notes yet)"
    counter = {"annotate": 0, "reflect": 0}
    answers, locks = {}, {}

    def reply(text):
        return lm15.Response(id=None, model="cli", message=lm15.Message(role="assistant", parts=(lm15.TextPart(text=text),)),
                             finish_reason="stop", usage=lm15.Usage())

    def said(request):
        text = "\n".join(p.text for m in request.messages for p in m.parts if hasattr(p, "text"))
        system = request.system if isinstance(request.system, str) else "\n".join(getattr(p, "text", "") for p in (request.system or ()))
        return system, text

    class Annotator:
        def complete(self, request):
            system, text = said(request)
            pid = re.findall(R1.PID, text)[-1]
            m = re.search(r"your objective is:\s*\n(.*)\Z", system, re.S)
            notes = "\n".join(l.strip() for l in (m.group(1) if m else "").strip().split("\n")).strip()
            if notes == SEED or not notes:                       # the annotation without notes exists already
                answer, pred = W.base_files(pid)[0]
                score = W.R.scoring.ancast(pred, W.gold(pid))
            else:
                tag = "g" + hashlib.sha1(notes.encode("utf-8")).hexdigest()[:8]      # the same notes on the same document: one annotation, also after a restart
                pred = os.path.join(W.dir, "steps", "%s.%s.umr" % (tag, pid))
                with locks.setdefault((tag, pid), threading.Lock()):
                    if os.path.exists(pred) and os.path.exists(pred[:-4] + ".raw.txt"):
                        answer = open(pred[:-4] + ".raw.txt", encoding="utf-8").read()
                    else:
                        counter["annotate"] += 1
                        answer = W.R.annotate(pid, notes, tag, tools=TOOLS)[0]
                score = W.R.scoring.ancast(pred, W.gold(pid))
            answers[(pid, answer)] = (score.get("doc") or {}, pred)
            return reply("[[ ## annotation ## ]]\n%s\n\n[[ ## completed ## ]]" % answer)

    class Reflector:
        def complete(self, request):
            system, text = said(request)
            body = (system + "\n\n" + text).strip()
            tag = "r" + hashlib.sha1(body.encode("utf-8")).hexdigest()[:8]
            if os.path.exists(os.path.join(W.dir, "steps", tag + ".answer.md")):       # a restart
                return reply(open(os.path.join(W.dir, "steps", tag + ".answer.md"), encoding="utf-8").read())
            counter["reflect"] += 1
            open(os.path.join(W.dir, "steps", tag + ".prompt.md"), "w", encoding="utf-8").write(body)
            out, meta = W.R.claude(body, model=W.reflector.get("model"), effort=W.reflector.get("effort"))
            open(os.path.join(W.dir, "steps", tag + ".answer.md"), "w", encoding="utf-8").write(out)
            W.R.log(event="reflect", tag=tag, chars_in=len(body), minutes=round(meta["seconds"] / 60, 1),
                    out_tokens=meta["usage"]["output_tokens"], served=meta.get("served"), cost=meta.get("list_cost_usd"))
            return reply(out)

    dspy.configure(lm=dspy.BaseLM(model="annotator", cache=False, num_retries=1, engine=Annotator()), adapter=dspy.ChatAdapter())

    class Annotate(dspy.Signature):
        document_id: str = dspy.InputField()
        document: str = dspy.InputField(desc="one sentence per line: the sentence number, a tab, its words")
        annotation: str = dspy.OutputField()

    def metric(gold, pred, trace=None, pred_name=None, pred_trace=None):
        doc, path = answers.get((gold.document_id, pred.annotation), ({}, None))
        if not path:
            return dspy.Prediction(score=0.0, feedback="The annotation could not be read.")
        g = W.gold(gold.document_id)
        fb = ("AnCast++ against the gold (0-100): comprehensive %s, sentence graphs %s, modal %s, temporal %s, coreference %s.\n\n"
              "Differences from the gold (relations with concepts in place of variables):\n%s\n\n"
              "Fine-grained scores (F1 of each kind of decision, 0-100):\n%s"
              % (doc.get("comp"), doc.get("sent"), doc.get("modal"), doc.get("temporal"), doc.get("coref"),
                 R1.differences(path, g), fine_text(path, g)))
        return dspy.Prediction(score=(doc.get("comp") or 0.0) / 100.0, feedback=fb)

    proposer = InstructionProposer(additional_instructions=(
        "The instruction is a list of notes that the assistant reads, after a specification it already has, before "
        "annotating a document. " + CHOICE))                      # the library's own prompt, with this one requirement added
    text = lambda p: umrdoc.input_lines(umrdoc.load_blind(os.path.join(W.mat, "reflection", "input", p + ".txt")))
    train = [dspy.Example(document_id=p, document=text(p)).with_inputs("document_id", "document") for p in ids]
    budget = len(ids) + GEPA_ROUNDS * len(RUNS) * len(ids)
    opt = dspy.GEPA(metric=metric, max_metric_calls=budget,
                    reflection_lm=dspy.BaseLM(model="reflector", cache=False, num_retries=1, engine=Reflector()),
                    track_stats=True, log_dir=os.path.join(W.dir, "gepa"), seed=0, num_threads=4,
                    instruction_proposer=proposer)
    best = opt.compile(dspy.Predict(Annotate.with_instructions(SEED)), trainset=train, valset=train)
    notes = best.signature.instructions.strip()
    notes = "" if notes == SEED else notes
    info = {"method": "gepa", "docs": ids, "budget_metric_calls": budget, "annotations": counter["annotate"], "reflections": counter["reflect"]}
    try:
        res = best.detailed_results
        info.update(candidates=len(res.candidates), scores_on_all_documents=[round(100 * s, 1) for s in res.val_aggregate_scores],
                    best_candidate=res.best_idx)
        for k, c in enumerate(res.candidates):
            os.makedirs(os.path.join(W.dir, "candidates"), exist_ok=True)
            text = c.signature.instructions if hasattr(c, "signature") else str(list(c.values())[0] if isinstance(c, dict) else c)
            open(os.path.join(W.dir, "candidates", "%02d.md" % k), "w", encoding="utf-8").write(text + "\n")
    except Exception as e:
        info["stats_error"] = str(e)[:200]
    W.keep("final", notes, info)
    W.annotate(ids, notes, "final")
    json.dump({"done": True}, open(os.path.join(W.dir, "info.json"), "w"))


# ------------------------------------------------------------------ the test conditions

def conditions(exp, mat):
    """The names of the test conditions whose notes exist (materials/<name>/design.json holds all of them)."""
    out = []
    for c in expdir.config(exp)["conditions"]:
        if c.get("notes_root") == "reflection2" and os.path.exists(os.path.join(exp, "reflection2", c["notes"], "notes.md")):
            out.append(c["name"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp")
    ap.add_argument("--method", choices=["read", "diff", "gepa"])
    ap.add_argument("--group")
    ap.add_argument("--show", nargs=2, metavar=("METHOD", "GROUP"))
    ap.add_argument("--conditions", action="store_true")
    a = ap.parse_args()
    exp = expdir.pick()
    mat = expdir.materials(exp)
    if a.conditions:
        return print(",".join(conditions(exp, mat)))
    gs = groups(mat)
    if a.show:
        W = Work(exp, "show")
        ids = gs[a.show[1]]
        ans = {pid: [(R1.gold_text(mat, pid), W.gold(pid))] * 2 for pid in ids} if a.show[0] == "diff" else None
        blocks = [block(W, pid, ans[pid] if ans else [], k) for k, pid in enumerate(ids, 1)]
        parts = batches(blocks)
        print(prompt(W, a.show[0], "rw", "", parts[0], 1, len(parts)))
        import shutil
        shutil.rmtree(W.dir, ignore_errors=True)
        return
    group = "n527" if a.method == "gepa" else a.group
    W = Work(exp, "%s-%s" % (a.method, group))
    if os.path.exists(os.path.join(W.dir, "info.json")):
        return print("done already:", W.dir)
    {"read": read, "diff": diff, "gepa": gepa}[a.method](W, gs[group])


if __name__ == "__main__":
    main()
