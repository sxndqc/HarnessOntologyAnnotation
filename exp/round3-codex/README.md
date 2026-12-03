# Round 3: what helps an LLM annotate UMR (guidelines, tools, gold data)

The experiments of the paper (its LaTeX is the private repository harness-reflect-paper, synced with
Overleaf), organised by its three questions:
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
- `scripts/paper_numbers.py`: `analysis/scores.json` and `reflect/` -> `analysis/r3numbers.tex`; with
  `--paper <checkout of the paper repository>` also its `tables/r3numbers.tex`, which the paper reads
  (`\res{setting}{group}{metric}`; a number not there yet prints as TBD).
- `tools/`: the search tools the annotator calls (a copy of round 2's, with the guideline-heading fix and a
  record of what each call returned).

The two shared-task systems' released outputs (`config.json` `reference_systems`) are scored the same way, as
`st-orange` and `st-sema`. The paper's main metric is AnCast++ (comprehensive, and its parts); juːmæʧ is in its
appendix.

Reused from round 2 until they are rerun (same model, same two wordings): the one-line-guideline runs and the
full-guidelines-as-a-file runs, test files only, as `g0-oneline-round2` and `g2-full-file-round2`
(`config.json` `reuse_from_round2`). Round 2 gave the task description as a file and its full-file prompt pointed
at en-0008 as an example, so round 3 reruns both as `g0-oneline` and `g2-full-file` with this round's inline task
(EXPERIMENTS.md, E1a). Until those runs exist, `paper_numbers.py` prints round 2's numbers under the round-3
names and marks them (`\res{<setting>}{all}{fromround2}`).

Scored for the record and marked in the paper, not replacements: round 2's whole-document and sentence-by-sentence
runs with all three tools (`s3-tools-round2`, `a2-sentence-round2`; their gold search read the clean and the
non-clean training data), and round 1's pilot runs on three documents (`config.json` `pilot_round1`, settings
`pilot-<setting>-<model>`). `paper_numbers.py` also writes the numbers of the other round-3 study, exp/round3
(Claude Sonnet 5.5, ten runs per setting; settings `sn-...` with means, standard deviations and tests), from its
`analysis/ancast.json`; it only reads that folder.
