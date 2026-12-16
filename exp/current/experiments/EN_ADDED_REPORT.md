# English supplement

The user approved codex-cli 0.177.1 in place of the original 0.174.0-alpha.17. This version difference may affect comparability. All three archived model configurations, medium reasoning effort, instructions_file mode, the subscription harness and retry policy were preserved.

The experiment covered en-0006 and en-0008 only, across nine main conditions and six runs per model. No reflection, notes evaluation or scoring was performed. Existing en-0005 results were skipped and verified unchanged.

| Model | Answers | Failed | Answers flagged |
|---|---:|---:|---:|
| gpt-6-luna | 108 | 0 | 0 |
| gpt-6.2-sol | 108 | 0 | 0 |
| gpt-6.1-terra | 108 | 0 | 0 |

The first annotation started at 2026-12-15T21:18:21-05:00. The last call finished at 2026-12-15T21:38:02-05:00. The shared cap was 60 and observed peak was 54. There were 328 annotation attempts, including retries, and 0 call errors. Diagnostic calls are excluded.

The isolated workspace reused the original project virtual environment and resources. Training exclusions, fixed English examples, prompt checks, four local runtime tests, twelve offline tool audits and three live harness selftests passed. Every new run file belongs to the two added documents. Tool logs were checked against each condition. Logged lookup counts were {'search_guidelines': 1555, 'propbank_lookup': 113, 'search_annotations': 323}.

## Flagged or failed outputs

None.
