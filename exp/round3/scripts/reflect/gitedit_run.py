"""E3c: evolve the notes with git-style edits (the method the paper calls "git-style edit"; our reading of it,
described here and in EXPERIMENTS.md).

    python3 scripts/reflect/gitedit_run.py --lang zh --constraint rules
    python3 scripts/reflect/gitedit_run.py --lang zh --constraint cases
    python3 scripts/reflect/gitedit_run.py --lang zh --constraint free
    FAKE=1 python3 scripts/reflect/gitedit_run.py --lang en --constraint rules --name fake-git --budget 30

The difference from GEPA (gepa_run.py) is in how the notes change and what the reflector sees, not in the
data, the scores or the budget:

  - one line of versions (a branch), not a pool of candidates: each step starts from HEAD;
  - a change is a commit: a commit message and a unified diff of notes.md (hunks with a few lines of context;
    line numbers are ignored, the context must match). The notes are never rewritten whole, so what is not
    touched stays as it was;
  - the reflector sees the history (git log): every commit tried so far, oldest first, with its message, its
    scores and whether it was kept or reverted (and why); the last five with their diffs. It can so see which
    kinds of change did not help;
  - a commit is kept when it does better than HEAD on the minibatch (as in GEPA) and its mean dev score is at
    least HEAD's; otherwise it is reverted (and stays in the log, marked so).
The loop ends when the budget is spent, after --max-steps commits (40), or after five commits in a row that
could not be applied or checked.

Same as GEPA: training chunks chunks-<lang>-train in an epoch-shuffled order (--minibatch, 3), dev chunks
chunks-<lang>-dev, score AnCast++ comprehensive / 100, budget --budget metric calls (150 zh, 100 en), the
constraint (rules / cases / free) and the checks of core.check_candidate, annotator model r1, reflector
REFLECTOR (core.py).

Output, reflect/<name>/ (name: git-notes-<lang>-<constraint> unless --name):
  versions/<k>.md     version k of the notes (0 = the seed, empty; k = after the k-th kept commit)
  history.json        every commit: message, diff, kept or reverted and why, minibatch and dev scores
  log.md              the history as the reflector sees it
  proposals/          every reflection: prompt, answer, checks
  best.md             HEAD at the end (the kept versions never get worse on dev, so HEAD is the best)
"""
import argparse
import json
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
import gepa_run as G  # noqa: E402

MAX_CHARS = G.TARGETS["notes"]["max_chars"]

PROMPT = """I gave an annotator (a language model) a task description to annotate documents in Uniform Meaning Representation (UMR). One part of it is notes.md below; it is the only part you can change. {desc}

You change notes.md with a commit: a commit message and a unified diff. Below are the current notes.md, the history of the commits tried so far (git log), and chunks of five sentences the annotator annotated with the current notes.md: the sentences, its annotation, the expert gold annotation, and the errors a judge found (check by check: concepts, senses, roles, attributes, named entities, and the document-level temporal, modal and coreference relations).

## notes.md (HEAD, {size} characters)
```
{current}
```

## git log (oldest first)
{history}

## The chunks
{side_info}

## Your task
Write one commit that will make the annotator's annotations of other documents closer to the gold.

Read the annotations and the errors; find the kinds of error that recur and that a change of notes.md can fix (and why the current notes do not prevent them). Read the log: do not try again a change that was reverted unless you change it in a way that answers why it failed.

Do not restate the guidelines: the annotator already has them, and copying, summarising or paraphrasing them adds nothing. Write only what they do not already make the annotator do. {constraint}

notes.md may be at most {max_chars} characters after the commit. Prefer a few changes of high value; keep what works; when a note is wrong or unclear, change it rather than adding a note that contradicts it; delete notes that the log shows did not help.

Answer with a short analysis first (at most 15 lines), then a line "Commit message: ..." (one line), then the diff in one ```diff block (hunks starting with @@; ' ' context lines, '-' removed lines, '+' added lines; to add to an empty file, a hunk "@@ -0,0 +1,N @@" with '+' lines only), and nothing after the block."""

RETRY = """Your commit cannot be used as it is:
{problems}
Write it again without these problems. Answer as before: the short analysis, the line "Commit message: ...", then the diff in one ```diff block."""


# ------------------------------------------------------------------ the diff

def parse_hunks(diff):
    """[(old lines, new lines)] of a unified diff; headers (---, +++, diff --git) are skipped."""
    hunks, cur = [], None
    for line in diff.splitlines():
        if line.startswith(("---", "+++", "diff ", "index ")):
            continue
        if line.startswith("@@"):
            cur = ([], [])
            hunks.append(cur)
            continue
        if cur is None:
            continue
        if line.startswith("+"):
            cur[1].append(line[1:])
        elif line.startswith("-"):
            cur[0].append(line[1:])
        elif line.startswith(" ") or line == "":
            cur[0].append(line[1:])
            cur[1].append(line[1:])
        elif line.startswith("\\"):
            continue
        else:                       # a context line without its leading space
            cur[0].append(line)
            cur[1].append(line)
    return [h for h in hunks if h[0] or h[1]]


