# Concurrency trial report

| Total concurrency | Tasks | Answers | Clean | Peak calls | Minutes | Answers/hour | Transport errors |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 12 | 12 | 12 | 6 | 4.5 | 159.4 | 0 |
| 10 | 20 | 20 | 20 | 10 | 5.5 | 218.9 | 0 |
| 20 | 40 | 40 | 40 | 20 | 5.1 | 473.5 | 0 |
| 40 | 80 | 80 | 70 | 40 | 10.1 | 473.5 | 0 |
| 60 | 120 | 120 | 119 | 60 | 7.2 | 1004.5 | 0 |

Selected total concurrency: 60. Main-task throughput extrapolation: 11.0–16.9 hours (0.5–0.7 days). Sequential reflection, changing document/condition mix, subscription throttling and scoring can extend this. Trials are standard experiment outputs, not extra repetitions.
