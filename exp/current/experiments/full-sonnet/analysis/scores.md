# Scores (Claude Sonnet 5.5, effort medium)

AnCast++ F (mean over the documents) and juːmæʧ (counts summed); mean over the runs, ± the standard deviation of the runs where a condition has several.

## all (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036, en-0005, cs-0001, cs-0002, cs-0003, cs-0004, arp-0003, arp-0005, nv-0004)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## zh (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|
| g0-oneline | 6 | 36.3 ± 1.9 | 38.3 ± 2.3 | 56.2 ± 3.5 | 7.0 ± 3.3 | 4.2 ± 1.2 | 40.1 ± 2.8 | 0.0 |
| g1-spec | 5 | 38.5 ± 0.5 | 40.6 ± 0.9 | 54.2 ± 1.3 | 18.6 ± 2.2 | 4.7 ± 0.7 | 41.6 ± 1.5 | 0.0 |
| g2-full-ctx | 6 | 33.9 ± 0.9 | 35.3 ± 1.0 | 52.0 ± 1.7 | 14.4 ± 3.5 | 5.1 ± 0.8 | 35.7 ± 1.2 | 0.0 |
| g3-search | 5 | 36.7 ± 1.7 | 38.3 ± 1.9 | 52.2 ± 4.2 | 13.9 ± 2.4 | 5.2 ± 1.0 | 39.7 ± 1.9 | 3.9 |
| g3-search-guide | 6 | 36.7 ± 2.1 | 38.3 ± 2.4 | 52.8 ± 0.7 | 16.1 ± 4.7 | 5.2 ± 2.2 | 39.5 ± 2.7 | 4.9 |
| l1-propbank | 5 | 38.2 ± 1.3 | 40.4 ± 1.5 | 54.2 ± 2.7 | 14.9 ± 2.6 | 4.8 ± 1.1 | 41.5 ± 1.1 | 1.9 |
| d1-fewshot-fixed | 5 | 41.5 ± 1.9 | 43.9 ± 2.3 | 55.5 ± 1.7 | 19.0 ± 2.8 | 7.5 ± 1.1 | 46.2 ± 1.9 | 0.0 |
| d2-fewshot-retr | 6 | 42.2 ± 1.4 | 44.5 ± 1.7 | 56.9 ± 1.4 | 18.8 ± 3.4 | 5.2 ± 1.6 | 47.0 ± 1.2 | 0.0 |
| d3-gold-search | 5 | 39.7 ± 1.3 | 42.2 ± 1.4 | 54.5 ± 4.0 | 13.0 ± 3.1 | 5.1 ± 1.7 | 44.4 ± 1.6 | 2.7 |
| d4-gepa-free-n050-r1 | 1 | 39.1 | 41.7 | 53.9 | 18.6 | 3.9 | 42.4 | 0.0 |
| d4-gepa-free-n050-r2 | 1 | 38.7 | 41.0 | 53.2 | 19.0 | 4.5 | 42.6 | 0.0 |
| d4-gepa-free-n100-r2 | 1 | 37.5 | 36.5 | 67.5 | 19.4 | 4.6 | 40.2 | 0.0 |
| d4-gepa-free-n200-r1 | 1 | 38.2 | 39.8 | 58.3 | 20.1 | 3.4 | 41.9 | 0.0 |
| d4-gepa-free-n200-r2 | 1 | 38.9 | 40.4 | 60.3 | 18.6 | 4.0 | 41.4 | 0.0 |
| d4-gepa-induce-n050-r1 | 1 | 39.7 | 41.3 | 53.6 | 15.5 | 6.8 | 43.6 | 0.0 |
| d4-gepa-induce-n050-r2 | 1 | 39.8 | 40.7 | 56.6 | 18.4 | 2.7 | 43.5 | 0.0 |
| d4-gepa-induce-n100-r1 | 1 | 39.8 | 41.0 | 54.9 | 17.0 | 4.4 | 43.6 | 0.0 |
| d4-gepa-induce-n100-r2 | 1 | 38.6 | 39.5 | 58.1 | 12.4 | 4.0 | 41.4 | 0.0 |
| d4-gepa-induce-n200-r1 | 1 | 39.8 | 41.5 | 59.5 | 13.8 | 2.9 | 43.5 | 0.0 |
| d4-gepa-induce-n200-r2 | 1 | 38.3 | 39.9 | 54.5 | 17.8 | 4.6 | 40.3 | 0.0 |
| d4-gepa-induce-n527-r1 | 1 | 39.2 | 42.1 | 53.1 | 16.4 | 3.3 | 43.2 | 0.0 |
| d4-gepa-induce-n527-r2 | 1 | 38.8 | 41.8 | 52.7 | 16.7 | 3.2 | 43.5 | 0.0 |
| d5-diff-free-n050-r1 | 1 | 36.2 | 37.3 | 52.8 | 14.6 | 3.3 | 39.5 | 0.0 |
| d5-diff-free-n100-r1 | 1 | 38.3 | 38.4 | 65.0 | 16.2 | 7.0 | 42.8 | 0.0 |
| d5-diff-free-n100-r2 | 1 | 38.5 | 38.9 | 64.9 | 12.7 | 5.9 | 41.7 | 0.0 |
| d5-diff-free-n200-r1 | 1 | 40.5 | 43.1 | 56.6 | 17.3 | 5.4 | 45.2 | 0.0 |
| d5-diff-free-n527-r1 | 1 | 38.5 | 41.4 | 54.8 | 13.6 | 5.1 | 42.5 | 0.0 |
| d5-diff-induce-n100-r2 | 1 | 38.7 | 40.5 | 57.9 | 12.7 | 2.7 | 42.4 | 0.0 |
| d5-diff-induce-n200-r2 | 1 | 38.7 | 40.2 | 56.1 | 20.8 | 4.4 | 41.6 | 0.0 |

## en (en-0005)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## cs (cs-0001, cs-0002, cs-0003, cs-0004)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## arp (arp-0003, arp-0005)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## nv (nv-0004)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|
