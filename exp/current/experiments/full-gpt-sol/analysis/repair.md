# Scores after the repair of nodes without a variable (gpt-6.2-sol)

AnCast++ comp, mean over documents, then mean and standard deviation over the runs. `as scored`: the figures of scores.md. `repaired`: the same answers after nodes written without a variable were given one (lib/umrdoc.py, name_bare_nodes); answers the repair does not touch keep their score. Conditions in which no answer changes are left out.

Answers changed by the repair: 9 of 4728.

## all

| condition | runs | answers repaired | documents at 0, before / after | as scored | repaired | difference |
|---|---|---|---|---|---|---|
| g2-full-ctx | 6 | 1 | 0 / 0 | 36.1 ± 0.9 | 36.1 ± 0.9 | +0.0 |
| l1-propbank | 6 | 1 | 0 / 0 | 37.0 ± 0.6 | 37.0 ± 0.6 | +0.0 |
| n-diff-g050a-r2-git | 6 | 1 | 0 / 0 | 43.5 ± 0.8 | 43.5 ± 0.8 | +0.0 |
| n-diff-g050b-r2-git | 6 | 1 | 0 / 0 | 44.5 ± 0.5 | 44.5 ± 0.5 | +0.0 |
| n-diff-g100a-r2-rw | 6 | 1 | 0 / 0 | 43.2 ± 0.6 | 43.2 ± 0.6 | -0.0 |
| n-diff-n200-r1 | 6 | 1 | 0 / 0 | 42.2 ± 0.6 | 42.2 ± 0.6 | +0.0 |
| n-diff-n527-r2-git | 6 | 1 | 0 / 0 | 43.8 ± 0.6 | 43.8 ± 0.6 | +0.0 |
| n-diff-n527-r2-rw | 6 | 1 | 0 / 0 | 40.2 ± 0.8 | 40.2 ± 0.7 | +0.0 |
| n-gepa-n527 | 6 | 1 | 0 / 0 | 41.9 ± 0.7 | 41.9 ± 0.7 | +0.0 |

## zh

| condition | runs | answers repaired | documents at 0, before / after | as scored | repaired | difference |
|---|---|---|---|---|---|---|
| g2-full-ctx | 6 | 1 | 0 / 0 | 36.3 ± 1.2 | 36.3 ± 1.2 | +0.0 |
| l1-propbank | 6 | 1 | 0 / 0 | 36.1 ± 0.6 | 36.1 ± 0.6 | +0.0 |
| n-diff-g050a-r2-git | 6 | 1 | 0 / 0 | 43.5 ± 0.8 | 43.5 ± 0.8 | +0.0 |
| n-diff-g050b-r2-git | 6 | 1 | 0 / 0 | 44.5 ± 0.5 | 44.5 ± 0.5 | +0.0 |
| n-diff-g100a-r2-rw | 6 | 1 | 0 / 0 | 43.2 ± 0.6 | 43.2 ± 0.6 | -0.0 |
| n-diff-n200-r1 | 6 | 1 | 0 / 0 | 42.2 ± 0.6 | 42.2 ± 0.6 | +0.0 |
| n-diff-n527-r2-git | 6 | 1 | 0 / 0 | 43.8 ± 0.6 | 43.8 ± 0.6 | +0.0 |
| n-diff-n527-r2-rw | 6 | 1 | 0 / 0 | 40.2 ± 0.8 | 40.2 ± 0.7 | +0.0 |
| n-gepa-n527 | 6 | 1 | 0 / 0 | 41.9 ± 0.7 | 41.9 ± 0.7 | +0.0 |
