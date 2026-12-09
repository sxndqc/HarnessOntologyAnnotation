# full-gpt-terra: the material `materials/full` with the latest GPT terra through the Codex CLI

The same documents, conditions, prompts, tools and scoring as `experiments/full-sonnet` (Claude Sonnet 5.5); only the
model and the harness differ (`codex exec`, see `lib/harness_codex.py`). How to run it: `CODEX_TASK.md` at the top.

- `config.json`: the model id (to be filled in), effort medium, the harness.
- `run_main.sh`: the 9 main conditions, all languages, 3 system prompts x 2 runs (runs `p1r1` ... `p3r2`).
- `run_reflection.sh`: the Chinese reflection (gepa, diff, read, git x free, induce; 4 stages x 2 rounds), then every
  kept set of notes on its practice documents (`train.json`).
- `run_notes_test.sh`: the test documents with every set of notes (64 conditions), 3 system prompts x 2 runs.
- `run_all.sh`: the three in this order, then the scoring.

Every script can be started again as it is: finished work is skipped. A script refuses to start while another copy
of it is running for this experiment. Nothing here commits to git.
