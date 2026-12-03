# Round 3: what helps an LLM annotate UMR (guidelines, tools, gold data)

The experiments of the paper (repository root: `main.tex`, `sections/`), organised by its three questions:
can the model use the **guidelines** (in context, through search, with a learned search policy), can it use
**tools** such as PropBank, and can it use **gold data** (few-shot examples, search, reflection on gold).

- `EXPERIMENTS.md`: the full description, in Chinese: every experiment, its commands, the analyses, the rules
  (clean shared-task data only), the order and the acceptance checks. Codex runs it.
- `config.json`: the models (one model, two wordings r1/r2), the conditions, the Codex settings.
- `data/`: the 30 test files of the DMR 2026 UMR parsing shared task (gold: UMR 2.2 test-gold) and five-sentence
  chunks of the clean training data (zh, en) for the reflection experiments (`scripts/make_data.py`).
- `prompts/`, `prompts-r2/`: the task descriptions (`scripts/make_prompts.py`).
- `resources/`: the guidelines (abridged, full), the gold examples (`scripts/fewshot.py`), the search policies,
  PropBank, the clean training data.
- `pipeline/`: `run_codex.py` (annotate), `score.py` (juːmæʧ, AnCast++, umrjudge), `ancast_run.py`, `common.py`.
- `scripts/reflect/`: GEPA (`gepa_run.py`) and git-style edits (`gitedit_run.py`) on the notes or the search
  policy; `notes_test.py` runs learned notes on the test files.
- `scripts/paper_numbers.py`: `analysis/scores.json` and `reflect/` -> `../../tables/r3numbers.tex`, which the
  paper reads (`\res{setting}{group}{metric}`; a number not there yet prints as TBD).
- `tools/`: the search tools the annotator calls (a copy of round 2's, with the guideline-heading fix and a
  record of what each call returned).

Reused from round 2 (same model, same two wordings): the one-line-guideline runs (`g0-oneline`) and the
full-guidelines-as-a-file runs (`g2-full-file`), test files only.
