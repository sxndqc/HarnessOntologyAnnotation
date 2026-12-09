# Notes of the second reflection design

Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. `train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.

Test without notes (`r0-spec-pb-search`):  ±  ( runs).

| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| diff | g050a | 48 | r1 | 19 | 5103 |  | 36.7 | 47.7 |  |  |  |
| diff | g050a | 48 | r2-git | 23 | 6302 | 3/4/0 | 36.7 | 47.6 |  |  |  |
| diff | g050a | 48 | r2-rw | 27 | 7077 |  | 36.7 | 49.8 |  |  |  |
| diff | g050a | 48 | r3-rw | 34 | 15761 |  | 36.7 | 59.4 |  |  |  |
| diff | g050b | 52 | r1 | 29 | 9300 |  | 36.4 | 51.9 |  |  |  |
| diff | g050b | 52 | r2-git | 45 | 12776 | 13/8/0 | 36.4 | 53.9 |  |  |  |
| diff | g050b | 52 | r3-git | 58 | 16355 | 10/10/0 |  |  |  |  |  |
| diff | g100a | 95 | r1 | 27 | 8569 |  |  |  |  |  |  |
| read | g050a | 48 | r1 | 28 | 6057 |  | 36.7 | 35.2 |  |  |  |
| read | g050b | 52 | r1 | 22 | 6057 |  | 36.4 | 46.5 |  |  |  |
| read | g100a | 95 | r1 | 25 | 6464 |  | 38.1 | 46.5 |  |  |  |
| read | g100b | 101 | r1 | 26 | 6687 |  | 41.2 | 49.6 |  |  |  |
| read | n200 | 200 | r1 | 23 | 10066 |  | 38.2 | 46.6 |  |  |  |
| read | n527 | 527 | r1 | 39 | 15861 |  | 37.9 | 48.0 |  |  |  |
