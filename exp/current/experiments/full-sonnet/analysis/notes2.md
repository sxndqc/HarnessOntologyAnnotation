# Notes of the second reflection design

Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. `train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.

Test without notes (`r0-spec-pb-search`): 36.8 ± 2.4 (6 runs).

| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| diff | g050a | 48 | r1 | 19 | 5103 |  | 36.7 | 47.7 | 41.0 |  | 1 |
| diff | g050a | 48 | r2-git | 23 | 6302 | 3/4/0 | 36.7 | 47.6 | 41.6 |  | 1 |
| diff | g050a | 48 | r2-rw | 27 | 7077 |  | 36.7 | 49.8 | 44.1 |  | 1 |
| diff | g050a | 48 | r3-rw | 34 | 15761 |  | 36.7 | 59.4 | 44.6 |  | 1 |
| diff | g050b | 52 | r1 | 29 | 9300 |  | 36.4 | 51.9 | 44.2 |  | 1 |
| diff | g050b | 52 | r2-git | 45 | 12776 | 13/8/0 | 36.4 | 53.9 | 44.7 |  | 1 |
| diff | g050b | 52 | r3-git | 58 | 16355 | 10/10/0 | 36.4 | 57.2 | 44.1 |  | 1 |
| diff | g050b | 52 | r2-rw | 41 | 11561 |  | 36.4 | 52.9 |  |  |  |
| diff | g050b | 52 | r3-rw | 42 | 17071 |  | 36.4 | 59.1 |  |  |  |
| diff | g100a | 95 | r1 | 27 | 8569 |  | 38.1 | 53.3 | 43.5 |  | 1 |
| diff | g100a | 95 | r2-git | 49 | 13185 | 12/15/0 | 38.1 | 55.6 |  |  |  |
| diff | g100a | 95 | r3-git | 72 | 18487 | 20/16/0 | 38.1 | 57.2 |  |  |  |
| diff | g100a | 95 | r2-rw | 38 | 16916 |  | 38.1 | 57.3 |  |  |  |
| diff | g100b | 101 | r1 | 78 | 11429 |  | 41.2 | 55.7 |  |  |  |
| diff | g100b | 101 | r2-git | 109 | 18920 | 28/13/0 | 41.2 | 61.5 |  |  |  |
| diff | g100b | 101 | r3-git | 130 | 24589 | 19/9/0 | 41.2 | 65.4 |  |  |  |
| diff | g100b | 101 | r2-rw | 96 | 20678 |  |  |  |  |  |  |
| diff | n200 | 200 | r1 | 30 | 11795 |  | 38.2 | 48.1 |  |  |  |
| diff | n200 | 200 | r2-git | 66 | 20817 | 20/28/0 |  |  |  |  |  |
| diff | n527 | 527 | r1 | 25 | 22660 |  |  |  |  |  |  |
| read | g050a | 48 | r1 | 28 | 6057 |  | 36.7 | 35.2 | 39.7 |  | 1 |
| read | g050b | 52 | r1 | 22 | 6057 |  | 36.4 | 46.5 | 43.0 |  | 1 |
| read | g100a | 95 | r1 | 25 | 6464 |  | 38.1 | 46.5 | 43.3 |  | 1 |
| read | g100b | 101 | r1 | 26 | 6687 |  | 41.2 | 49.6 |  |  |  |
| read | n200 | 200 | r1 | 23 | 10066 |  | 38.2 | 46.6 |  |  |  |
| read | n527 | 527 | r1 | 39 | 15861 |  | 37.9 | 48.0 |  |  |  |
