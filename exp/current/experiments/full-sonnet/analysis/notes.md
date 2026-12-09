# Notes from reflection (Chinese)

AnCast++ comp F, mean over the documents. *train*: the practice documents seen up to that stage, annotated with the notes; *without notes*: the same documents with the specification only; *test*: the 15 test documents (system prompt and runs as in scores.md). Test without notes (`g1-spec`): 38.1; with few-shot examples: fixed 41.7, retrieved 42.2.

## diff-free

36 reflections, 130 guideline lookups (3.6 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 13 | 6293 | 5 | 34.5 | 39.3 | 36.2 | 1 |
| n050 | 2 | 8 | 6916 | 5 | 34.5 | 39.2 | 36.7 | 1 |
| n100 | 1 | 15 | 9824 | 8 | 34.7 | 39.9 | 38.3 | 1 |
| n100 | 2 | 9 | 7639 | 8 | 34.7 | 41.5 | 38.5 | 1 |
| n200 | 1 | 8 | 7206 | 12 | 37.7 | 41.8 | 40.5 | 1 |
| n200 | 2 | 7 | 8506 | 12 | 37.7 | 40.7 | 38.5 | 1 |
| n527 | 1 | 37 | 7830 | 18 | 40.7 | 42.8 | 38.5 | 1 |
| n527 | 2 | 38 | 7863 | 18 | 40.7 | 42.0 | 36.8 | 3 |

## diff-induce

36 reflections, 141 guideline lookups (3.9 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 4 | 5485 | 5 | 34.5 | 40.8 | 39.2 | 1 |
| n050 | 2 | 9 | 6801 | 5 | 34.5 | 42.1 | 38.7 | 1 |
| n100 | 1 | 5 | 7310 | 8 | 34.7 | 39.0 | 38.2 | 1 |
| n100 | 2 | 7 | 7030 | 8 | 34.7 | 40.5 | 38.7 | 1 |
| n200 | 1 | 6 | 8745 | 12 | 37.7 | 39.6 | 36.6 | 1 |
| n200 | 2 | 5 | 6239 | 12 | 37.7 | 41.6 | 38.7 | 1 |
| n527 | 1 | 4 | 8132 | 18 | 40.7 | 41.3 | 36.7 | 1 |
| n527 | 2 | 10 | 7819 | 18 | 40.7 | 42.6 | 38.1 | 3 |

## gepa-free

9 reflections, 41 guideline lookups (4.6 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 0 | 0 | 5 | 34.5 | 37.2 | 39.1 | 1 |
| n050 | 2 | 0 | 0 | 5 | 34.5 | 38.1 | 38.7 | 1 |
| n100 | 1 | 14 | 4562 | 8 | 34.7 | 40.2 | 37.7 | 1 |
| n100 | 2 | 14 | 4562 | 8 | 34.7 | 38.8 | 37.5 | 1 |
| n200 | 1 | 18 | 6752 | 12 | 37.7 | 38.4 | 38.2 | 1 |
| n200 | 2 | 18 | 6752 | 12 | 37.7 | 39.4 | 38.9 | 1 |
| n527 | 1 | 23 | 6119 | 18 | 40.7 | 40.8 | 37.4 | 1 |
| n527 | 2 | 17 | 6294 | 18 | 40.7 | 43.0 | 38.5 | 3 |

## gepa-induce

8 reflections, 52 guideline lookups (6.5 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 17 | 5533 | 5 | 34.5 | 41.6 | 39.7 | 1 |
| n050 | 2 | 17 | 5533 | 5 | 34.5 | 41.6 | 39.8 | 1 |
| n100 | 1 | 17 | 5533 | 8 | 34.7 | 39.1 | 39.8 | 1 |
| n100 | 2 | 22 | 6909 | 8 | 34.7 | 39.0 | 38.6 | 1 |
| n200 | 1 | 19 | 7039 | 12 | 37.7 | 41.6 | 39.8 | 1 |
| n200 | 2 | 19 | 7039 | 12 | 37.7 | 44.4 | 38.3 | 1 |
| n527 | 1 | 21 | 8340 | 18 | 40.7 | 43.5 | 39.2 | 1 |
| n527 | 2 | 21 | 8340 | 18 | 40.7 | 39.7 | 38.8 | 3 |

## git-free

36 reflections, 63 guideline lookups (1.8 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 17 | 4735 | 5 | 34.5 | 43.2 | 38.3 | 1 |
| n050 | 2 | 31 | 10035 | 5 | 34.5 | 44.0 | 36.0 | 3 |
| n100 | 1 | 44 | 15095 | 8 | 34.7 | 47.1 | 36.3 | 1 |
| n100 | 2 | 53 | 18943 | 8 | 34.7 | 49.6 | 37.0 | 3 |
| n200 | 1 | 69 | 25611 | 12 | 37.7 | 48.7 | 38.6 | 1 |
| n200 | 2 | 83 | 30861 | 12 | 37.7 | 50.1 | 39.4 | 3 |
| n527 | 1 | 107 | 41324 | 18 | 40.7 | 50.3 | 40.7 | 1 |
| n527 | 2 | 126 | 49362 | 18 | 40.7 | 51.6 | 40.0 | 3 |

## git-induce

36 reflections, 67 guideline lookups (1.9 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 14 | 4320 | 5 | 34.5 | 41.5 | 38.3 | 1 |
| n050 | 2 | 31 | 9711 | 5 | 34.5 | 48.9 | 39.2 | 3 |
| n100 | 1 | 39 | 12319 | 8 | 34.7 | 46.8 | 40.0 | 1 |
| n100 | 2 | 49 | 15785 | 8 | 34.7 | 44.7 | 40.4 | 3 |
| n200 | 1 | 61 | 19027 | 12 | 37.7 | 43.2 | 39.3 | 1 |
| n200 | 2 | 74 | 22310 | 12 | 37.7 | 45.2 | 39.8 | 3 |
| n527 | 1 | 97 | 29388 | 18 | 40.7 | 44.6 | 39.7 | 1 |
| n527 | 2 | 113 | 34190 | 18 | 40.7 | 47.2 | 40.4 | 3 |

## read-free

36 reflections, 110 guideline lookups (3.1 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 12 | 4294 | 5 | 34.5 | 39.0 | 36.0 | 1 |
| n050 | 2 | 18 | 6379 | 5 | 34.5 | 40.9 | 36.6 | 1 |
| n100 | 1 | 20 | 5347 | 8 | 34.7 | 37.9 | 37.5 | 1 |
| n100 | 2 | 22 | 7138 | 8 | 34.7 | 37.0 | 38.4 | 1 |
| n200 | 1 | 18 | 8761 | 12 | 37.7 | 37.6 | 34.6 | 1 |
| n200 | 2 | 12 | 4669 | 12 | 37.7 | 38.6 | 38.0 | 1 |
| n527 | 1 | 9 | 9381 | 18 | 40.7 | 42.9 | 37.0 | 1 |
| n527 | 2 | 10 | 4917 | 18 | 40.7 | 42.5 | 37.3 | 3 |

## read-induce

36 reflections, 108 guideline lookups (3.0 per reflection).

| stage | round | bullets | characters | train docs | train without notes | train | test | test runs |
|---|---|---|---|---|---|---|---|---|
| n050 | 1 | 15 | 4951 | 5 | 34.5 | 37.6 | 38.1 | 1 |
| n050 | 2 | 14 | 14030 | 5 | 34.5 | 40.5 | 36.9 | 1 |
| n100 | 1 | 14 | 15867 | 8 | 34.7 | 41.2 | 39.9 | 1 |
| n100 | 2 | 14 | 14455 | 8 | 34.7 | 40.6 | 38.1 | 1 |
| n200 | 1 | 14 | 19973 | 12 | 37.7 | 39.2 | 38.0 | 1 |
| n200 | 2 | 14 | 12251 | 12 | 37.7 | 40.7 | 38.1 | 1 |
| n527 | 1 | 12 | 9100 | 18 | 40.7 | 42.8 | 37.3 | 1 |
| n527 | 2 | 11 | 12951 | 18 | 40.7 | 41.4 | 37.3 | 3 |
