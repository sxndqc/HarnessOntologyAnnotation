# Scores (Claude Sonnet 5.5, effort medium)

AnCast++ F (mean over the documents) and juːmæʧ (counts summed); mean over the runs, ± the standard deviation of the runs where a condition has several.

## all (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036, en-0005, cs-0001, cs-0002, cs-0003, cs-0004, arp-0003, arp-0005, nv-0004)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|

## zh (zh-0021, zh-0022, zh-0023, zh-0024, zh-0026, zh-0027, zh-0028, zh-0029, zh-0030, zh-0031, zh-0032, zh-0033, zh-0034, zh-0035, zh-0036)

| condition | runs | comp | sent | modal | temporal | coref | juːmæʧ | lookups per doc |
|---|---|---|---|---|---|---|---|---|
| g0-oneline | 4 | 36.2 ± 1.2 | 38.4 ± 1.5 | 56.2 ± 2.4 | 7.2 ± 3.3 | 3.9 ± 0.9 | 39.8 ± 2.3 | 0.0 |
| g1-spec | 3 | 38.6 ± 0.4 | 40.8 ± 0.5 | 53.9 ± 1.4 | 19.5 ± 0.2 | 4.7 ± 1.0 | 42.0 ± 1.0 | 0.0 |
| g2-full-ctx | 4 | 33.7 ± 0.6 | 35.1 ± 0.7 | 52.7 ± 0.9 | 14.5 ± 3.2 | 5.0 ± 0.8 | 35.5 ± 1.2 | 0.0 |
| g3-search | 3 | 37.1 ± 1.5 | 38.7 ± 1.5 | 52.7 ± 4.3 | 13.7 ± 2.0 | 5.2 ± 1.0 | 40.4 ± 2.1 | 4.1 |
| g3-search-guide | 4 | 37.2 ± 1.4 | 38.9 ± 1.6 | 52.9 ± 0.5 | 16.4 ± 3.9 | 5.3 ± 2.7 | 40.1 ± 2.1 | 5.3 |
| l1-propbank | 4 | 38.0 ± 1.4 | 40.2 ± 1.7 | 54.2 ± 3.1 | 14.1 ± 2.1 | 4.4 ± 0.9 | 41.2 ± 1.0 | 1.8 |
| d1-fewshot-fixed | 3 | 41.5 ± 2.2 | 43.7 ± 2.7 | 55.9 ± 2.2 | 19.1 ± 2.8 | 7.3 ± 1.3 | 46.5 ± 2.1 | 0.0 |
| d2-fewshot-retr | 4 | 42.5 ± 0.8 | 44.9 ± 1.3 | 57.6 ± 0.6 | 18.4 ± 1.7 | 4.8 ± 1.9 | 47.2 ± 0.9 | 0.0 |
| d3-gold-search | 3 | 39.8 ± 1.5 | 42.3 ± 1.5 | 54.2 ± 4.6 | 12.9 ± 3.9 | 4.7 ± 2.2 | 44.3 ± 1.8 | 2.8 |
| d4-gepa-free-n050-r1 | 1 | 39.1 | 41.7 | 53.9 | 18.6 | 3.9 | 42.4 | 0.0 |
| d4-gepa-free-n050-r2 | 1 | 38.7 | 41.0 | 53.2 | 19.0 | 4.5 | 42.6 | 0.0 |
| d4-gepa-free-n100-r2 | 1 | 37.5 | 36.5 | 67.5 | 19.4 | 4.6 | 40.2 | 0.0 |
| d4-gepa-free-n200-r1 | 1 | 38.2 | 39.8 | 58.3 | 20.1 | 3.4 | 41.9 | 0.0 |
| d4-gepa-induce-n050-r1 | 1 | 39.7 | 41.3 | 53.6 | 15.5 | 6.8 | 43.6 | 0.0 |
| d4-gepa-induce-n050-r2 | 1 | 39.8 | 40.7 | 56.6 | 18.4 | 2.7 | 43.5 | 0.0 |
| d4-gepa-induce-n100-r1 | 1 | 39.8 | 41.0 | 54.9 | 17.0 | 4.4 | 43.6 | 0.0 |
| d4-gepa-induce-n100-r2 | 1 | 38.6 | 39.5 | 58.1 | 12.4 | 4.0 | 41.4 | 0.0 |
| d4-gepa-induce-n200-r1 | 1 | 39.8 | 41.5 | 59.5 | 13.8 | 2.9 | 43.5 | 0.0 |
| d4-gepa-induce-n200-r2 | 1 | 38.3 | 39.9 | 54.5 | 17.8 | 4.6 | 40.3 | 0.0 |
| d5-diff-free-n050-r1 | 1 | 36.2 | 37.3 | 52.8 | 14.6 | 3.3 | 39.5 | 0.0 |
| d5-diff-free-n100-r1 | 1 | 38.3 | 38.4 | 65.0 | 16.2 | 7.0 | 42.8 | 0.0 |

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
