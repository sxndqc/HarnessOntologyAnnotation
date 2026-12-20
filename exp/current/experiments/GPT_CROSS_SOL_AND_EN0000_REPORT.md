# Chinese cross-model notes and English test supplement

The 15 Chinese test documents were evaluated with Sol's diff-n200/r3-git notes, selected by the highest previous Sol test mean (45.1 ± 0.8 over six runs). These comparisons reuse the selection set. The chosen notes were absent from the eight supplied sets and were copied verbatim from the verified original archive. SHA-256 6462f99c84eeaa604c405f4c71e58c648291a5ab92281f2761afc31f19f54aff. Terra and Luna used the notes alone and with fixed Chinese examples. Sol used the combination only. The combination adds the unchanged examples before the notes. Both use the specification, PropBank and guideline search.

The English supplement uses en-0000 (100 sentences, words only) and seven conditions through fixed examples. No training documents were evaluated. Retrieval and gold search were excluded. The earlier runs cover en-0005, en-0006 and en-0008. All 29 sentences of en-0007 match en-0005 after whitespace normalization. No new reflection or gold scoring was performed.

Models were gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna with medium effort and instructions_file. Subscription CLI 0.178.0-alpha.5 differs from 0.174.0-alpha.17 in the original campaign. The previous session failed before annotation. The user signed in again. The CLI wrapper event format was adapted before launch. Offline isolation checks and all three live selftests passed. The last two Terra batches ran concurrently with a delayed request, using per-batch locks and the same global cap to avoid overlapping work. The first campaign's retry and completeness rules were retained. A flagged answer is included in the answer count. Detailed exceptions are in validation.json.

Started 2026-12-18T04:10:38-05:00. Last call ended 2026-12-18T04:57:00-05:00. Shared cap 60, observed peak 60. There were 652 annotation attempts and 1 call errors, excluding diagnostics.

| Experiment | Condition | Answers | Flagged | Failed |
|---|---|---:|---:|---:|
| full-gpt-sol | x-sol-diff-n200-r3-git-fixed | 90 | 0 | 0 |
| full-gpt-terra | x-sol-diff-n200-r3-git | 90 | 0 | 0 |
| full-gpt-terra | x-sol-diff-n200-r3-git-fixed | 90 | 0 | 0 |
| full-gpt-luna | x-sol-diff-n200-r3-git | 90 | 0 | 0 |
| full-gpt-luna | x-sol-diff-n200-r3-git-fixed | 90 | 0 | 0 |
| test-en-sol | g0-oneline | 6 | 0 | 0 |
| test-en-sol | g1-spec | 6 | 0 | 0 |
| test-en-sol | g2-full-ctx | 6 | 0 | 0 |
| test-en-sol | g3-search | 6 | 0 | 0 |
| test-en-sol | g3-search-guide | 6 | 0 | 0 |
| test-en-sol | l1-propbank | 6 | 0 | 0 |
| test-en-sol | d1-fewshot-fixed | 6 | 0 | 0 |
| test-en-terra | g0-oneline | 6 | 0 | 0 |
| test-en-terra | g1-spec | 6 | 0 | 0 |
| test-en-terra | g2-full-ctx | 6 | 0 | 0 |
| test-en-terra | g3-search | 6 | 4 | 0 |
| test-en-terra | g3-search-guide | 6 | 4 | 0 |
| test-en-terra | l1-propbank | 6 | 4 | 0 |
| test-en-terra | d1-fewshot-fixed | 6 | 0 | 0 |
| test-en-luna | g0-oneline | 6 | 1 | 0 |
| test-en-luna | g1-spec | 6 | 3 | 0 |
| test-en-luna | g2-full-ctx | 6 | 0 | 0 |
| test-en-luna | g3-search | 6 | 5 | 0 |
| test-en-luna | g3-search-guide | 6 | 5 | 0 |
| test-en-luna | l1-propbank | 6 | 4 | 0 |
| test-en-luna | d1-fewshot-fixed | 6 | 0 | 0 |
