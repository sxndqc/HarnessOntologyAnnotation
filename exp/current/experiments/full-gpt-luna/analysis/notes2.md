# Notes of the second reflection design

Annotation with the specification, the PropBank lookup and the guideline search; the notes come after the specification. `train`: the notes' own practice group, two annotations with the notes; `without`: the same group, the two annotations without notes. `test`: the Chinese test documents, AnCast++ comp, mean and standard deviation over the runs.

Test without notes (`r0-spec-pb-search`): 20.7 ± 1.5 (6 runs).

| method | group | sentences | notes | bullets | characters | edits +/~/- | without | train | test | sd | runs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| diff | g050a | 48 | r1 | 22 | 8843 |  | 21.8 | 29.9 | 27.6 | 1.4 | 6 |
| diff | g050a | 48 | r2-git | 26 | 10747 | 4/11/0 | 21.8 | 28.1 | 25.7 | 1.3 | 6 |
| diff | g050a | 48 | r2-rw | 26 | 12059 |  | 21.8 | 28.7 | 27.3 | 0.9 | 6 |
| diff | g050b | 52 | r1 | 17 | 7255 |  | 15.7 | 29.0 | 25.7 | 1.7 | 6 |
| diff | g050b | 52 | r2-git | 24 | 10700 | 7/6/0 | 15.7 | 28.4 | 29.3 | 0.8 | 6 |
| diff | g050b | 52 | r2-rw | 25 | 10633 |  | 15.7 | 31.6 | 26.7 | 1.5 | 6 |
| diff | g050b | 52 | r3-rw | 31 | 12833 |  | 15.7 | 25.6 | 28.1 | 1.5 | 6 |
| diff | g100a | 95 | r1 | 24 | 9881 |  | 21.8 | 24.8 | 26.8 | 1.1 | 6 |
| diff | g100a | 95 | r2-git | 40 | 16800 | 16/10/0 | 21.8 | 24.8 | 27.9 | 1.4 | 6 |
| diff | g100a | 95 | r2-rw | 33 | 14373 |  | 21.8 | 29.8 | 26.9 | 0.6 | 6 |
| diff | g100a | 95 | r3-rw | 37 | 14433 |  | 21.8 | 29.3 | 27.3 | 1.0 | 6 |
| diff | g100b | 101 | r1 | 26 | 11262 |  | 19.4 | 32.1 | 25.9 | 0.4 | 6 |
| diff | g100b | 101 | r2-git | 47 | 20053 | 21/8/0 | 19.4 | 30.5 | 29.4 | 1.3 | 6 |
| diff | g100b | 101 | r2-rw | 36 | 16320 |  | 19.4 | 34.0 | 29.1 | 1.0 | 6 |
| diff | g100b | 101 | r3-rw | 42 | 18489 |  | 19.4 | 30.3 | 26.9 | 0.5 | 6 |
| diff | n200 | 200 | r1 | 32 | 14112 |  | 21.5 | 25.1 | 26.5 | 0.7 | 6 |
| diff | n200 | 200 | r2-git | 71 | 32949 | 39/17/0 | 21.5 | 35.4 | 30.6 | 1.3 | 6 |
| diff | n200 | 200 | r3-git | 113 | 50994 | 42/9/0 | 21.5 | 38.0 | 31.6 | 1.4 | 6 |
| diff | n200 | 200 | r2-rw | 43 | 17274 |  | 21.5 | 26.5 | 28.0 | 1.6 | 6 |
| diff | n200 | 200 | r3-rw | 47 | 17997 |  | 21.5 | 26.5 | 26.2 | 1.2 | 6 |
| diff | n527 | 527 | r1 | 38 | 15092 |  | 18.4 | 26.0 | 27.1 | 0.8 | 6 |
| diff | n527 | 527 | r2-git | 149 | 63186 | 111/20/0 | 18.4 | 30.1 | 30.2 | 0.8 | 6 |
| diff | n527 | 527 | r3-git | 246 | 104385 | 98/22/1 | 18.4 | 30.1 | 30.6 | 0.9 | 6 |
| diff | n527 | 527 | r2-rw | 47 | 20887 |  | 18.4 | 19.3 | 28.0 | 1.1 | 6 |
| gepa | n527 | 527 | final | 41 | 33727 |  | 18.4 | 27.1 | 27.9 | 0.8 | 6 |
| read | g050a | 48 | r1 | 16 | 6639 |  | 21.8 | 20.9 | 25.9 | 0.7 | 6 |
| read | g050b | 52 | r1 | 15 | 6011 |  | 15.7 | 31.4 | 26.7 | 1.2 | 6 |
| read | g100a | 95 | r1 | 22 | 8104 |  | 21.8 | 27.1 | 25.5 | 1.1 | 6 |
| read | g100b | 101 | r1 | 23 | 7998 |  | 19.4 | 31.9 | 26.8 | 1.7 | 6 |
| read | n200 | 200 | r1 | 26 | 9221 |  | 21.5 | 25.1 | 25.8 | 0.9 | 6 |
| read | n527 | 527 | r1 | 36 | 13599 |  | 18.4 | 21.1 | 25.9 | 1.1 | 6 |
