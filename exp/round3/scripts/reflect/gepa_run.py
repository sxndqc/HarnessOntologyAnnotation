"""E1c and E3c: evolve a text the annotator is given with GEPA (gepa-ai/gepa, `pip install gepa==0.1.4`).

    python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint rules          # E3c, GEPA x rules
    python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint cases
    python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint free
    python3 scripts/reflect/gepa_run.py --target search_policy --lang zh --seed-file resources/search_policy/plain.md --name gepa-search-plain
    python3 scripts/reflect/gepa_run.py --target search_policy --lang zh --seed-file resources/search_policy/route.md --name gepa-search-route
    FAKE=1 python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint rules --name fake-test --budget 20

What is evolved is one text, and only it: the candidate is {"notes": ...} (condition d4-notes: the notes are a
block of the task description, after the abridged guidelines) or {"search_policy": ...} (condition
g3-search-route: the block "How to search the guidelines", with the search tool). The guidelines, the output
format and the rest of the task description are fixed and are not part of the candidate, so GEPA cannot
rewrite them into it; the reflection prompt also forbids restating them, and a candidate that copies 120
characters of them is sent back (core.check_candidate).

GEPA's loop is used as it is (gepa.optimize: Pareto candidate selection, a minibatch of training chunks per
iteration, a candidate is kept only if it does better than its parent on that minibatch, and then scored on
every dev chunk); only the proposal step is ours (custom_candidate_proposer), so that the constraint
(rules / cases / free) and the checks apply. Its prompt follows GEPA's default reflection prompt, without the
default's "include all niche and domain specific factual information" (which would invite copying the
guidelines and the training sentences).

  training data   chunks-<lang>-train (zh 99 chunks of 5 sentences, en 21), minibatch --minibatch (3)
  validation      chunks-<lang>-dev (zh 16, en 8), every kept candidate
  score           AnCast++ comprehensive of a chunk / 100
  budget          --budget metric calls (one call = one chunk annotated by one Codex session; default 150
                  for zh, 100 for en: about 6-8 kept or rejected proposals)
  annotator       model r1 of config.json (the reflection runs use one wording; the test runs use both)

Output, reflect/<name>/ (name: gepa-<target>-<lang>-<constraint> unless --name):
  candidates/<k>.md       candidate k in the order GEPA found them (0 = the seed)
  proposals/<n>.prompt.md, <n>.md, <n>.json     every reflection: prompt, answer, the text proposed, checks
  lineage.json            parents, dev scores, which candidates are best; the GEPA result
  best.md                 the candidate with the best mean dev score
  gepa/                   GEPA's own state (a stopped run resumes from it)
and the annotations, runs/<condition>/<model>-t<hash of the candidate text>/ (shared by all trajectories).
Then scripts/reflect/test_checkpoints.py annotates the test files with candidates 0, 1, 2, 4 and best.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402

TARGETS = {
    "notes": {
        "condition": "d4-notes", "block": "notes", "max_chars": 6000,
        "what": "notes", "this": "these notes",
        "desc": "The notes are a section of the annotator's task description, \"Notes from earlier annotations\", "
                "after the UMR guidelines (abridged) it is given; the annotator is told to follow them.",
        "seed": "",
    },
    "search_policy": {
        "condition": "g3-search-route", "block": "search_policy", "max_chars": 4500,
        "what": "search policy", "this": "this search policy",
        "desc": "The search policy is a section of the annotator's task description, \"How to search the "
                "guidelines\": how and when to use the tool search_guidelines, which searches the full UMR "
                "guidelines (keywords in, the best-matching passages with their headings out). The annotator "
                "has the abridged guidelines in its prompt and the full guidelines only through this tool.",
        "seed": None,
    },
}

PROMPT = """I gave an annotator (a language model) a task description to annotate documents in Uniform Meaning Representation (UMR). One part of it is the {what} below; it is the only part you can change. {desc}

The current {what}:
```
{current}
```

The following are chunks of five sentences the annotator annotated with {this}: the sentences, its annotation, the expert gold annotation, and the errors a judge found (check by check: concepts, senses, roles, attributes, named entities, and the document-level temporal, modal and coreference relations).{search_note}

{side_info}

Your task is to write a new {what} that will make the annotator's annotations of other documents closer to the gold.

Read the annotations and the errors; find the kinds of error that recur and that a change of the {what} can fix (and why the current {what} does not prevent them), and the kinds the annotator already gets right.

Do not restate the guidelines: the annotator already has them, and copying, summarising or paraphrasing them adds nothing. Write only what they do not already make the annotator do. {constraint}

