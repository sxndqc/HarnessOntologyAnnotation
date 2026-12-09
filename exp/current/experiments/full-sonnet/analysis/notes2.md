# Notes of the second reflection design

Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. `train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.

Test without notes (`r0-spec-pb-search`): 36.8 ± 2.4 (6 runs).

| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| diff | g050a | 48 | r1 | 19 | 5103 |  | 36.7 | 47.7 | 40.0 | 1.5 | 2 |
| diff | g050a | 48 | r2-git | 23 | 6302 | 3/4/0 | 36.7 | 47.6 | 42.5 | 1.3 | 2 |
| diff | g050a | 48 | r2-rw | 27 | 7077 |  | 36.7 | 49.8 | 44.1 | 0.0 | 2 |
| diff | g050a | 48 | r3-rw | 34 | 15761 |  | 36.7 | 59.4 | 44.6 | 0.0 | 2 |
| diff | g050b | 52 | r1 | 29 | 9300 |  | 36.4 | 51.9 | 43.8 | 0.5 | 2 |
| diff | g050b | 52 | r2-git | 45 | 12776 | 13/8/0 | 36.4 | 53.9 | 44.8 | 0.2 | 2 |
| diff | g050b | 52 | r3-git | 58 | 16355 | 10/10/0 | 36.4 | 57.2 | 44.0 | 0.1 | 2 |
| diff | g050b | 52 | r2-rw | 41 | 11561 |  | 36.4 | 52.9 | 43.9 | 0.2 | 2 |
| diff | g050b | 52 | r3-rw | 42 | 17071 |  | 36.4 | 59.1 | 43.5 | 0.6 | 2 |
| diff | g100a | 95 | r1 | 27 | 8569 |  | 38.1 | 53.3 | 43.6 | 0.2 | 2 |
| diff | g100a | 95 | r2-git | 49 | 13185 | 12/15/0 | 38.1 | 55.6 | 45.0 | 0.1 | 2 |
| diff | g100a | 95 | r3-git | 72 | 18487 | 20/16/0 | 38.1 | 57.2 | 46.4 | 0.3 | 2 |
| diff | g100a | 95 | r2-rw | 38 | 16916 |  | 38.1 | 57.3 | 45.4 | 0.2 | 2 |
| diff | g100a | 95 | r3-rw | 46 | 11725 |  | 38.1 | 53.3 | 43.4 | 0.5 | 2 |
| diff | g100b | 101 | r1 | 78 | 11429 |  | 41.2 | 55.7 | 44.2 | 0.1 | 2 |
| diff | g100b | 101 | r2-git | 109 | 18920 | 28/13/0 | 41.2 | 61.5 | 44.5 | 0.2 | 2 |
| diff | g100b | 101 | r3-git | 130 | 24589 | 19/9/0 | 41.2 | 65.4 | 44.2 | 0.7 | 2 |
| diff | g100b | 101 | r2-rw | 96 | 20678 |  | 41.2 | 61.1 | 43.0 | 0.6 | 2 |
| diff | g100b | 101 | r3-rw | 114 | 32967 |  | 41.2 | 67.6 | 44.0 |  | 1 |
| diff | n200 | 200 | r1 | 30 | 11795 |  | 38.2 | 48.1 | 44.9 | 0.7 | 2 |
| diff | n200 | 200 | r2-git | 66 | 20817 | 20/28/0 | 38.2 | 50.1 | 45.9 | 1.0 | 2 |
| diff | n200 | 200 | r3-git | 99 | 30012 | 29/12/0 | 38.2 | 52.0 | 45.9 | 0.6 | 2 |
| diff | n200 | 200 | r2-rw | 45 | 20712 |  | 38.2 | 50.2 |  |  |  |
| diff | n200 | 200 | r3-rw | 61 | 34796 |  |  |  |  |  |  |
| diff | n527 | 527 | r1 | 25 | 22660 |  | 37.9 | 48.5 | 42.7 |  | 1 |
| diff | n527 | 527 | r2-git | 133 | 44469 | 84/36/0 | 37.9 | 54.2 |  |  |  |
| diff | n527 | 527 | r3-git | 201 | 63187 | 58/31/0 |  |  |  |  |  |
| gepa | n527 | 527 | final | 56 | 17228 |  |  |  |  |  |  |
| read | g050a | 48 | r1 | 28 | 6057 |  | 36.7 | 43.0 | 43.0 | 1.1 | 2 |
| read | g050b | 52 | r1 | 22 | 6057 |  | 36.4 | 46.5 | 42.9 | 0.0 | 2 |
| read | g100a | 95 | r1 | 25 | 6464 |  | 38.1 | 46.5 | 42.9 | 0.5 | 2 |
| read | g100b | 101 | r1 | 26 | 6687 |  | 41.2 | 49.6 | 42.4 | 1.0 | 2 |
| read | n200 | 200 | r1 | 23 | 10066 |  | 38.2 | 46.6 | 44.4 | 0.4 | 2 |
| read | n527 | 527 | r1 | 39 | 15861 |  | 37.9 | 48.0 | 45.4 |  | 1 |
