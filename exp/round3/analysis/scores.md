# Scores (pipeline/score.py)

juːmæʧ: F1 of the counts summed over a language's files; AnCast++: mean over the files (comprehensive, sentence, modal, temporal, coref). en-0008 is left out of en. Settings: the mean of the wordings r1 and r2 (both must be there).

## arp

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 2 | 10.53 | 31.77 | 32.95 | 63.62 | 0.65 | 25.83 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 2 | 15.26 | 39.50 | 41.42 | 62.65 | 21.20 | 22.95 | 2 |

## cs

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 5 | 28.30 | 36.87 | 43.13 | 0.00 | 0.00 | 17.21 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 5 | 31.37 | 42.71 | 45.13 | 0.00 | 0.00 | 13.39 | 2 |

## en

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 4 | 30.02 | 34.07 | 43.06 | 17.98 | 3.49 | 15.48 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 4 | 31.28 | 39.48 | 46.94 | 25.40 | 11.98 | 18.40 | 2 |

## it

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 28.78 | 31.60 | 36.80 | 0.00 | 0.00 | 0.00 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 37.03 | 40.90 | 47.75 | 0.00 | 0.00 | 0.00 | 2 |

## la

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 24.91 | 35.30 | 38.45 | 53.30 | 4.25 | 20.05 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 30.45 | 47.85 | 51.25 | 59.20 | 25.80 | 24.55 | 2 |

## nv

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 31.80 | 30.70 | 33.45 | 52.05 | 3.15 | 14.15 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 35.33 | 38.35 | 42.35 | 56.70 | 19.20 | 14.25 | 2 |

## zh

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 15 | 40.89 | 35.13 | 40.27 | 49.75 | 4.29 | 3.71 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 15 | 43.26 | 38.63 | 43.34 | 48.67 | 13.79 | 4.64 | 2 |

