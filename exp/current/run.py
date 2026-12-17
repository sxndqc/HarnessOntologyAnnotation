"""Run the conditions of an experiment (experiments/<name>/config.json) with the claude CLI, subscription login.
(With "harness": "codex exec" in config.json the call goes to the Codex CLI instead: lib/harness_codex.py.)

    python3 run.py --exp full-sonnet --system p1 --conds g1-spec,g3-search [--docs zh-0029] [--run name] [--jobs 6] [--show]

The system prompt is one of prompts/system/ (p1, p2, p3: three different wordings; everything after it is the same
in all runs). One run = one document in one prompt, instruction, the guideline of
the condition (the specification sheet or the full guidelines), the condition's extra material (gold examples), one paragraph on the tools, the search guide, the output format, the document. The model has no
built-in tool, no settings, no project files; lookups go through mcp_tools.py. The texts of the prompt are in
prompts/, the material in resources/ (both shared by all experiments); the documents, the per-document material
(prepared/) and the output are in the experiment folder. Output:
runs/<condition>/<run>/<doc>.raw.txt, .umr, .meta.json, .calls.jsonl.
"""
import argparse
import json
import os
import subprocess
import sys
import shutil
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import expdir  # noqa: E402
import umrdoc  # noqa: E402

EXP = expdir.pick()
CONFIG = expdir.config(EXP)
MAT = expdir.materials(EXP)          # the documents and the prepared examples
LANG = {"zh": "Chinese", "en": "English", "cs": "Czech", "arp": "Arapaho", "nv": "Navajo"}
LOCK = threading.Lock()


def say(*a):
    with LOCK:
        print(time.strftime("%H:%M:%S"), *a, flush=True)


def read(*parts):
    return open(os.path.join(*parts), encoding="utf-8").read().strip()


def task(cond, doc, notes=None):
    parts = [read(HERE, "prompts", "instruction.md")]
    if cond["guideline"] == "oneline":
        parts.append("## Guidelines\n\n" + read(HERE, "resources", "guidelines", "umr_guidelines_oneline.md"))
    elif cond["guideline"] == "spec":
        parts.append("## Specification\n\n" + read(HERE, "resources", "umr_specification.md"))
    else:
        parts.append("## Guidelines\n\n" + read(HERE, "resources", "guidelines-revised", "umr_guidelines.md"))
    extra = cond.get("extra")
    if extra in ("fewshot-fixed", "fewshot-retr"):
        f = "fixed-%s.md" % doc["lang"] if extra == "fewshot-fixed" else "retr-%s.md" % doc["name"]
        parts.append("## Examples\n\nGold UMR annotations of other sentences, and of one short passage with its "
                     "document-level relations. Annotate the document the way they are annotated.\n\n" + read(MAT, "prepared", "fewshot", f))
    if extra == "notes":
        if notes is None:                             # a test run: the notes this model wrote (reflect.py)
            if cond.get("notes_from"):                # the notes written for another annotator model (its experiment)
                notes = read(os.path.dirname(EXP), cond["notes_from"], "reflection2", *cond["notes"].split("/"), "notes.md")
            else:
                notes = read(EXP, cond.get("notes_root", "reflection"), *cond["notes"].split("/"), "notes.md")
        if notes.strip():
            parts.append("## Your notes\n\nNotes you wrote for yourself while practising on other documents with their gold "
                         "annotation. Annotate by the specification and by these notes.\n\n" + notes.strip())
    tools = cond.get("tools") or []
    if tools:
        both = os.path.join(HERE, "prompts", "tools", "+".join(tools) + ".md")      # one text for a set of tools, if written
        text = read(both) if len(tools) > 1 and os.path.exists(both) else "\n\n".join(read(HERE, "prompts", "tools", t + ".md") for t in tools)
        if cond.get("search_guide"):
            text += "\n\n" + read(HERE, "prompts", "search_guide.md")
        parts.append("## Tools\n\n" + text)
    parts.append(read(HERE, "prompts", "output_format.md"))
    parts.append("## Input\n\nLanguage: %s\nDocument: %s (%d sentences)\n\nThe document, one sentence per line: the sentence "
                 "number, a tab, then its words separated by spaces.\n\n%s" % (
                     LANG[doc["lang"]], doc["name"], len(doc["sents"]), umrdoc.input_lines(doc)))
    return "\n\n".join(parts) + "\n"


