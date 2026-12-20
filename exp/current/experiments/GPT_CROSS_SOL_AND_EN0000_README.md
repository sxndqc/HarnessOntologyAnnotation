# GPT supplement of 2026-12-18: sol's notes on the other GPT annotators, and the English document en-0000

Raw outputs delivered by the operator (Codex CLI 0.178.0-alpha.5; the main campaign used 0.174.0), scored here with
`score.py` (AnCast++ and juːmæʧ). `GPT_CROSS_SOL_AND_EN0000_REPORT.md` is the operator's report of the runs;
`handoff/umr-gpt-cross-and-english/` holds the operator's scripts, `validation.json`, the list of conditions that
were run (`selected_conditions.json`) and the design file as it was run.

## Chinese: notes written for GPT 6.2 sol, given to the three GPT annotators

- Notes: `full-gpt-sol/reflection2/diff-n200/r3-git` (already in this repository, unchanged).
- Conditions (15 Chinese test documents, 6 runs each; specification, PropBank lookup and guideline search as in the
  notes conditions): `x-sol-diff-n200-r3-git` (terra, luna) and `x-sol-diff-n200-r3-git-fixed` (the same with the
  fixed Chinese examples before the notes; sol, terra, luna).
- Outputs: `full-gpt-*/runs_cross_sol/<condition>/<run>/`, logs in `full-gpt-*/logs_cross_sol/`.
- Scores: `full-gpt-*/analysis_cross_sol/scores.{json,md}`. They are NOT merged into `full-gpt-*/analysis/`.
  To rescore: copy `runs_cross_sol` to `runs` of an experiment folder whose design lists these two conditions
  (`handoff/umr-gpt-cross-and-english/selected_conditions.json`) and run `score.py --exp <name>`.

AnCast++ comprehensive score on Chinese, mean ± SD over six runs:

| annotator | x-sol-diff-n200-r3-git | x-sol-diff-n200-r3-git-fixed |
|---|---|---|
| gpt-6.2-sol | (its own notes: n-diff-n200-r3-git) | 45.8 ± 0.7 |
| gpt-6.1-terra | 43.5 ± 0.9 | 46.0 ± 0.4 |
| gpt-6-luna | 24.7 ± 1.3 | 33.2 ± 0.4 |

## English: en-0000 (100 sentences, sentence graphs only)

- Experiments `test-en-sol`, `test-en-terra`, `test-en-luna` with the material set `materials/test-en` (one document,
  seven conditions: g0-oneline to d1-fewshot-fixed; no retrieval, no gold search). Sonnet and Haiku were not run.
- The gold of en-0000 has no document-level annotation, so modal, temporal and coreference score 0 and only the
  sentence score is meaningful. Its sentences do not occur in the guideline text.
- Scores: `test-en-*/analysis/scores.{json,md}` (`python3 score.py --exp test-en-sol`). Not scored: the fine-grained
  judge, the search log, Smatch.
- Answers the operator's checks flagged as incomplete are kept and scored as they are (terra: 4 of 6 in g3-search,
  g3-search-guide and l1-propbank; luna: 1 to 5 of 6 in five conditions); those cells have very large SDs.

AnCast++ sentence score on en-0000, mean ± SD over six runs:

| condition | sol | terra | luna |
|---|---|---|---|
| g0-oneline | 33.5 ± 1.0 | 31.1 ± 0.7 | 10.4 ± 6.3 |
| g1-spec | 37.8 ± 0.8 | 35.9 ± 1.7 | 12.0 ± 13.3 |
| g2-full-ctx | 44.7 ± 2.7 | 42.4 ± 2.7 | 30.6 ± 2.6 |
| g3-search | 40.5 ± 0.8 | 13.3 ± 16.4 | 3.4 ± 7.7 |
| g3-search-guide | 41.4 ± 0.4 | 13.4 ± 16.5 | 2.6 ± 6.4 |
| l1-propbank | 37.6 ± 1.1 | 16.1 ± 15.4 | 8.2 ± 12.8 |
| d1-fewshot-fixed | 41.7 ± 0.8 | 38.5 ± 0.8 | 23.5 ± 8.9 |

None of this is in the paper's numbers yet.
