# Notes of the second reflection design

Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. `train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.

Test without notes (`r0-spec-pb-search`):  ±  ( runs).

| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| diff | g050a | 48 | r1 | 30 | 5529 |  | 31.3 | 30.8 |  |  |  |
| diff | g050a | 48 | r2-git | 34 | 6791 | 4/2/0 | 31.3 | 43.5 |  |  |  |
| diff | g050a | 48 | r3-git | 39 | 8541 | 5/5/0 | 31.3 | 47.9 |  |  |  |
| diff | g050a | 48 | r2-rw | 33 | 7637 |  | 31.3 | 48.5 |  |  |  |
| diff | g050a | 48 | r3-rw | 35 | 8641 |  | 31.3 | 52.4 |  |  |  |
| diff | g050b | 52 | r1 | 17 | 6006 |  | 30.3 | 39.7 |  |  |  |
| diff | g050b | 52 | r2-git | 32 | 10358 | 13/6/0 | 30.3 | 51.3 |  |  |  |
| diff | g050b | 52 | r3-git | 41 | 14710 | 8/9/0 | 30.3 | 51.1 |  |  |  |
| diff | g050b | 52 | r2-rw | 31 | 15655 |  | 30.3 | 45.8 |  |  |  |
| diff | g050b | 52 | r3-rw | 36 | 19083 |  | 30.3 | 55.7 |  |  |  |
| diff | g100a | 95 | r1 | 24 | 8549 |  | 31.8 | 44.7 |  |  |  |
| diff | g100a | 95 | r2-git | 42 | 11895 | 14/9/0 | 31.8 | 44.9 |  |  |  |
| diff | g100a | 95 | r3-git | 61 | 16135 | 12/12/0 | 31.8 | 49.6 |  |  |  |
| diff | g100a | 95 | r2-rw | 32 | 14621 |  | 31.8 | 52.0 |  |  |  |
| diff | g100a | 95 | r3-rw | 38 | 12600 |  | 31.8 | 44.5 |  |  |  |
| diff | g100b | 101 | r1 | 22 | 8201 |  | 34.2 | 37.3 |  |  |  |
| diff | g100b | 101 | r2-git | 43 | 14194 | 14/12/0 | 34.2 | 33.8 |  |  |  |
| diff | g100b | 101 | r2-rw | 30 | 19237 |  | 34.2 | 54.2 |  |  |  |
| diff | g100b | 101 | r3-rw | 35 | 20661 |  | 34.2 | 36.8 |  |  |  |
| diff | n200 | 200 | r1 | 26 | 12242 |  | 32.3 | 44.6 |  |  |  |
| diff | n200 | 200 | r2-git | 52 | 18647 | 14/25/2 | 32.3 | 47.7 |  |  |  |
| diff | n200 | 200 | r3-git | 79 | 25653 | 21/18/0 | 32.3 | 47.0 |  |  |  |
| diff | n200 | 200 | r2-rw | 31 | 13125 |  | 32.3 | 47.6 |  |  |  |
| diff | n200 | 200 | r3-rw | 40 | 17920 |  | 32.3 | 47.7 |  |  |  |
| diff | n527 | 527 | r1 | 23 | 14173 |  | 30.2 | 31.3 |  |  |  |
| diff | n527 | 527 | r2-git | 103 | 35866 | 63/37/0 | 30.2 | 42.8 |  |  |  |
| diff | n527 | 527 | r3-git | 156 | 57469 | 51/34/0 | 30.2 | 46.0 |  |  |  |
| diff | n527 | 527 | r2-rw | 23 | 19973 |  | 30.2 | 40.5 |  |  |  |
| diff | n527 | 527 | r3-rw | 27 | 28350 |  | 30.2 | 43.7 |  |  |  |
| gepa | n527 | 527 | final | 3 | 14350 |  | 30.2 | 37.4 |  |  |  |
| read | g050a | 48 | r1 | 21 | 7203 |  | 31.3 | 42.9 |  |  |  |
| read | g050b | 52 | r1 | 23 | 6503 |  | 30.3 | 41.5 |  |  |  |
| read | g100a | 95 | r1 | 20 | 6009 |  | 31.8 | 37.3 |  |  |  |
| read | g100b | 101 | r1 | 20 | 7299 |  | 34.2 | 48.8 |  |  |  |
| read | n200 | 200 | r1 | 23 | 10536 |  | 32.3 | 45.2 |  |  |  |
| read | n527 | 527 | r1 | 28 | 15475 |  | 30.2 | 35.5 |  |  |  |
