# Task for Codex: add two English test documents to the GPT runs

This is a small follow-up to the UMR annotation experiments you already ran in the folder `umr-codex/`
(three experiments: `experiments/full-gpt-sol`, `full-gpt-terra`, `full-gpt-luna`). Read this file to the end
before you start. Everything in `CODEX_TASK.md` of that folder still applies: the isolation rules, what must
not change, and that you are the operator and never annotate anything yourself.

## What changed and why

The English test set grows from one document to three:

| document | sentences | status |
|---|---|---|
| `en-0005` | 29 | already run; do not run it again |
| `en-0006` | 28 | new |
| `en-0008` | 9 | new |

The texts of `en-0006` and `en-0008` were also in the released training data (`english_umr-0001`, `-0003`).
Those two training files were removed from `resources/training` before the first package was made, so each
text now exists once, in the test set. The training data, the tools, the fixed English examples and every
prompt stay exactly as they were.

## What to run

The nine main conditions (`run.py --conds all`: one-line, specification, full guideline, guideline search,
search + guidance, PropBank, fixed examples, retrieved examples, gold search) on the two new documents,
with each of the three models, six runs each (`p1r1 p2r1 p3r1 p1r2 p2r2 p3r2`):
3 models x 9 conditions x 6 runs x 2 documents = 324 annotation calls. No reflection, no notes conditions,
no other language.

Use the same models, the same reasoning effort (`medium`), the same `codex_system` mode, the same harness
(`lib/harness_codex.py` as it is in your folder now), the same local runtime (`local_exec.py`, `.venv`,
the project-local model catalog) and the same retry rules as in the first campaign. Do not update the Codex
CLI or the model ids for this run; if either has changed since the first campaign, stop and say so in the
report instead of running.

## Steps

1. Work in the existing `umr-codex/` folder of the first campaign (the one that holds `.runtime/`, `.venv/`
   and the finished `experiments/*/runs`). If that folder no longer exists, stop and tell the user: the
   runs must use the same runtime as before.

2. Add the documents. From the folder that holds this file:

       python3 add_en_docs.py /path/to/umr-codex --check
       python3 add_en_docs.py /path/to/umr-codex

   The script copies six files into `materials/full` (gold, input and retrieved examples of the two
   documents) and inserts the two names into `materials/full/design.json` after `"en-0005"`; the old file is
   kept as `design.json.before-en-added`. It refuses to change anything if `english_umr-0001.umr` or `-0003.umr`
   is present in `resources/training/training-clean/english`, or if `fixed-en.md` is not the file the Claude runs
   used. If it refuses, stop and report its message. Do not edit `materials/` in any other way.

3. Check one prompt of each kind before spending calls (no model is called):

       python3 run.py --exp full-gpt-sol --system p1 --run p1r1 --conds g1-spec --docs en-0006 --show | head -40
       python3 run.py --exp full-gpt-sol --system p1 --run p1r1 --conds d2-fewshot-retr --docs en-0008 --show | grep -c "Example"

   The first must end with the 28 sentences of en-0006; the second must show examples. Neither prompt may
   contain text from `materials/full/data/gold/`.

4. Run the harness selftest and the isolation check you used before (`verify_isolation.py`,
   `test_local_runtime.py`), then start the main script for English only, for each experiment, the way you
   started the scripts in the first campaign (through `local_exec.py`, with the shared concurrency cap):

       bash experiments/full-gpt-sol/run_main.sh en
       bash experiments/full-gpt-terra/run_main.sh en
       bash experiments/full-gpt-luna/run_main.sh en

   `run_main.sh` reads the documents from `design.json` and skips every document that already has an output,
   so `en-0005` is not run again and the script can be restarted as it is.

5. When the three scripts have finished, check that nothing but the new documents was written:
   every new file under `experiments/*/runs` must be named `en-0006.*` or `en-0008.*`.
   Incomplete or failed answers stay as they are (`*.failed.json`); do not repair or replace them.
   Do not run the scoring scripts: scoring is done by the user's side with the same scorer for all models.

6. Write `EN_ADDED_REPORT.md` in `umr-codex/`: the model ids and CLI version used, whether they are the same
   as in the first campaign, the number of finished and failed annotations per experiment, anything unusual,
   and add an entry at the top of `CHANGES.md` (even if nothing but `materials/` changed).

7. Pack the results:

       python3 pack_en_added.py /path/to/umr-codex

   It writes `umr-gpt-en-added.zip` next to the folder (outputs of the two documents, logs, configs, the
   report; no credentials, no runtime files) and prints the counts. 108 annotations per experiment are
   expected. Give the user the path of the zip.
