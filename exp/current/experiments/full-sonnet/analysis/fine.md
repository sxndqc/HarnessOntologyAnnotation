# Fine-grained scores (umrjudge)

F1 of each check, the units of the group's documents pooled; mean over the runs ± their standard deviation. A run counts for a group only if it has all its documents.

## zh (15 documents)

| check | g0-oneline | g1-spec | g2-full-ctx | g3-search | g3-search-guide | l1-propbank | d1-fewshot-fixed | d2-fewshot-retr | d3-gold-search |
|---|---|---|---|---|---|---|---|---|---|
| runs | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| a_event_found | 95.0 | 94.1 | 93.8 | 94.0 | 94.4 | 92.8 | 95.1 | 95.5 | 94.5 |
| a_event_concept | 73.1 | 83.5 | 63.7 | 83.0 | 80.5 | 81.8 | 84.1 | 84.6 | 82.0 |
| a_entity_found | 91.0 | 89.3 | 90.4 | 86.1 | 89.7 | 84.7 | 92.2 | 92.2 | 90.2 |
| a_entity_concept | 66.5 | 72.1 | 56.9 | 68.8 | 71.0 | 71.0 | 79.0 | 78.1 | 73.2 |
| b_event_sense | 83.4 | 82.9 | 76.1 | 82.0 | 80.4 | 79.0 | 80.0 | 82.2 | 82.1 |
| c_aspect | 59.9 | 58.2 | 60.0 | 58.1 | 57.6 | 54.5 | 54.8 | 60.5 | 59.8 |
| c_modstr |  |  |  |  |  |  |  |  |  |
| c_polarity | 61.9 | 57.4 | 54.9 | 58.6 | 56.4 | 54.2 | 57.9 | 62.5 | 60.8 |
| c_refer | 56.1 | 50.9 | 40.0 | 53.3 | 44.9 | 49.4 | 63.9 | 53.2 | 48.8 |
| c_other_attributes | 47.2 | 43.8 | 52.3 | 39.0 | 48.4 | 39.7 | 55.3 | 53.7 | 50.6 |
| d_core_args_event | 48.3 | 46.5 | 41.1 | 46.7 | 46.0 | 52.1 | 51.2 | 49.3 | 47.1 |
| d_core_args_abstract | 12.9 | 46.3 | 24.9 | 34.3 | 46.4 | 36.4 | 43.5 | 42.7 | 41.6 |
| d_peripheral_event | 36.2 | 33.3 | 34.3 | 32.4 | 30.0 | 30.6 | 35.8 | 41.0 | 34.4 |
| d_peripheral_entity | 29.5 | 31.2 | 30.0 | 28.9 | 32.3 | 28.7 | 39.3 | 39.3 | 34.1 |
| e_core_labels | 71.1 | 70.8 | 74.9 | 72.3 | 75.0 | 79.6 | 77.8 | 76.8 | 74.7 |
| e_peripheral_labels | 70.0 | 72.6 | 74.5 | 72.1 | 74.9 | 73.6 | 78.2 | 80.0 | 74.7 |
| f_name_tokens | 59.2 | 58.3 | 57.0 | 57.7 | 57.6 | 63.5 | 60.9 | 62.9 | 60.9 |
| h_temporal | 11.2 | 17.4 | 15.0 | 16.8 | 19.1 | 16.3 | 22.1 | 21.2 | 15.9 |
| i_modal | 59.1 | 55.1 | 53.7 | 55.2 | 53.3 | 55.2 | 56.7 | 60.1 | 59.7 |
| j_coref_chain | 5.4 | 7.7 | 5.8 | 9.7 | 8.3 | 7.2 | 8.3 | 6.2 | 10.6 |
| j_coref_subset | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| k_doc_format | 93.9 | 96.3 | 93.1 | 95.8 | 96.0 | 94.2 | 96.2 | 95.4 | 95.0 |