def check(doc, text):
    if not text.strip():
        return "no answer", {}
    _, report = umrdoc.parse_answer(doc, text)
    if report["sentences_found"] < report["sentences"]:
        return "%d of %d sentences" % (report["sentences_found"], report["sentences"]), report
    if report["relations"] == 0:
        return "no document-level relations", report
    if not readable(doc, text):
        return "the scorer cannot read the annotation", report
    return None, report


def readable(doc, text):
    """Whether AnCast++ can read the annotation at all: it is scored against itself (no gold is involved). An answer
    whose graphs are malformed throughout scores 0 against anything; such an answer is asked for again."""
    import scoring
    work = tempfile.mkdtemp(prefix="r4c-")
    try:
        p = os.path.join(work, "a.umr")
        open(p, "w", encoding="utf-8").write(umrdoc.parse_answer(doc, text)[0])
        return ((scoring.ancast(p, p).get("doc") or {}).get("comp") or 0.0) >= 50
    except Exception:
        return True                       # the check itself failed: do not hold it against the answer
    finally:
        shutil.rmtree(work, ignore_errors=True)


def call(prompt, tools, log, doc_path, timeout, system, model=None, effort=None):
    if CONFIG.get("harness", "claude -p") == "codex exec":       # the Codex CLI: everything about it is in lib/harness_codex.py
        import harness_codex
        cfg = dict(CONFIG, model=model or CONFIG["model"], effort=effort or CONFIG["effort"])
        return harness_codex.call(prompt, tools, log, doc_path, timeout, read(HERE, "prompts", "system", system + ".md"), cfg)
    work = tempfile.mkdtemp(prefix="r4-")
    cmd = ["claude", "-p", "--model", model or CONFIG["model"], "--effort", effort or CONFIG["effort"], "--tools", "",
           "--strict-mcp-config", "--setting-sources", "", "--output-format", "json",
           "--system-prompt", read(HERE, "prompts", "system", system + ".md")]
    if tools:
        cfg = os.path.join(work, "mcp.json")
        json.dump({"mcpServers": {"umr": {"command": sys.executable, "args": [
            os.path.join(HERE, "mcp_tools.py"), "--tools", ",".join(tools), "--log", log, "--skip-texts", doc_path]}}}, open(cfg, "w"))
        cmd += ["--mcp-config", cfg, "--allowedTools"] + ["mcp__umr__" + t for t in tools]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=timeout, cwd=work)
        out = r.stdout
    except subprocess.TimeoutExpired:
        return None, {"error": "timeout after %d s" % timeout, "seconds": time.time() - t0}
    try:
        j = json.loads(out)
    except ValueError:
        return None, {"error": "no JSON: " + (out or r.stderr)[-300:], "seconds": time.time() - t0}
    usage = j.get("usage", {})
    meta = {"seconds": round(time.time() - t0, 1), "turns": j.get("num_turns"), "stop": j.get("stop_reason"),
            "list_cost_usd": j.get("total_cost_usd"), "served": list((j.get("modelUsage") or {}).keys()),
            "usage": {k: usage.get(k) for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")},
            "thinking_tokens": (usage.get("output_tokens_details") or {}).get("thinking_tokens")}
    if j.get("is_error"):
        meta["error"] = str(j.get("result"))[:300]
        return None, meta
    return j.get("result") or "", meta


def one(job):
    cond, run, name, redo, system = job
    if os.path.exists(os.path.join(EXP, "logs", "STOPPED")):      # usage_guard.py: the usage limit was reached
        return
    out_dir = os.path.join(EXP, "runs", cond["name"], run)
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, name)
    if os.path.exists(base + ".umr") and not redo:
        return
    doc_path = os.path.join(MAT, "data", "input", name + ".txt")
    doc = umrdoc.load_blind(doc_path)
    prompt = task(cond, doc)
    tools = cond.get("tools") or []
    log = base + ".calls.jsonl"
    attempts, best = [], None
    attempt, waits = 0, 0
    while attempt < 3:
        attempt += 1
        if os.path.exists(os.path.join(EXP, "logs", "STOPPED")):
            break
        if os.path.exists(log):
            os.remove(log)
        text, meta = call(prompt, tools, log, doc_path, 3600, system)
        problem = meta.get("error")
        if text is not None:
            problem, report = check(doc, text)
        attempts.append({"problem": problem, **meta})
        if text is not None and (best is None or problem is None):
            best = (text, meta, problem)
        if problem is None:
            break
        say("%s %s %s attempt %d: %s" % (cond["name"], run, name, attempt, problem))
        if meta.get("error") and any(w in str(meta["error"]).lower() for w in ("limit", "overloaded", "rate", "429", "529")):
            # a rate limit of a short window, or an overloaded service: wait and try again without using up an attempt
            # (for up to twelve hours); usage_guard.py decides when the weekly limit of the experiment is reached
            waits += 1
            if waits <= 72:
                attempt -= 1
                attempts.pop()
            time.sleep(600)
    if best is None:
        json.dump({"doc": name, "attempts": attempts}, open(base + ".failed.json", "w"), ensure_ascii=False, indent=1)
        say("%s %s %s: NO ANSWER" % (cond["name"], run, name))
        return
    text, meta, problem = best
    open(base + ".raw.txt", "w", encoding="utf-8").write(text)
    umr, report = umrdoc.parse_answer(doc, text)
    open(base + ".umr", "w", encoding="utf-8").write(umr)
    calls = [json.loads(l) for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
    json.dump({"doc": name, "condition": cond["name"], "run": run, "model": CONFIG["model"], "effort": CONFIG["effort"],
               "harness": CONFIG.get("harness", "claude -p"), "system_prompt": system, "prompt_chars": len(prompt), "problem": problem, "lookups": len(calls),
               "parse": {k: report[k] for k in ("sentences", "sentences_found", "relations")}, "parse_problems": report["problems"],
               "attempts": len(attempts), **meta}, open(base + ".meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if os.path.exists(base + ".failed.json"):
        os.remove(base + ".failed.json")
    say("%s %s %s: %d/%d sentences, %d relations, %d lookups, %.0f min, %s out tokens%s" % (
        cond["name"], run, name, report["sentences_found"], report["sentences"], report["relations"], len(calls),
        meta["seconds"] / 60, meta["usage"]["output_tokens"], " (%s)" % problem if problem else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", help="the experiment folder under experiments/")
    ap.add_argument("--conds", required=True)
    ap.add_argument("--docs", default="")
    ap.add_argument("--system", required=True, choices=sorted(f[:-3] for f in os.listdir(os.path.join(HERE, "prompts", "system"))),
                    help="which system prompt of prompts/system/; the run is named after it unless --run is given")
    ap.add_argument("--run", default="")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--show", action="store_true", help="print the first prompt and stop")
    a = ap.parse_args()
    want = a.conds.split(",")
    conds = [c for c in CONFIG["conditions"] if c["name"] in want or (want == ["all"] and not c.get("baseline") and c.get("extra") != "notes")
             or (want == ["notes"] and c.get("extra") == "notes")]
    names = a.docs.split(",") if a.docs else CONFIG["docs"]
    if a.show:
        print(task(conds[0], umrdoc.load_blind(os.path.join(MAT, "data", "input", names[0] + ".txt"))))
        return
    if os.path.exists(os.path.join(EXP, "logs", "STOPPED")):
        raise SystemExit("logs/STOPPED exists (usage limit reached): remove it to run again")
    jobs = [(c, a.run or a.system, n, a.redo, a.system) for c in conds for n in names
            if n.split("-")[0] in c.get("langs", LANG)]          # a condition may be limited to some languages
    say("%d runs, %d at a time" % (len(jobs), a.jobs))
    with ThreadPoolExecutor(a.jobs) as pool:
        list(pool.map(one, jobs))
    say("done")


if __name__ == "__main__":
    main()