The new {what} may be at most {max_chars} characters (the current one has {size}). Keep what works; when you change something, change it rather than adding a rule that contradicts it.

Answer with a short analysis first (at most 15 lines: the kinds of error and what you change), then the whole new {what} in one ``` block, and nothing after the block."""

SEARCH_NOTE = ("\nFor each chunk you also see the annotator's searches: the keywords of every call of search_guidelines "
               "and the headings of the passages it got back. Use them to see whether it searched at the right "
               "moments, with terms that find the right part of the guidelines, and whether what it found was used.")

RETRY = """Your {what} cannot be used as it is:
{problems}
Write it again without these problems. Answer as before: the short analysis, then the whole new {what} in one ``` block."""


def text_hash(t):
    return hashlib.sha1(t.strip().encode("utf-8")).hexdigest()[:8]


def search_log(out_dir, doc):
    p = os.path.join(out_dir, doc + ".tool_calls.jsonl")
    if not os.path.exists(p):
        return "(no tool calls recorded)"
    out = []
    for line in open(p, encoding="utf-8"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        heads = (r.get("returned") or {}).get("headings") or []
        heads = [h.split(" > ")[-1] for h in heads if h]
        out.append("- %s %s -> %s" % (r.get("tool"), " ".join(r.get("args", [])), "; ".join(heads) or "(nothing)"))
    return "\n".join(out) or "(no searches)"


class Adapter:
    """gepa's adapter: a batch is a list of chunk names; a candidate is {block: text}."""

    def __init__(self, a, t):
        self.a, self.t = a, t
        self.lang = a.lang
        self.propose_new_texts = None

    def label(self, text):
        """The output folder of a text: by its hash only, so that a text two trajectories share (the empty seed
        notes) is annotated once (FAKE runs apart)."""
        return ("fake-" if core.FAKE else "") + "t" + text_hash(text)

    def evaluate(self, batch, candidate, capture_traces=False):
        text = candidate[self.t["block"]]
        ds = [core.doc(n) for n in batch]
        paths = core.annotate(self.t["condition"], ds, self.t["block"], text, self.label(text), "r1")
        outs, scores, trajs = [], [], []
        for d in ds:
            s = core.score(d, paths[d["doc"]])
            outs.append({"doc": d["doc"], "comp": s["comp"], "judge": s["judge"]})
            scores.append(s["comp"] / 100.0)
            if capture_traces:
                fb = core.feedback(d, paths[d["doc"]], s)
                if self.t["block"] == "search_policy":
                    fb += "\n### The annotator's searches\n" + search_log(os.path.dirname(paths[d["doc"]] or ""), d["doc"])
                trajs.append(fb)
        from gepa import EvaluationBatch
        return EvaluationBatch(outputs=outs, scores=scores, trajectories=trajs if capture_traces else None)

    def make_reflective_dataset(self, candidate, eval_batch, components_to_update):
        return {c: [{"chunk": o["doc"], "score": round(100 * sc, 1), "feedback": tr}
                    for o, sc, tr in zip(eval_batch.outputs, eval_batch.scores, eval_batch.trajectories or [])]
                for c in components_to_update}


class Proposer:
    """GEPA's proposal step, with the constraint and the checks."""

    def __init__(self, a, t, out):
        self.a, self.t, self.out = a, t, out
        self.n = len([x for x in os.listdir(os.path.join(out, "proposals")) if x.endswith(".json")]) \
            if os.path.isdir(os.path.join(out, "proposals")) else 0
        self.lock = threading.Lock()

    def __call__(self, candidate, reflective_dataset, components_to_update):
        new = dict(candidate)
        for comp in components_to_update:
            new[comp] = self.propose(candidate[comp], reflective_dataset[comp])
        return new

    def propose(self, current, records):
        with self.lock:
            self.n += 1
            n = self.n
        side = "\n\n".join(r["feedback"] for r in records)
        prompt = PROMPT.format(what=self.t["what"], this=self.t["this"], desc=self.t["desc"], current=current.strip() or "(empty)",
                               search_note=SEARCH_NOTE if self.t["block"] == "search_policy" else "",
                               side_info=side, constraint=core.CONSTRAINT[self.a.constraint],
                               max_chars=self.t["max_chars"], size=len(current.strip()))
        base = os.path.join(self.out, "proposals", "%03d" % n)
        log = {"n": n, "chunks": [r["chunk"] for r in records], "scores": [r["score"] for r in records], "tries": []}
        text, answer = None, ""
        for k in range(3):
            answer = core.reflect_call(prompt if k == 0 else prompt + "\n\n---\n\n" + answer + "\n\n---\n\n" +
                                       RETRY.format(what=self.t["what"], problems="\n".join("- " + p for p in problems)),
                                       base + ("" if k == 0 else ".retry%d" % k) + ".md")
            text = last_block(answer)
            problems = core.check_candidate(text, self.a.lang, self.a.constraint, self.t["max_chars"]) if text else [
                "no ``` block in the answer"]
            log["tries"].append({"chars": len(text or ""), "problems": problems})
            if not problems:
                break
        if problems:            # still not admissible: keep the parent (GEPA then rejects an unchanged candidate)
            log["fallback"] = "parent kept"
            text = current
        log["chosen_chars"] = len(text)
        core.write_json(base + ".json", log)
        with open(base + ".text.md", "w", encoding="utf-8") as f:
            f.write(text)
        return text


