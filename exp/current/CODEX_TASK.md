# Task for Codex: rerun the UMR annotation experiments with three GPT models

You are in the folder `umr-codex/` (a copy of `exp/current` of the research repository). Work only inside it.
Read this file to the end before you start. `README.md` (Chinese) describes the experiment design in detail;
`experiments/full-gpt-sol/README.md` describes the run scripts.

## Goal

An experiment on annotating whole documents with Uniform Meaning Representation (UMR) was run with Claude
Sonnet 5.5. Run exactly the same experiment with three GPT models, each as its own experiment folder:

| folder | model |
|---|---|
| `experiments/full-gpt-sol/` | GPT 6.2 sol |
| `experiments/full-gpt-terra/` | the latest GPT terra |
| `experiments/full-gpt-luna/` | the latest GPT luna |

A fourth model, **the newest GPT astra**, is used in all three experiments as the *reflector*: in the reflection
experiments it compares the annotations with the gold and writes the notes (see "The reflection experiments" below).
It never annotates.

Every annotation is ONE non-interactive model call made by `run.py` through `codex exec` (a separate, fresh
Codex process with no tools except ours). You, the Codex session reading this, are the operator: you install,
check, start the scripts, watch them, score, and pack the results. You never annotate anything yourself, never
edit a model's output or notes, and never answer in place of a call that failed.

Every condition is run 6 times: under each of the 3 system prompts (`prompts/system/p1.md`, `p2.md`, `p3.md`),
2 runs each, named `p1r1 p2r1 p3r1 p1r2 p2r2 p3r2`. This is required (standard deviations); do not reduce it.

## What must not change

The results must be comparable with the Claude runs. Do NOT change:

- `prompts/`, `materials/`, `resources/` (texts, documents, conditions, examples, practice documents);
- `tools/` and `mcp_tools.py` (the search logic and the tool descriptions);
- `run.py`'s prompt construction (`task()`), its checks and retries; the prompts and the procedure of `reflect.py` and
  `reflect2.py`;
- scoring: `score.py`, `score_fine.py`, `search_log.py`, `notes_report.py`, `notes2_report.py`, `lib/scoring.py`, `lib/umrdoc.py`,
  `lib/autoalign.py`, `judges/`, `vendor/`;
- reasoning effort `medium`, one call per document, the timeout, the number of runs.

What you MAY change: `lib/harness_codex.py` (the only file that knows the Codex CLI; fix it until the selftest
passes), the three `config.json` (model ids, `codex_system`), and the run scripts' parallelism (`JOBS`, `PAR`).
If anything else has to change to make things work, make the smallest change and write it down.

**Write every change, however small, into `CHANGES.md`** at the top (file, what, why, and whether it can affect
results). If you changed nothing but the model ids, say so there.

## Isolation rules

- The annotating model must never see `materials/full/data/gold/`, `materials/full/reflection/gold/` or any
  test-set gold, except through the prompts our scripts build (`reflect.py` and `reflect2.py` show practice gold to the model by
  design; nothing else does). Never paste gold into a prompt, a config or an instruction file.
- Each call runs in an empty temporary folder, with command execution switched off, and `lib/harness_codex.py`
  rejects any answer during which the model used a tool other than ours ("forbidden tool use"). Do not weaken
  this. If such errors appear in the logs, the shell is not really switched off: stop and fix the flags.
- If `~/.codex/AGENTS.md` (or `$CODEX_HOME/AGENTS.md`) exists, its text might reach the annotating model:
  move it away for the duration of the runs and restore it afterwards (the selftest warns about it).
- Do not run anything in this folder with web access tools on behalf of the annotating model.

## Setup

Linux, macOS or WSL (the scripts are bash; the harness uses POSIX process groups).

```bash
python3 -m venv .venv && . .venv/bin/activate          # optional
pip install -r requirements.txt                         # penman, numpy, pyyaml, dspy
perl -v                                                 # juːmæʧ (vendor/umrtools/compare_umr.pl) needs perl, no extra modules
```

- `vendor/` holds AnCast++ (`vendor/umrancast`) and umrtools; nothing else to install for scoring.
- The GEPA method of `reflect2.py` imports `dspy.lm15`; it was written for **dspy 3.5.0**. If `pip` gives another
  version and `python3 -c "from dspy import lm15"` fails, install `dspy==3.5.0`.
