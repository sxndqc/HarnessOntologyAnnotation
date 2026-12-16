# The English documents added later (en-0006, en-0008)

- `full-sonnet/runs/` holds the Sonnet outputs like every other document.
- The three GPT experiments keep no raw outputs in this repository (about 1 GB). The outputs of the added runs are
  small and are kept in `full-gpt-*/runs_en_added/<condition>/<run>/en-000[68].*`; `EN_ADDED_REPORT.md` is the
  operator's report of those runs (Codex CLI 0.177.1; the main campaign used 0.174.0).
- `analysis/` of each GPT experiment was recomputed here from the earlier raw outputs plus these, with the same
  scripts as for Sonnet. To rescore a GPT experiment again, put all its raw outputs under `full-gpt-*/runs/`
  (the earlier ones from the results archive, plus `runs_en_added/`) and run `score.py`, `score_fine.py`,
  `search_log.py`, `score_overall.py` with `--exp`.
- en-0008 is scored but belongs to no result group (`materials/full/design.json`, `docs_apart`): its nine
  sentences are worked examples of the UMR guideline.