def last_block(answer):
    """The last fenced block of an answer that is not a diff (the fences paired in order)."""
    blocks = [b for tag, b in re.findall(r"```([\w-]*)\n(.*?)```", answer, re.S) if tag != "diff"]
    return blocks[-1].strip() if blocks else ""


def dump(out, result, t, dev):
    os.makedirs(os.path.join(out, "candidates"), exist_ok=True)
    for k, c in enumerate(result.candidates):
        with open(os.path.join(out, "candidates", "%d.md" % k), "w", encoding="utf-8") as f:
            f.write(c[t["block"]].strip() + "\n")
    best = max(range(len(result.candidates)), key=lambda k: result.val_aggregate_scores[k])
    with open(os.path.join(out, "best.md"), "w", encoding="utf-8") as f:
        f.write(result.candidates[best][t["block"]].strip() + "\n")
    core.write_json(os.path.join(out, "lineage.json"), {
        "best": best, "parents": result.parents, "dev_mean": [round(100 * x, 2) for x in result.val_aggregate_scores],
        "dev_scores": [{dev[int(k)] if str(k).isdigit() else str(k): round(100 * v, 2) for k, v in s.items()}
                       for s in result.val_subscores],
        "discovered_at_metric_call": result.discovery_eval_counts, "chars": [len(c[t["block"]]) for c in result.candidates],
        "hash": [text_hash(c[t["block"]]) for c in result.candidates],
        "total_metric_calls": result.total_metric_calls, "full_dev_evaluations": result.num_full_val_evals})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", choices=sorted(TARGETS), required=True)
    ap.add_argument("--lang", choices=["zh", "en"], required=True)
    ap.add_argument("--constraint", choices=sorted(core.CONSTRAINT), default="rules")
    ap.add_argument("--seed-file", default=None, help="the seed candidate (default: empty notes)")
    ap.add_argument("--name", default=None)
    ap.add_argument("--budget", type=int, default=None, help="metric calls (default 150 zh, 100 en)")
    ap.add_argument("--minibatch", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    t = TARGETS[a.target]
    if a.target == "search_policy" and a.constraint != "rules":
        raise SystemExit("a search policy is evolved with --constraint rules only (it must not hold cases)")
    a.name = a.name or "gepa-%s-%s-%s" % (a.target.replace("_", "-"), a.lang, a.constraint)
    out = os.path.join(core.PKG, "reflect", a.name)
    os.makedirs(os.path.join(out, "proposals"), exist_ok=True)
    seed = open(os.path.join(core.PKG, a.seed_file), encoding="utf-8").read() if a.seed_file else (t["seed"] or "")
    train = [d["doc"] for d in core.docs("chunks-%s-train" % a.lang)]
    dev = [d["doc"] for d in core.docs("chunks-%s-dev" % a.lang)]
    budget = a.budget or (150 if a.lang == "zh" else 100)
    core.write_json(os.path.join(out, "run.json"), {**vars(a), "budget": budget, "train": len(train), "dev": len(dev),
                                                    "fake": core.FAKE, "reflector": core.REFLECTOR})
    import gepa
    result = gepa.optimize(
        seed_candidate={t["block"]: seed}, trainset=train, valset=dev, adapter=Adapter(a, t),
        custom_candidate_proposer=Proposer(a, t, out), candidate_selection_strategy="pareto",
        reflection_minibatch_size=a.minibatch, max_metric_calls=budget, run_dir=os.path.join(out, "gepa"),
        seed=a.seed, skip_perfect_score=False, display_progress_bar=False, raise_on_exception=True,
        cache_evaluation=True, track_best_outputs=False)
    dump(out, result, t, dev)
    print(json.dumps(json.load(open(os.path.join(out, "lineage.json"), encoding="utf-8"))["dev_mean"]))


if __name__ == "__main__":
    main()