def _find(lines, block, start):
    n = len(block)
    norm = [x.strip() for x in block]
    for strict in (True, False):
        for i in range(start, len(lines) - n + 1):
            seg = lines[i:i + n]
            if (seg == block) if strict else ([x.strip() for x in seg] == norm):
                return i
        start = 0
    return -1


def apply_diff(text, diff):
    """(new text, problems). Each hunk's old lines (context and '-') must occur in the text, in order (exactly,
    else up to spaces at the ends of lines); a hunk with no old lines appends its lines at the end."""
    lines = text.splitlines() if text.strip() else []
    hunks = parse_hunks(diff)
    if not hunks:
        return text, ["the diff has no hunks"]
    problems, pos = [], 0
    for k, (old, new) in enumerate(hunks, 1):
        while old and new and old[0].strip() == "" and new[0].strip() == "" and not lines:
            old, new = old[1:], new[1:]
        if not [x for x in old if x.strip()]:
            if lines and lines[-1].strip():
                lines.append("")
            lines += [x for x in new]
            pos = len(lines)
            continue
        i = _find(lines, old, pos)
        if i < 0:
            problems.append("hunk %d does not apply: its context and '-' lines are not in notes.md (%r ...)" % (
                k, " / ".join(x for x in old if x.strip())[:120]))
            continue
        lines[i:i + len(old)] = new
        pos = i + len(new)
    return "\n".join(lines).strip() + "\n", problems


def unified(old, new):
    import difflib
    return "\n".join(difflib.unified_diff(old.splitlines(), new.splitlines(), "a/notes.md", "b/notes.md", lineterm="", n=2))


# ------------------------------------------------------------------ the loop

