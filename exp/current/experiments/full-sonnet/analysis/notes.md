# Notes from reflection (Chinese)

AnCast++ comp F, mean over the documents. *train*: the practice documents seen up to that stage, annotated with the notes; *without notes*: the same documents with the specification only; *test*: the 15 test documents (system prompt and runs as in scores.md). Test without notes (`g1-spec`): 38.5; with few-shot examples: fixed 41.5, retrieved 42.2.

## diff-free

36 reflections, 130 guideline lookups (3.6 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 13 | 6293 | 5 | 34.5 | 39.3 | 36.2 | 1 |
| n050 | 2 | 8 | 6916 | 5 | 34.5 | 39.2 |  |  |
| n100 | 1 | 15 | 9824 | 8 | 34.7 | 39.9 | 38.3 | 1 |
| n100 | 2 | 9 | 7639 | 8 | 34.7 | 41.5 | 38.5 | 1 |
| n200 | 1 | 8 | 7206 | 12 | 34.5 | 34.8 | 40.5 | 1 |
| n200 | 2 | 7 | 8506 | 12 | 34.5 | 37.5 |  |  |
| n527 | 1 | 37 | 7830 | 18 | 38.6 | 40.5 | 38.5 | 1 |
| n527 | 2 | 38 | 7863 | 18 | 38.6 | 39.7 | 37.4 | 1 |

## diff-induce

36 reflections, 141 guideline lookups (3.9 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 4 | 5485 | 5 | 34.5 | 40.8 |  |  |
| n050 | 2 | 9 | 6801 | 5 | 34.5 | 42.1 |  |  |
| n100 | 1 | 5 | 7310 | 8 | 34.7 | 39.0 |  |  |
| n100 | 2 | 7 | 7030 | 8 | 34.7 | 40.5 | 38.7 | 1 |
| n200 | 1 | 6 | 8745 | 12 | 34.5 | 36.4 |  |  |
| n200 | 2 | 5 | 6239 | 12 | 34.5 | 38.0 | 38.7 | 1 |
| n527 | 1 | 4 | 8132 | 18 | 38.6 | 39.1 | 36.7 | 1 |
| n527 | 2 | 10 | 7819 | 18 | 38.6 | 40.4 | 38.5 | 1 |

## gepa-free

9 reflections, 41 guideline lookups (4.6 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 0 | 0 |  |  |  | 39.1 | 1 |
| n050 | 2 | 0 | 0 |  |  |  | 38.7 | 1 |
| n100 | 1 | 14 | 4562 |  |  |  |  |  |
| n100 | 2 | 14 | 4562 |  |  |  | 37.5 | 1 |
| n200 | 1 | 18 | 6752 |  |  |  | 38.2 | 1 |
| n200 | 2 | 18 | 6752 |  |  |  | 38.9 | 1 |
| n527 | 1 | 23 | 6119 |  |  |  |  |  |
| n527 | 2 | 17 | 6294 |  |  |  |  |  |

## gepa-induce

8 reflections, 52 guideline lookups (6.5 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 17 | 5533 |  |  |  | 39.7 | 1 |
| n050 | 2 | 17 | 5533 |  |  |  | 39.8 | 1 |
| n100 | 1 | 17 | 5533 |  |  |  | 39.8 | 1 |
| n100 | 2 | 22 | 6909 |  |  |  | 38.6 | 1 |
| n200 | 1 | 19 | 7039 |  |  |  | 39.8 | 1 |
| n200 | 2 | 19 | 7039 |  |  |  | 38.3 | 1 |
| n527 | 1 | 21 | 8340 |  |  |  | 39.2 | 1 |
| n527 | 2 | 21 | 8340 |  |  |  | 38.8 | 1 |

## read-free

36 reflections, 110 guideline lookups (3.1 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 12 | 4294 | 5 | 34.5 | 32.3 |  |  |
| n050 | 2 | 18 | 6379 | 5 | 34.5 | 40.9 | 36.6 | 1 |
| n100 | 1 | 20 | 5347 | 8 | 34.7 | 37.9 |  |  |
| n100 | 2 | 22 | 7138 | 8 | 34.7 | 37.0 | 38.4 | 1 |
| n200 | 1 | 18 | 8761 | 12 | 34.5 | 34.2 |  |  |
| n200 | 2 | 12 | 4669 | 12 | 34.5 | 35.5 |  |  |
| n527 | 1 | 9 | 9381 | 18 | 38.6 | 40.6 |  |  |
| n527 | 2 | 10 | 4917 | 18 | 38.6 | 40.1 | 38.0 | 1 |

## read-induce

36 reflections, 108 guideline lookups (3.0 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 15 | 4951 | 5 | 34.5 | 37.6 |  |  |
| n050 | 2 | 14 | 14030 | 5 | 34.5 | 40.5 |  |  |
| n100 | 1 | 14 | 15867 | 8 | 34.7 | 41.2 |  |  |
| n100 | 2 | 14 | 14455 | 8 | 34.7 | 40.6 |  |  |
| n200 | 1 | 14 | 19973 | 12 | 34.5 | 35.9 |  |  |
| n200 | 2 | 14 | 12251 | 12 | 34.5 | 37.3 |  |  |
| n527 | 1 | 12 | 9100 | 18 | 38.6 | 40.6 |  |  |
| n527 | 2 | 11 | 12951 |  |  |  |  |  |
