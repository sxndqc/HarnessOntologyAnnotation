# full-gpt-terra: the material `materials/full` with the latest GPT terra through the Codex CLI

The same documents, conditions, prompts, tools and scoring as `experiments/full-sonnet` (Claude Sonnet 5.5); only the
model and the harness differ (`codex exec`, see `lib/harness_codex.py`). How to run it: `CODEX_TASK.md` at the top.

- `config.json`: the model id of the annotator and of the reflector (astra; both to be filled in), effort medium, the harness.
- `run_main.sh`: the 9 main conditions, all languages, 3 system prompts x 2 runs (runs `p1r1` ... `p3r2`).
- `run_reflection2.sh`: the Chinese reflection, second design (`reflect2.py`): all practice documents twice without
  notes, then notes by read and diff on six groups (about 50, 50, 100, 100, 200, 527 sentences) and by GEPA on all,
  written by the reflector; after every round the group is annotated twice with the notes (`train.json`).
- `run_notes2_test.sh`: the Chinese test documents with every set of notes and without (`r0-spec-pb-search`),
  3 system prompts x 2 runs.
- `run_all.sh`: the three in this order, then the scoring.
- `run_reflection.sh`, `run_notes_test.sh`: the earlier, progressive reflection design; optional, not part of `run_all.sh`.

Every script can be started again as it is: finished work is skipped. A script refuses to start while another copy
of it is running for this experiment. Nothing here commits to git.
