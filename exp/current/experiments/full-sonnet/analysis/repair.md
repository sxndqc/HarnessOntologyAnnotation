# Scores after the repair of nodes without a variable (claude-sonnet-5-5)

AnCast++ comp, mean over documents, then mean and standard deviation over the runs. `as scored`: the figures of scores.md. `repaired`: the same answers after nodes written without a variable were given one (lib/umrdoc.py, name_bare_nodes); answers the repair does not touch keep their score. Conditions in which no answer changes are left out.

Answers changed by the repair: 81 of 6738.

## all

| condition | runs | answers repaired | documents at 0, before / after | as scored | repaired | difference |
|---|---|---|---|---|---|---|
| d2-fewshot-retr | 6 | 1 | 0 / 0 | 41.5 ± 1.2 | 41.5 ± 1.2 | +0.0 |
| d5-diff-free-n200-r2 | 1 | 1 | 0 / 0 | 38.5 | 38.5 | +0.0 |
| d5-diff-induce-n100-r1 | 1 | 2 | 0 / 0 | 38.2 | 38.2 | -0.0 |
| d5-diff-induce-n527-r1 | 1 | 1 | 0 / 0 | 36.7 | 36.6 | -0.0 |
| d6-read-free-n200-r2 | 1 | 1 | 0 / 0 | 38.0 | 37.9 | -0.1 |
| d6-read-free-n527-r1 | 1 | 1 | 0 / 0 | 37.0 | 37.0 | +0.0 |
| d6-read-induce-n050-r2 | 1 | 1 | 0 / 0 | 36.9 | 36.8 | -0.1 |
| d6-read-induce-n100-r2 | 1 | 1 | 0 / 0 | 38.1 | 38.1 | +0.0 |
| d6-read-induce-n200-r1 | 1 | 1 | 0 / 0 | 38.0 | 38.0 | -0.0 |
| d6-read-induce-n200-r2 | 1 | 2 | 0 / 0 | 38.1 | 38.1 | +0.0 |
| d6-read-induce-n527-r1 | 1 | 1 | 0 / 0 | 37.3 | 37.3 | +0.0 |
| d6-read-induce-n527-r2 | 3 | 1 | 0 / 0 | 37.3 ± 1.2 | 37.3 ± 1.2 | -0.0 |
| d7-git-free-n050-r1 | 1 | 2 | 0 / 0 | 38.3 | 38.3 | +0.0 |
| d7-git-free-n200-r2 | 3 | 1 | 0 / 0 | 39.4 ± 1.3 | 39.4 ± 1.3 | +0.0 |
| n-diff-g050a-r2-git | 6 | 1 | 0 / 0 | 41.6 ± 1.7 | 41.6 ± 1.7 | +0.0 |
| n-diff-g050a-r3-rw | 6 | 2 | 0 / 0 | 44.2 ± 1.5 | 44.2 ± 1.5 | +0.0 |
| n-diff-g050b-r2-rw | 6 | 1 | 0 / 0 | 43.5 ± 0.7 | 43.5 ± 0.7 | -0.0 |
| n-diff-g100a-r2-rw | 6 | 1 | 0 / 0 | 44.6 ± 1.4 | 44.5 ± 1.3 | -0.1 |
| n-diff-g100a-r3-rw | 6 | 3 | 0 / 0 | 43.1 ± 1.1 | 43.0 ± 1.1 | -0.1 |
| n-diff-g100b-r1 | 6 | 1 | 0 / 0 | 44.0 ± 0.3 | 44.0 ± 0.3 | -0.0 |
| n-diff-g100b-r3-git | 6 | 1 | 0 / 0 | 44.3 ± 0.8 | 44.3 ± 0.8 | +0.0 |
| n-diff-g100b-r3-rw | 6 | 2 | 0 / 0 | 44.0 ± 0.8 | 44.0 ± 0.7 | -0.0 |
| n-diff-n200-r1 | 6 | 8 | 0 / 0 | 43.9 ± 1.4 | 43.9 ± 1.4 | +0.0 |
| n-diff-n200-r3-git | 6 | 1 | 0 / 0 | 45.4 ± 1.0 | 45.4 ± 1.0 | +0.0 |
| n-diff-n527-r1 | 6 | 4 | 0 / 0 | 42.6 ± 1.0 | 42.6 ± 1.0 | -0.1 |
| n-diff-n527-r2-git | 6 | 2 | 0 / 0 | 44.7 ± 0.6 | 44.7 ± 0.5 | -0.0 |
| n-diff-n527-r3-git | 6 | 2 | 0 / 0 | 44.9 ± 0.8 | 44.9 ± 0.8 | +0.0 |
| n-diff-n527-r3-rw | 6 | 2 | 0 / 0 | 45.2 ± 0.9 | 45.3 ± 0.8 | +0.0 |
| n-read-g050a-r1 | 6 | 10 | 0 / 0 | 43.1 ± 1.0 | 42.3 ± 0.7 | -0.8 |
| n-read-g050b-r1 | 6 | 3 | 0 / 0 | 42.2 ± 1.8 | 42.4 ± 1.4 | +0.2 |
| n-read-g100b-r1 | 6 | 1 | 0 / 0 | 41.6 ± 1.5 | 41.6 ± 1.5 | +0.0 |
| n-read-n200-r1 | 6 | 1 | 0 / 0 | 43.9 ± 0.9 | 43.9 ± 0.9 | +0.0 |
| n-read-n527-r1 | 6 | 8 | 0 / 0 | 43.6 ± 1.5 | 43.1 ± 1.1 | -0.5 |
| x-haiku-diff-g050a-r1 | 6 | 1 | 0 / 0 | 39.6 ± 0.7 | 39.6 ± 0.6 | +0.0 |
| x-haiku-diff-n527-r1 | 6 | 7 | 0 / 0 | 43.7 ± 0.9 | 43.4 ± 0.7 | -0.4 |
| x-haiku-read-g050a-r1 | 6 | 1 | 0 / 0 | 40.7 ± 0.8 | 40.7 ± 0.8 | -0.0 |
| x-haiku-read-n527-r1 | 6 | 1 | 0 / 0 | 42.4 ± 0.4 | 42.4 ± 0.4 | +0.0 |

