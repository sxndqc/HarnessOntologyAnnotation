# Scores (pipeline/score.py)

juːmæʧ: F1 of the counts summed over a language's files; AnCast++: mean over the files (comprehensive, sentence, modal, temporal, coref). en-0008 is left out of en. Settings: the mean of the wordings r1 and r2 (both must be there).

## arp

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 2 | 16.58 | 46.95 | 49.40 | 70.33 | 31.25 | 26.10 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 2 | 10.53 | 31.77 | 32.95 | 63.62 | 0.65 | 25.83 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 2 | 15.26 | 39.50 | 41.42 | 62.65 | 21.20 | 22.95 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 2 | 19.03 | 46.92 | 48.70 | 69.12 | 25.55 | 32.85 | 2 |
| st-orange/release | 2 | 7.81 | 16.75 | 23.00 | 1.20 | 0.00 | 0.00 | 1 |
| st-sema/release | 2 | 11.14 | 15.95 | 14.50 | 47.40 | 0.00 | 0.00 | 1 |

## cs

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 5 | 34.77 | 47.64 | 49.69 | 0.00 | 0.00 | 19.00 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 5 | 28.30 | 36.87 | 43.13 | 0.00 | 0.00 | 17.21 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 5 | 31.37 | 42.71 | 45.13 | 0.00 | 0.00 | 13.39 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 5 | 35.41 | 45.51 | 48.13 | 0.00 | 0.00 | 12.48 | 2 |
| st-orange/release | 5 | 15.87 | 33.88 | 35.84 | 0.00 | 0.00 | 0.00 | 1 |
| st-sema/release | 5 | 26.37 | 29.98 | 31.62 | 0.00 | 0.00 | 0.00 | 1 |

## en

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 4 | 33.12 | 44.53 | 54.03 | 24.95 | 14.84 | 18.89 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 4 | 30.02 | 34.07 | 43.06 | 17.98 | 3.49 | 15.48 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 4 | 31.28 | 39.48 | 46.94 | 25.40 | 11.98 | 18.40 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 4 | 32.96 | 42.60 | 51.69 | 24.23 | 13.35 | 20.52 | 2 |
| st-orange/release | 4 | 21.42 | 24.48 | 30.77 | 0.00 | 0.00 | 0.00 | 1 |
| st-sema/release | 4 | 18.08 | 23.43 | 27.75 | 12.48 | 0.00 | 0.00 | 1 |

## it

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 1 | 37.31 | 44.80 | 52.55 | 0.00 | 0.00 | 0.00 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 28.78 | 31.60 | 36.80 | 0.00 | 0.00 | 0.00 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 37.03 | 40.90 | 47.75 | 0.00 | 0.00 | 0.00 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 1 | 37.87 | 43.25 | 50.85 | 0.00 | 0.00 | 0.00 | 2 |
| st-orange/release | 1 | 13.94 | 19.60 | 19.60 | 0.00 | 0.00 | 0.00 | 1 |
| st-sema/release | 1 | 20.52 | 24.10 | 25.30 | 0.00 | 0.00 | 0.00 | 1 |

## la

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 1 | 27.22 | 43.25 | 45.80 | 58.55 | 24.95 | 13.90 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 24.91 | 35.30 | 38.45 | 53.30 | 4.25 | 20.05 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 30.45 | 47.85 | 51.25 | 59.20 | 25.80 | 24.55 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 1 | 29.41 | 46.20 | 49.30 | 57.75 | 24.65 | 23.30 | 2 |
| st-orange/release | 1 | 17.24 | 25.50 | 30.60 | 0.00 | 0.00 | 0.00 | 1 |
| st-sema/release | 1 | 18.68 | 22.40 | 22.90 | 38.10 | 0.00 | 0.00 | 1 |

## nv

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 1 | 34.41 | 39.05 | 42.65 | 53.40 | 21.05 | 20.20 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 1 | 31.80 | 30.70 | 33.45 | 52.05 | 3.15 | 14.15 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 1 | 35.33 | 38.35 | 42.35 | 56.70 | 19.20 | 14.25 | 2 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 1 | 36.67 | 40.00 | 44.80 | 55.80 | 15.10 | 19.85 | 2 |
| st-orange/release | 1 | 20.78 | 15.20 | 18.80 | 0.00 | 0.00 | 0.00 | 1 |
| st-sema/release | 1 | 12.63 | 12.80 | 11.80 | 35.60 | 0.00 | 0.00 | 1 |

## zh