- If you use a venv, run the scripts with it active (they call `python3`; or set `PYTHON=/path/to/python`).

Checks that make no model call (all must work):

```bash
python3 run.py --exp full-gpt-sol --system p1 --conds g1-spec --docs zh-0028 --show | head -30
python3 reflect2.py --exp full-gpt-sol --show read g050a | tail -25
python3 codex_status.py --exp full-gpt-sol
```

## Step 0: model ids

`"model"` in the three `experiments/full-gpt-*/config.json` is `"<FILL IN>"`; nothing runs until it is filled in.
`"_model_guess"` is an unverified guess. Find the exact ids your `codex` accepts (`codex --help`, the model list
/ picker of the CLI, its documentation) for: GPT 6.2 sol; the latest terra; the latest luna. Put them into
`"model"`. If "latest terra/luna" is ambiguous, take the newest generally available one and say which in
`RUN_REPORT.md`.

Each `config.json` also has `"reflector": {"model": "<FILL IN>", "effort": "medium"}`: put the id of **the newest
GPT astra** there, the same id in all three files. The reflector's prompts are long (up to about 320,000 characters:
several documents, each with two annotations, the gold and two lists of differences); if astra cannot take that,
stop and report, do not shorten anything. If a model does not offer reasoning effort `medium`, stop and report rather than silently
using another level.

## Step 1: selftest of the harness

```bash
python3 lib/harness_codex.py --selftest --model <id of sol>
```

