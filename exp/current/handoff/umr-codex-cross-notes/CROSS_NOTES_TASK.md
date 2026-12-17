# Task for Codex: GPT-6.2 sol's notes read by terra and luna

This is a follow-up to the UMR annotation experiments you ran in the folder `umr-codex/`
(`experiments/full-gpt-sol`, `full-gpt-terra`, `full-gpt-luna`). Read this file to the end before you start.
Everything in `CODEX_TASK.md` of that folder still applies: the isolation rules, what must not change, and
that you are the operator and never annotate anything yourself.

## What is asked and why

In the reflection study each annotator model read notes that the reflector (GPT-6.2 astra) wrote from that
annotator's own practice runs. The question now is how much of a set of notes depends on the annotator it was
written for: the notes written for **GPT-6.2 sol** are given, unchanged, to **GPT-6.1 terra** and
**GPT-6 luna**, on the same 15 Chinese test documents and the same base as before (specification, PropBank
lookup, guideline search). No reflection is run and no notes are written or edited.

Eight of sol's sets of notes are used (the same eight on the Claude side, for Sonnet and Haiku):

| set of `experiments/full-gpt-sol/reflection2/` | condition |
|---|---|
| `read-g050a/r1` | `x-sol-read-g050a-r1` |
| `read-n527/r1` | `x-sol-read-n527-r1` |
| `diff-g050a/r1` | `x-sol-diff-g050a-r1` |
| `diff-g050a/r3-rw` | `x-sol-diff-g050a-r3-rw` |
| `diff-n527/r1` | `x-sol-diff-n527-r1` |
| `diff-n527/r3-git` | `x-sol-diff-n527-r3-git` |
| `diff-n527/r3-rw` | `x-sol-diff-n527-r3-rw` |
| `gepa-n527/final` | `x-sol-gepa-n527-final` |

2 models x 8 sets x 6 runs (`p1r1 p2r1 p3r1 p1r2 p2r2 p3r2`) x 15 documents = 1440 annotation calls.
sol itself is not run again: its own scores with these notes already exist.

Use the same models, the same reasoning effort (`medium`), the same `codex_system` mode, the same harness
(`lib/harness_codex.py` as it is in your folder now), the same local runtime (`local_exec.py`, `.venv`, the
project-local model catalog) and the same retry rules as in the reflection campaign. Do not update the Codex
CLI or the model ids for this run. If either has changed since then, say so in the report; if the models are
no longer available under the same ids, stop and tell the user instead of running.

## Steps

1. Work in the existing `umr-codex/` folder (the one that holds `.runtime/`, `.venv/`, the finished
   `experiments/*/runs` and `experiments/full-gpt-sol/reflection2`). If that folder no longer exists, stop
   and tell the user: the runs must use the same runtime and sol's notes as they were written.

2. Prepare the folder. From the folder that holds this file:

       python3 add_cross_notes.py /path/to/umr-codex --check
       python3 add_cross_notes.py /path/to/umr-codex

   The script
   - checks that the eight `notes.md` files of sol are byte-identical to the copies the user's side scored
     (SHA-256). If one is missing or differs it changes nothing; stop and report its message. Do not
     regenerate, repair or edit notes;
   - adds three lines to `run.py` so that a condition with `"notes_from": "full-gpt-sol"` reads its notes from
     that experiment's `reflection2/` folder instead of the running experiment's own (the old file is kept as
     `run.py.before-cross-notes`). If your `run.py` no longer holds the expected line, the script changes
     nothing: make the equivalent change by hand, keep every other line as it is, and describe it in the report;
   - adds the eight conditions `x-sol-*` to `materials/full/design.json` (the old file is kept as
     `design.json.before-cross-notes`). Do not edit `materials/` in any other way;
   - copies `run_cross.sh` into `experiments/full-gpt-terra` and `experiments/full-gpt-luna`.

3. Check one prompt before spending calls (no model is called):

       python3 run.py --exp full-gpt-terra --system p1 --run p1r1 --conds x-sol-read-g050a-r1 --docs zh-0021 --show > /tmp/x.txt
       grep -n "## Your notes" /tmp/x.txt

   The text after `## Your notes` must be `experiments/full-gpt-sol/reflection2/read-g050a/r1/notes.md`,
   word for word, and the prompt must not contain text from `materials/full/data/gold/`. Apart from the notes,
   the prompt must be the one terra got for `n-read-g050a-r1` in the reflection campaign.

4. Run the harness selftest and the isolation check you used before (`verify_isolation.py`,
   `test_local_runtime.py`), then start the script for each of the two experiments, the way you started the
   scripts before (through `local_exec.py`, with the shared concurrency cap):

       JOBS=<your cap> bash experiments/full-gpt-terra/run_cross.sh sol
       JOBS=<your cap> bash experiments/full-gpt-luna/run_cross.sh sol

   `run_cross.sh` runs the eight conditions for the three system prompts, two runs each, writes to
   `experiments/<exp>/runs/x-sol-*/` and logs to `logs/cross-sol.log` and `logs/driver.log`. Finished
   documents are skipped, so after an interruption start it again as it is. Do not start it for
   `full-gpt-sol`.

5. When both scripts have finished, check that nothing but `runs/x-sol-*` was written under the two
   experiments (besides the logs). Incomplete or failed answers stay as they are (`*.failed.json`, answers
   kept with a problem); do not repair or replace them, and do not run an annotation again by hand to get a
   better one. Do not run the scoring scripts: scoring is done on the user's side with the same scorer for
   all models.

6. Write `CROSS_NOTES_REPORT.md` in `umr-codex/`: the model ids and CLI version used and whether they are the
   same as in the reflection campaign, the number of finished, incomplete and failed annotations per
   experiment, any interruption and how it was resumed, any change you had to make by hand, and anything
   unusual. Add an entry at the top of `CHANGES.md`.

7. Pack the results:

       python3 pack_cross.py /path/to/umr-codex

   It writes `umr-gpt-cross-notes.zip` next to the folder (the outputs of `runs/x-sol-*`, the two logs,
   configs, `run.py`, `design.json` and the report; no credentials, no runtime files) and prints the counts:
   720 annotations per experiment are expected. Give the user the path of the zip.

## What must not happen

- No notes are written, edited or regenerated, and no reflection script is started.
- No condition other than the eight `x-sol-*` is run, and no document outside the 15 Chinese test documents.
- Nothing under `experiments/*/runs/` that existed before this task is changed or deleted.
- The gold annotations of the test documents (`materials/full/data/gold/`) are never shown to a model.