## zh

| condition | runs | answers repaired | documents at 0, before / after | as scored | repaired | difference |
|---|---|---|---|---|---|---|
| d2-fewshot-retr | 6 | 1 | 0 / 0 | 42.2 ± 1.4 | 42.2 ± 1.4 | +0.0 |
| d5-diff-free-n200-r2 | 1 | 1 | 0 / 0 | 38.5 | 38.5 | +0.0 |
| d5-diff-induce-n100-r1 | 1 | 2 | 0 / 0 | 38.2 | 38.2 | -0.0 |
| d5-diff-induce-n527-r1 | 1 | 1 | 0 / 0 | 36.7 | 36.6 | -0.0 |
| d6-read-free-n200-r2 | 1 | 1 | 0 / 0 | 38.0 | 37.9 | -0.1 |
| d6-read-free-n527-r1 | 1 | 1 | 0 / 0 | 37.0 | 37.0 | +0.0 |
| d6-read-induce-n050-r2 | 1 | 1 | 0 / 0 | 36.9 | 36.8 | -0.1 |
| d6-read-induce-n100-r2 | 1 | 1 | 0 / 0 | 38.1 | 38.1 | +0.0 |
| d6-read-induce-n200-r1 | 1 | 1 | 0 / 0 | 38.0 | 38.0 | -0.0 |
| d6-read-induce-n200-r2 | 1 | 2 | 0 / 0 | 38.1 | 38.1 | +0.0 |
| d6-read-induce-n527-r1 | 1 | 1 | 0 / 0 | 37.3 | 37.3 | +0.0 |
| d6-read-induce-n527-r2 | 3 | 1 | 0 / 0 | 37.3 ± 1.2 | 37.3 ± 1.2 | -0.0 |
| d7-git-free-n050-r1 | 1 | 2 | 0 / 0 | 38.3 | 38.3 | +0.0 |
| d7-git-free-n200-r2 | 3 | 1 | 0 / 0 | 39.4 ± 1.3 | 39.4 ± 1.3 | +0.0 |
| n-diff-g050a-r2-git | 6 | 1 | 0 / 0 | 41.6 ± 1.7 | 41.6 ± 1.7 | +0.0 |
| n-diff-g050a-r3-rw | 6 | 2 | 0 / 0 | 44.2 ± 1.5 | 44.2 ± 1.5 | +0.0 |
| n-diff-g050b-r2-rw | 6 | 1 | 0 / 0 | 43.5 ± 0.7 | 43.5 ± 0.7 | -0.0 |
| n-diff-g100a-r2-rw | 6 | 1 | 0 / 0 | 44.6 ± 1.4 | 44.5 ± 1.3 | -0.1 |
| n-diff-g100a-r3-rw | 6 | 3 | 0 / 0 | 43.1 ± 1.1 | 43.0 ± 1.1 | -0.1 |
| n-diff-g100b-r1 | 6 | 1 | 0 / 0 | 44.0 ± 0.3 | 44.0 ± 0.3 | -0.0 |
| n-diff-g100b-r3-git | 6 | 1 | 0 / 0 | 44.3 ± 0.8 | 44.3 ± 0.8 | +0.0 |
| n-diff-g100b-r3-rw | 6 | 2 | 0 / 0 | 44.0 ± 0.8 | 44.0 ± 0.7 | -0.0 |
| n-diff-n200-r1 | 6 | 8 | 0 / 0 | 43.9 ± 1.4 | 43.9 ± 1.4 | +0.0 |
| n-diff-n200-r3-git | 6 | 1 | 0 / 0 | 45.4 ± 1.0 | 45.4 ± 1.0 | +0.0 |
| n-diff-n527-r1 | 6 | 4 | 0 / 0 | 42.6 ± 1.0 | 42.6 ± 1.0 | -0.1 |
| n-diff-n527-r2-git | 6 | 2 | 0 / 0 | 44.7 ± 0.6 | 44.7 ± 0.5 | -0.0 |
| n-diff-n527-r3-git | 6 | 2 | 0 / 0 | 44.9 ± 0.8 | 44.9 ± 0.8 | +0.0 |
| n-diff-n527-r3-rw | 6 | 2 | 0 / 0 | 45.2 ± 0.9 | 45.3 ± 0.8 | +0.0 |
| n-read-g050a-r1 | 6 | 10 | 0 / 0 | 43.1 ± 1.0 | 42.3 ± 0.7 | -0.8 |
| n-read-g050b-r1 | 6 | 3 | 0 / 0 | 42.2 ± 1.8 | 42.4 ± 1.4 | +0.2 |
| n-read-g100b-r1 | 6 | 1 | 0 / 0 | 41.6 ± 1.5 | 41.6 ± 1.5 | +0.0 |
| n-read-n200-r1 | 6 | 1 | 0 / 0 | 43.9 ± 0.9 | 43.9 ± 0.9 | +0.0 |
| n-read-n527-r1 | 6 | 8 | 0 / 0 | 43.6 ± 1.5 | 43.1 ± 1.1 | -0.5 |
| x-haiku-diff-g050a-r1 | 6 | 1 | 0 / 0 | 39.6 ± 0.7 | 39.6 ± 0.6 | +0.0 |
| x-haiku-diff-n527-r1 | 6 | 7 | 0 / 0 | 43.7 ± 0.9 | 43.4 ± 0.7 | -0.4 |
| x-haiku-read-g050a-r1 | 6 | 1 | 0 / 0 | 40.7 ± 0.8 | 40.7 ± 0.8 | -0.0 |
| x-haiku-read-n527-r1 | 6 | 1 | 0 / 0 | 42.4 ± 0.4 | 42.4 ± 0.4 | +0.0 |