It prints the `codex exec` command it uses and makes five tiny calls: one per way of giving the system prompt,
one that asks the model to run a shell command and read a file (it must be unable to), one that must call our
MCP tool `search_guidelines` (verified from the MCP server's own call log). `lib/harness_codex.py` was written
without a Codex CLI at hand: its assumptions A1 to A8 are listed at its top. Where your CLI differs (flag
names, config keys, event format), correct that file, and only that file, until the selftest prints
`SELFTEST PASSED`. Requirements that must hold in the end:

1. the model has no shell, no file access, no web search, no other MCP servers, no skills/plugins/memories;
2. our tools are available without an approval prompt when a condition has tools, and only those tools;
3. the answer is the model's final message, complete;
4. errors of rate limits keep their wording (run.py waits on "limit", "rate", "overloaded", "429", "529").

Then choose `"codex_system"` for all three `config.json`, the SAME value in all three: the first of
`instructions_file`, `developer`, `prepend` that passed the selftest (in that order of preference:
`instructions_file` replaces Codex's own coding-agent instructions and is closest to how the Claude runs got
their system prompt; with the other two, Codex's built-in instructions remain in the context). Record the
choice in `RUN_REPORT.md`. Run the selftest for the other two models and for astra as well.

## Step 2: smoke run

```bash
python3 run.py --exp full-gpt-sol --system p1 --run smoke --conds g1-spec --docs zh-0028
python3 run.py --exp full-gpt-sol --system p1 --run smoke --conds g3-search --docs zh-0028
cat experiments/full-gpt-sol/runs/g1-spec/smoke/zh-0028.meta.json
cat experiments/full-gpt-sol/runs/g3-search/smoke/zh-0028.meta.json
```

Expect: `"problem": null`, all sentences found, relations > 0, output tokens present; for `g3-search`
`"lookups"` greater than 0 and a `zh-0028.calls.jsonl` next to it. Look at `zh-0028.raw.txt` once to see that it
is a complete annotation. Then delete the smoke runs (otherwise they are scored as a run):

```bash
rm -rf experiments/full-gpt-*/runs/*/smoke
```

## The reflection experiments (second design): what happens and why

Chinese only. Question: does a list of *notes*, written from practice documents that have a gold annotation, make
the annotator better on other documents, and how does that depend on how many practice sentences were used and on
how the notes are written? Roles:

- the **annotator** is the experiment's model (sol, terra or luna). It always works with the specification, the
  PropBank lookup and the guideline search (`propbank_lookup`, `search_guidelines`); notes, when there are any, come
  after the specification.
- the **reflector** is astra (`config.json` `"reflector"`). It sees the practice documents, the annotator's
  annotations, the gold and a list of every difference, has the same two tools, and writes the notes. It decides
  itself whether a point is written as a general rule or as a recorded case.

Procedure (`reflect2.py`, started by `run_reflection2.sh`):

1. **Base.** The annotator annotates all 18 practice documents (527 sentences) twice without notes
   (`reflection2/base/run1`, `run2`: 36 annotations). Every method below reuses these.
2. **Groups** (`materials/full/reflection2/groups.json`, fixed): two random groups of about 50 sentences (`g050a`,
   `g050b`), two of about 100 (`g100a`, `g100b`), the first 200 sentences (`n200`), all 527 (`n527`).
3. **Methods**, each on its group only:
   - `read`: the reflector reads the group's documents with their gold (no annotations) and writes the notes. One
     round (`read-<group>/r1`).
   - `diff`: round 1: the reflector gets, per document, BOTH base annotations, the gold and both lists of
     differences, summarizes the errors and writes the notes (`diff-<group>/r1`). The annotator then annotates the
     group twice with these notes. Round 2 is done in two ways from the same round-1 notes: `r2-git` (the reflector
     proposes edits: modify / add / delete single lines, applied by the script; the notes are never rewritten as a
     whole) and `r2-rw` (the reflector rewrites the whole list). Each line gets a round 3 (`r3-git`, `r3-rw`) ONLY
     IF its round-2 notes scored higher on the group than the round-1 notes; otherwise the log says "no round 3".
   - `gepa`: DSPy's GEPA with the library's defaults, on all 527 sentences only (`gepa-n527/final`). The annotator
     answers through our own prompt; the reflection LM is astra; the feedback of an annotation is its AnCast++
     scores, the list of differences and the fine-grained scores. Budget: 126 metric calls (comparable with three
     rounds of a diff line).
   After every round the group is annotated twice with the new notes (`<variant>/<notes>/train.json`, with the
   score of the two base annotations as `mean_without_notes`): that is the measure of fit on the practice group.
4. **Test** (`run_notes2_test.sh`): the 15 Chinese test documents with every set of notes that exists (conditions
   `n-read-*`, `n-diff-*`, `n-gepa-n527`) and without notes on the same base (`r0-spec-pb-search`), 6 runs each.

A group's material is given to the reflector in as few calls as fit (about 300,000 characters of material per
call); larger groups take several calls in a row, the notes carried from one to the next. You do not choose any of
this; it is in the script.

`run_reflection.sh` and `run_notes_test.sh` are an EARLIER design (progressive stages, the annotator reflecting on
itself; 64 sets of notes, 5,760 test calls per model). They are **not required**. Run them only if you are asked to.

## Step 3: the full runs

Per model, in this order (or `experiments/<exp>/run_all.sh`, which does all of it and the scoring):

```bash
experiments/full-gpt-sol/run_main.sh             # 1. main conditions, all languages, 6 runs
experiments/full-gpt-sol/run_reflection2.sh      # 2. reflection: base annotations, then the notes (reflector: astra)
experiments/full-gpt-sol/run_notes2_test.sh      # 3. the Chinese test documents with every set of notes, 6 runs
```

The three models are independent and may run at the same time (separate folders). Start long scripts with
`nohup ... &` and poll; they take many hours.

- All scripts are resumable: finished documents, reflection steps and evaluations are skipped. After any
  interruption start the same script again. A script refuses to start while a copy of it is running for the same
  experiment; never start a second `reflect2.py` for the same method and group by hand.
- `run_reflection2.sh` exits with code 2 if something did not finish (`logs/reflect2-<method>-<group>.log` says
  why); start it again to resume from the last step.
- Parallelism: `JOBS` (default 6 calls at a time in `run_main.sh` and `run_notes2_test.sh`), `PAR` (default 3
  variants at a time in `run_reflection2.sh`; each variant annotates 4 documents at a time). Raise or lower as your
  rate limits allow; it does not affect results.
- Rate limits: a call whose error mentions a limit waits 10 minutes and retries, for up to 12 hours, without
  using up an attempt. Watch `logs/main.log`: if the same non-transient error repeats (for example a context
  window error worded with "limit"), stop and look instead of waiting.
- A document gets up to 3 attempts; an incomplete answer (missing sentences, no document-level relations, or an
  annotation the scorer cannot read at all: it is scored against itself, no gold involved) is
  kept with `"problem"` set if no attempt was clean; no answer at all leaves `<doc>.failed.json`. Rerunning the
  script retries the documents that have no `.umr`. Do not repair outputs by hand.
- `g2-full-ctx` puts the complete guidelines into the prompt (about 360,000 characters). If a model cannot
  take it, leave the failures and report them; do not shorten the prompt.
- GEPA's reflection prompt comes from the dspy library and asks for a JSON object; if `logs/reflect2-gepa-n527.log`
  shows that astra's answers cannot be parsed, report it (do not edit the prompt).
- No git commits are needed or made by the scripts.

### Expected counts (per model)

Documents: 23 (zh 15, en 1, cs 4, arp 2, nv 1). Main conditions: 9 (`g0-oneline`, `g1-spec`, `g2-full-ctx`,
`g3-search`, `g3-search-guide`, `l1-propbank`, `d1-fewshot-fixed`, `d2-fewshot-retr`, `d3-gold-search`);
`l1-propbank` only for zh and en.

| | per run | x 6 runs |
|---|---|---|
| main, zh (15 docs x 9 conditions) | 135 | 810 |
| main, en (1 x 9) | 9 | 54 |
| main, cs (4 x 8) | 32 | 192 |
| main, arp (2 x 8) | 16 | 96 |
| main, nv (1 x 8) | 8 | 48 |
| **main, total** | **200** | **1200** |
| `r0-spec-pb-search` (15 zh docs) | 15 | 90 |
| notes conditions, second design (19 to 31 sets of notes x 15 zh docs) | 285 to 465 | 1710 to 2790 |

Reflection: 36 base annotations; 13 variants (`read-<group>` and `diff-<group>` for the six groups, `gepa-n527`),
each ends with `reflection2/<variant>/info.json`. Sets of notes: 6 from read, 18 to 30 from diff (`r1`, `r2-git`,
`r2-rw` always; `r3-git`, `r3-rw` only after an improvement), 1 from GEPA. Annotations made while reflecting: up to
about 740 by the annotator; reflector calls: roughly 60 to 150 (the large groups take several calls per round).

Check at any time, and before you finish:

```bash
python3 codex_status.py --exp full-gpt-sol            # --missing lists what is absent
```

The target is `1200 of 1200` (main), `36 of 36 annotations without notes, 13 of 13 variants finished`
(reflection2), and for notes2 every run it asks for (the number depends on how many third rounds there were).

## Step 4: scoring

Per model, after the runs (also safe to run on partial results):

```bash
python3 score.py --exp full-gpt-sol          > /dev/null    # analysis/scores.md, scores.json (AnCast++, juːmæʧ)
python3 score_fine.py --exp full-gpt-sol     > /dev/null    # analysis/fine.md, fine.json
python3 search_log.py --exp full-gpt-sol     > /dev/null    # analysis/search_log.md (after score.py)
python3 notes2_report.py --exp full-gpt-sol                 # analysis/notes2.md (after score.py)
```

`analysis/scores.md` starts with a fixed heading that names Claude Sonnet 5.5; that heading is only a label in
`score.py`: leave the script alone and mention in `RUN_REPORT.md` that the heading is wrong for these folders.
Gold files are read only by these scoring scripts and by `reflect.py` / `reflect2.py`.

## Step 5: what to deliver

One zip, `umr-gpt-results.zip`, containing:

- `experiments/full-gpt-sol/`, `experiments/full-gpt-terra/`, `experiments/full-gpt-luna/` complete (`config.json`,
  `runs/`, `reflection2/`, `analysis/`, `logs/`);
- `lib/harness_codex.py` as you ran it;
- `CHANGES.md`;
- `RUN_REPORT.md`, short: the exact model ids (annotators and the reflector) and `codex --version`; `codex_system`; start and end dates; the
  output of `codex_status.py` for the three experiments; for every diff variant whether a third round was made; every failure or `.failed.json` and what was done about
  it; anything skipped or deviating from this file; observations that matter for comparing with the Claude runs
  (for example rejected "forbidden tool use" attempts, context-window failures, rate-limit stalls).

```bash
zip -r umr-gpt-results.zip experiments/full-gpt-sol experiments/full-gpt-terra experiments/full-gpt-luna \
    lib/harness_codex.py CHANGES.md RUN_REPORT.md -x '*/__pycache__/*' '*.pid'
```

If something blocks you (a model id cannot be found, the selftest cannot be made to pass, a model rejects the
effort level), stop and report it instead of substituting something else.