class Loop:
    def __init__(self, a):
        self.a = a
        self.out = os.path.join(core.PKG, "reflect", a.name)
        for d in ("versions", "proposals"):
            os.makedirs(os.path.join(self.out, d), exist_ok=True)
        self.t = G.TARGETS["notes"]
        self.adapter = G.Adapter(a, self.t)
        self.train = [d["doc"] for d in core.docs("chunks-%s-train" % a.lang)]
        self.dev = [d["doc"] for d in core.docs("chunks-%s-dev" % a.lang)]
        self.calls, self.seen = 0, set()
        self.rng = random.Random(a.seed)
        self.order = []

    def evaluate(self, docs, text, traces=False):
        h = G.text_hash(text)
        self.calls += sum(1 for d in docs if (d, h) not in self.seen)
        self.seen |= {(d, h) for d in docs}
        return self.adapter.evaluate(docs, {"notes": text}, capture_traces=traces)

    def minibatch(self):
        if len(self.order) < self.a.minibatch:
            more = list(self.train)
            self.rng.shuffle(more)
            self.order += more
        mb, self.order = self.order[:self.a.minibatch], self.order[self.a.minibatch:]
        return mb

    def history_text(self, hist):
        if not hist:
            return "(no commits yet)"
        out = []
        for k, c in enumerate(hist):
            head = "commit %d: %s\n  %s; minibatch %s: %.1f -> %.1f%s" % (
                k + 1, c["message"], c["status"], ",".join(c["minibatch"]), c["mb_old"], c["mb_new"],
                ("; dev %.2f -> %.2f" % (c["dev_head"], c["dev_new"])) if c.get("dev_new") is not None else "")
            if k >= len(hist) - 5:
                head += "\n```diff\n%s\n```" % c["diff"]
            else:
                head += "\n  (%d lines added, %d removed)" % (c["added"], c["removed"])
            out.append(head)
        return "\n\n".join(out)

    def propose(self, head, records, hist, n):
        prompt = PROMPT.format(desc=self.t["desc"], size=len(head.strip()), current=head.strip() or "(empty)",
                               history=self.history_text(hist), side_info="\n\n".join(r["feedback"] for r in records),
                               constraint=core.CONSTRAINT[self.a.constraint], max_chars=MAX_CHARS)
        base = os.path.join(self.out, "proposals", "%03d" % n)
        log, answer, problems = {"n": n, "tries": []}, "", []
        new, msg, diff = head, "", ""
        for k in range(3):
            q = prompt if k == 0 else prompt + "\n\n---\n\n" + answer + "\n\n---\n\n" + RETRY.format(
                problems="\n".join("- " + p for p in problems))
            answer = core.reflect_call(q, base + ("" if k == 0 else ".retry%d" % k) + ".md")
            m = re.search(r"^\s*Commit message:\s*(.+)$", answer, re.M)
            msg = m.group(1).strip() if m else "(no message)"
            blocks = re.findall(r"```([\w-]*)\n(.*?)```", answer, re.S)
            tagged = [b for tag, b in blocks if tag == "diff"]
            diff = (tagged or [b for _, b in blocks] or [""])[-1]
            new, problems = apply_diff(head, diff) if diff else (head, ["no ```diff block in the answer"])
            if not problems:
                problems = core.check_candidate(new, self.a.lang, self.a.constraint, MAX_CHARS)
            if not problems and new.strip() == head.strip():
                problems = ["the commit changes nothing"]
            log["tries"].append({"message": msg, "problems": problems})
            if not problems:
                break
        log["ok"] = not problems
        core.write_json(base + ".json", log)
        return (new, msg, diff) if not problems else (None, msg, diff)

    def run(self):
        a = self.a
        state_path = os.path.join(self.out, "history.json")
        state = json.load(open(state_path, encoding="utf-8")) if os.path.exists(state_path) else None
        if state:               # resume: the annotations are on disk, so replaying costs nothing
            hist, versions = state["history"], state["versions"]
            self.rng = random.Random(a.seed)
            self.order = state["order"]
            self.calls, self.seen = state["calls"], {tuple(x) for x in state["seen"]}
        else:
            seed = open(os.path.join(core.PKG, a.seed_file), encoding="utf-8").read() if a.seed_file else ""
            hist, versions = [], [{"text": seed, "dev": None}]
        head = versions[-1]["text"]
        if versions[-1]["dev"] is None:
            ev = self.evaluate(self.dev, head)
            versions[-1]["dev"] = 100 * sum(ev.scores) / len(ev.scores)
            versions[-1]["dev_scores"] = dict(zip(self.dev, [round(100 * x, 2) for x in ev.scores]))
        self.save(hist, versions)
        failed = 0
        while self.calls < a.budget and len(hist) < a.max_steps and failed < 5:
            head, head_dev = versions[-1]["text"], versions[-1]["dev"]
            mb = self.minibatch()
            ev = self.evaluate(mb, head, traces=True)
            recs = self.adapter.make_reflective_dataset({"notes": head}, ev, ["notes"])["notes"]
            new, msg, diff = self.propose(head, recs, hist, len(hist) + 1)
            c = {"message": msg, "diff": diff, "minibatch": mb, "mb_old": 100 * sum(ev.scores) / len(ev.scores),
                 "mb_new": None, "dev_head": head_dev, "dev_new": None, "added": 0, "removed": 0, "calls_before": self.calls}
            if new is None:
                c.update(status="reverted (could not be applied or checked)", mb_new=c["mb_old"])
                hist.append(c)
                self.save(hist, versions)
                failed += 1
                continue
            failed = 0
            real = unified(head, new)
            c["diff"] = real
            c["added"] = sum(1 for x in real.splitlines() if x.startswith("+") and not x.startswith("+++"))
            c["removed"] = sum(1 for x in real.splitlines() if x.startswith("-") and not x.startswith("---"))
            ev2 = self.evaluate(mb, new)
            c["mb_new"] = 100 * sum(ev2.scores) / len(ev2.scores)
            if c["mb_new"] <= c["mb_old"]:
                c["status"] = "reverted (minibatch not better)"
            else:
                ev3 = self.evaluate(self.dev, new)
                c["dev_new"] = 100 * sum(ev3.scores) / len(ev3.scores)
                if c["dev_new"] >= head_dev:
                    c["status"] = "kept (version %d)" % len(versions)
                    versions.append({"text": new, "dev": c["dev_new"], "commit": len(hist) + 1,
                                     "dev_scores": dict(zip(self.dev, [round(100 * x, 2) for x in ev3.scores]))})
                else:
                    c["status"] = "reverted (dev worse)"
            hist.append(c)
            self.save(hist, versions)
            print("commit %d: %s | %s | calls %d/%d" % (len(hist), msg[:70], c["status"], self.calls, a.budget), flush=True)
        self.save(hist, versions)

    def save(self, hist, versions):
        for k, v in enumerate(versions):
            with open(os.path.join(self.out, "versions", "%d.md" % k), "w", encoding="utf-8") as f:
                f.write(v["text"].strip() + "\n")
        with open(os.path.join(self.out, "best.md"), "w", encoding="utf-8") as f:
            f.write(versions[-1]["text"].strip() + "\n")
        core.write_json(os.path.join(self.out, "history.json"), {
            "history": hist, "versions": versions, "order": self.order, "calls": self.calls,
            "seen": sorted(self.seen), "dev_mean": [round(v["dev"], 2) for v in versions if v["dev"] is not None]})
        with open(os.path.join(self.out, "log.md"), "w", encoding="utf-8") as f:
            f.write(self.history_text(hist) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["zh", "en"], required=True)
    ap.add_argument("--constraint", choices=sorted(core.CONSTRAINT), default="rules")
    ap.add_argument("--seed-file", default=None)
    ap.add_argument("--name", default=None)
    ap.add_argument("--budget", type=int, default=None)
    ap.add_argument("--minibatch", type=int, default=3)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-steps", type=int, default=40, help="at most this many commits tried (kept or reverted)")
    a = ap.parse_args()
    a.target = "notes"
    a.name = a.name or "git-notes-%s-%s" % (a.lang, a.constraint)
    a.budget = a.budget or (150 if a.lang == "zh" else 100)
    loop = Loop(a)
    core.write_json(os.path.join(loop.out, "run.json"), {**vars(a), "train": len(loop.train), "dev": len(loop.dev),
                                                         "fake": core.FAKE, "reflector": core.REFLECTOR})
    loop.run()


if __name__ == "__main__":
    main()
