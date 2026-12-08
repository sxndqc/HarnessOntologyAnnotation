# Scores (Claude Sonnet 5.5, effort medium)

AnCast++ F (mean over the documents) and juːmæʧ (counts summed); mean over the runs, ± the standard deviation of the runs where a condition has several.

## all (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036, en-0005, cs-0001, cs-0002, cs-0003, cs-0004, arp-0003, arp-0005, nv-0004)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## zh (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|
| g0-oneline | 5 | 36.8 ± 1.7 | 39.0 ± 1.9 | 57.1 ± 3.0 | 7.7 ± 3.1 | 4.3 ± 1.3 | 40.6 ± 2.7 | 0.0 |
| g1-spec | 4 | 38.6 ± 0.4 | 41.0 ± 0.5 | 53.8 ± 1.2 | 19.6 ± 0.2 | 4.7 ± 0.8 | 42.2 ± 0.9 | 0.0 |
| g2-full-ctx | 5 | 34.1 ± 0.9 | 35.5 ± 1.1 | 52.7 ± 0.8 | 15.2 ± 3.2 | 4.9 ± 0.8 | 35.9 ± 1.3 | 0.0 |
| g3-search | 4 | 37.3 ± 1.3 | 39.0 ± 1.3 | 53.4 ± 3.8 | 14.5 ± 2.3 | 5.5 ± 0.9 | 40.2 ± 1.7 | 4.3 |
| g3-search-guide | 5 | 37.4 ± 1.3 | 39.1 ± 1.4 | 53.0 ± 0.5 | 17.3 ± 3.9 | 5.4 ± 2.4 | 40.4 ± 1.9 | 5.4 |
| l1-propbank | 5 | 38.2 ± 1.3 | 40.4 ± 1.5 | 54.2 ± 2.7 | 14.9 ± 2.6 | 4.8 ± 1.1 | 41.5 ± 1.1 | 1.9 |
| d1-fewshot-fixed | 4 | 41.9 ± 2.0 | 44.3 ± 2.5 | 55.9 ± 1.8 | 19.7 ± 2.6 | 7.3 ± 1.1 | 46.8 ± 1.8 | 0.0 |
| d2-fewshot-retr | 5 | 42.6 ± 0.8 | 45.1 ± 1.2 | 57.4 ± 0.7 | 19.6 ± 3.0 | 5.1 ± 1.7 | 47.4 ± 0.9 | 0.0 |
| d3-gold-search | 4 | 40.0 ± 1.3 | 42.6 ± 1.3 | 55.2 ± 4.2 | 13.4 ± 3.4 | 4.8 ± 1.8 | 44.7 ± 1.7 | 2.9 |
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
| d5-diff-free-n050-r1 | 1 | 36.2 | 37.3 | 52.8 | 14.6 | 3.3 | 39.5 | 0.0 |
| d5-diff-free-n100-r1 | 1 | 38.3 | 38.4 | 65.0 | 16.2 | 7.0 | 42.8 | 0.0 |
| d5-diff-free-n100-r2 | 1 | 38.5 | 38.9 | 64.9 | 12.7 | 5.9 | 41.7 | 0.0 |
| d5-diff-free-n200-r1 | 1 | 40.5 | 43.1 | 56.6 | 17.3 | 5.4 | 45.2 | 0.0 |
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