| setting | files | juːmæʧ | AnCast++ comp | sent | modal | temporal | coref | runs |
|---|---|---|---|---|---|---|---|---|
| a2-sentence-round2/gpt-6.1-sol-medium-r* | 15 | 47.73 | 43.51 | 46.84 | 57.36 | 21.94 | 6.08 | 2 |
| g0-oneline-round2/gpt-6.1-sol-medium-r* | 15 | 40.89 | 35.13 | 40.27 | 49.75 | 4.29 | 3.71 | 2 |
| g2-full-file-round2/gpt-6.1-sol-medium-r* | 15 | 43.26 | 38.63 | 43.34 | 48.67 | 13.79 | 4.64 | 2 |
| pilot-api-a1-sentence-propbank/claude-opus-5-5-v2 | 2 | 49.21 | 41.05 | 42.60 | 54.90 | 33.45 | 7.85 | 1 |
| pilot-api-a1-sentence-propbank/gpt-6.1-sol-medium | 2 | 47.26 | 37.95 | 40.70 | 51.00 | 24.60 | 6.65 | 1 |
| pilot-api-a2-sentence-all/claude-opus-5-5-v2 | 2 | 50.82 | 44.60 | 46.75 | 58.55 | 33.45 | 12.70 | 1 |
| pilot-api-a2-sentence-all/gpt-6.1-sol-medium | 2 | 51.57 | 42.80 | 45.35 | 54.80 | 32.80 | 5.25 | 1 |
| pilot-api-s1-abridged/claude-opus-5-5-v2 | 2 | 49.03 | 40.25 | 40.65 | 60.20 | 33.05 | 3.00 | 1 |
| pilot-api-s1-abridged/gpt-6.1-sol-medium | 2 | 47.84 | 38.45 | 40.60 | 53.95 | 27.10 | 5.70 | 1 |
| pilot-api-s1-full/claude-opus-5-5-v2 | 2 | 49.27 | 40.30 | 40.65 | 58.20 | 35.95 | 2.60 | 1 |
| pilot-api-s1-full/gpt-6.1-sol-medium | 2 | 45.02 | 34.75 | 36.30 | 51.65 | 22.40 | 2.15 | 1 |
| pilot-api-s2-gold/claude-opus-5-5-v2 | 2 | 49.52 | 40.20 | 42.40 | 55.00 | 29.15 | 8.40 | 1 |
| pilot-api-s2-gold/gpt-6.1-sol-medium | 2 | 48.91 | 40.30 | 42.55 | 51.90 | 33.00 | 6.55 | 1 |
| pilot-api-s2-propbank/claude-opus-5-5-v2 | 2 | 48.08 | 39.75 | 41.15 | 56.30 | 31.85 | 9.15 | 1 |
| pilot-api-s2-propbank/gpt-6.1-sol-medium | 2 | 47.43 | 38.85 | 41.15 | 53.15 | 25.35 | 11.55 | 1 |
| pilot-api-s2-search/claude-opus-5-5-v2 | 2 | 50.03 | 42.50 | 43.90 | 56.50 | 37.35 | 5.15 | 1 |
| pilot-api-s2-search/gpt-6.1-sol-medium | 2 | 48.39 | 40.60 | 43.80 | 51.70 | 24.30 | 10.65 | 1 |
| pilot-api-s3-all/claude-opus-5-5-v2 | 2 | 48.77 | 39.30 | 41.10 | 55.50 | 27.95 | 5.10 | 1 |
| pilot-api-s3-all/gpt-6.1-sol-medium | 2 | 50.12 | 40.40 | 42.40 | 53.25 | 31.25 | 10.70 | 1 |
| pilot-cc-s1-abridged/claude-code | 2 | 49.16 | 41.05 | 42.90 | 59.90 | 30.10 | 6.65 | 1 |
| pilot-cc-s1-full/claude-code | 2 | 41.78 | 38.60 | 39.85 | 55.90 | 28.70 | 6.90 | 1 |
| pilot-cc-s2-gold/claude-code | 2 | 49.65 | 42.25 | 44.35 | 56.90 | 32.50 | 9.40 | 1 |
| pilot-cc-s2-propbank/claude-code | 2 | 50.85 | 43.05 | 44.55 | 61.10 | 32.00 | 4.65 | 1 |
| pilot-cc-s2-search/claude-code | 2 | 49.26 | 41.05 | 42.00 | 57.70 | 36.00 | 8.20 | 1 |
| s3-tools-round2/gpt-6.1-sol-medium-r* | 15 | 45.18 | 40.80 | 45.14 | 50.12 | 18.84 | 5.88 | 2 |
| st-orange/release | 15 | 36.34 | 30.87 | 33.07 | 33.76 | 7.30 | 0.00 | 1 |
| st-sema/release | 15 | 25.78 | 28.16 | 27.52 | 47.78 | 0.00 | 0.00 | 1 |

