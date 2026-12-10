# UMR GPT run report

Started 2026-12-09 (America/New_York). Final execution status is appended after the required checks; current state is in `.runtime/campaign/status.json`.

- CLI: `codex-cli 0.174.0-alpha.17`; transport remains `codex exec`, as in the reference project's `src/openrouter.py::_codex` and `experiment/orchestration-v2/HANDOFF.md`.
- Annotators: `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`; reflector: `gpt-6.2-astra`. All use `medium` reasoning. No substituted model or direct API-key backend.
- System mode: `instructions_file`, preferred among the three modes that passed. All four models passed the harness selftest.
- A local model catalog changes only tool availability: disables default built-in/experimental tools; direct mode for tool-free calls, code mode with built-in namespaces excluded for UMR calls. The actual live nested-tool registry contained only `mcp__umr__search_guidelines`. Offline audits passed all 12 model/tool combinations. Prompts, materials, tool logic and scoring source hashes are unchanged.
- Each annotation starts a fresh ephemeral CLI process in an empty project-local temporary directory. Project-specific subscription auth, caches, SQLite/log files and Python dependencies stay under `.runtime` and `.venv`. The reference project was read only.
- `penman==1.3.1`, `dspy==3.5.0`; DSPy `lm15` import and both required `--show` checks passed.
- Smoke: `g1-spec` / `zh-0028`: 106.0 s, 12/12 sentences, 109 document relations, `problem=null`; `g3-search`: 165.2 s, 12/12 sentences, 109 relations, 48 tool calls, `problem=null`. Raw outputs were inspected but never repaired. Smoke files are archived in `.runtime/smoke`, outside scored run directories.
- One preflight attempt under network-restricted execution failed with workspace-routing discovery errors. The same isolated command passed once permitted to connect to the subscribed model service. Model tool restrictions were not relaxed.
- Earlier forbidden-resource selftest attempts are retained in historical logs. No annotation from those failed checks entered the experiment results.

Concurrency trials are ordinary required main tasks, not extra repetitions. `run_campaign.py` owns a project lock and uses a shared cross-process call cap. Tiers are 6, 10, 20, 40, 60, with twice that many tasks per tier. Transport stability requires reaching the intended concurrency, receiving answers for all tasks and no call errors. Annotation completeness is reported separately: minority-language refusals must not be conflated with capacity limits. The initial 90% completeness gate is recorded if it triggers, then reviewed at the completed-trial boundary without editing model outputs. Rate-limit or transport errors require review before a full launch. The supervisor continues with the highest stable tier when the ramp succeeds; the original full scripts perform main, reflection2, notes2 and scoring.

Live status: `.runtime/campaign/status.json`; supervisor log: `.runtime/campaign/supervisor.log`; per-tier results: `.runtime/campaign/stage-*.json`. `TRIAL_REPORT.md` is written after the trials finish. No completion date is promised before those measurements.

The older reflection design is intentionally excluded. The design document's notes-set table is inconsistent with its prose: actual notes2 requirements are determined by generated notes and optional third rounds. No required repetition is reduced.

`score.py`'s fixed Claude heading is a label error for these GPT folders and is intentionally unchanged. See the final execution-status section, when present, for the end date, final statuses, diff third-round decisions, failures and packaging checks.

## Completed trial-boundary review

The 40-call tier reached 40 simultaneous calls, with 80 replies and zero transport/rate errors. Of these, 70 were complete annotations and 10 were minority-language failures (all Arapaho/Navajo). The initial 90% completeness gate triggered. After inspecting the original replies, transport capacity was assessed separately from model-language ability. `.runtime/campaign/stage-40.initial-assessment.json` preserves the original assessment; measured statistics and all model outputs are unchanged. A one-shot project safety flag prevented new model calls while the old supervisor exited; the campaign resumed directly at the 60-call tier. No trial annotation was interrupted.

## Full launch after the measured ramp

2026-12-09 04:29:39 America/New_York: started all three full scripts with a shared global call cap of 60 (not 60 per model). The five trial tiers completed 272 ordinary main tasks: 261 complete annotations, 11 retained minority-language problems, zero transport/rate errors. The 60 tier reached an actual peak of 60, completed 120 tasks in 430.1 seconds, and yielded 119 complete annotations. Observed batch throughput: 1,004.5 tasks/hour. Pure throughput extrapolation: 11.0–16.9 hours; allow 1–2 days for serial reflection, scoring and variability, longer if subscription throttling occurs.

Post-launch checks observed all three experiment logs advancing and 60 active model calls, with no call errors or STOP marker. Protected input hashes still matched. `finalize_results.py` is running locally to validate and package outputs after the full scripts finish. The experiments are still running; this section is not a completion claim.

## Power-interruption recovery — 2026-12-09 10:08 America/New_York

The old processes survived low-power sleep but had stale in-flight work after wake. Only the verified project process tree was retired; all saved checkpoints were validated and retained. Recovery recorded 17 unfinished calls as interrupted, without producing substitute answers. Integrity checks found no invalid JSON or incomplete annotation file sets; SHA-256 hashes of 7,904 saved model outputs/notes are recorded under `.runtime/power-recovery-20261209-100749/`. Pre-recovery main counts were sol 1012/1200, terra 1200/1200, luna 1200/1200; reflection variants were terra 6/13 and luna 8/13. The original resumable scripts continue at shared concurrency cap 60; no repeated concurrency trial is needed. The elapsed outage is additional to the original runtime estimate.

Post-resume verification: all 7,904 previously saved model-output/note hashes and all protected input hashes were unchanged. Fresh model calls completed successfully after the restart; the local supervisor and final validation/packaging watcher remain active.

## Resume after requested pause

Resumed on 2026-12-10T00:09:47-05:00 with total concurrency 60. Sol notes evaluation resumes from 451/3420 completed outputs (2969 remaining). All reflections are complete; Terra and Luna outputs and analyses are complete. Existing trial results and saved experiment outputs are reused. Pause markers are archived under .runtime/resume-20261210-000947.

## Final execution status

Finished checks at 2026-12-10T02:15:14-05:00. Required outputs complete: **True**. Model annotations with problems are retained unchanged and are listed in `RUN_STATUS.json`; complete output coverage does not mean every annotation is correct.

### full-gpt-sol

```text
full-gpt-sol (model gpt-6.2-sol, harness codex exec)
runs: p1r1, p2r1, p3r1, p1r2, p2r2, p3r2
main        1200 of 1200 runs, 0 without an answer (.failed.json), 0 kept with a problem
reflection2 36 of 36 annotations without notes, 13 of 13 variants finished, 37 sets of notes
notes2      3420 of 3420 runs, 0 without an answer (.failed.json), 0 kept with a problem
earlier reflection design (optional):
reflection  0 of 8 variants finished, 0 of 64 sets of notes, 0 of 65 train.json
notes       0 of 5760 runs, 0 without an answer (.failed.json), 0 kept with a problem
5889 missing items (--missing lists them)
```

Failed files: 0; retained problem annotations: 0. Missing/invalid analysis: none.

Scoring exceptions: 0 AnCast, 0 fine-grained. These are failed scoring cases, not valid measured scores; original outputs remain unchanged. Details are in `RUN_STATUS.json`.

Third-round decisions:

- diff-g050a: git=True, rewrite=True
- diff-g050b: git=True, rewrite=True
- diff-g100a: git=True, rewrite=True
- diff-g100b: git=True, rewrite=True
- diff-n200: git=True, rewrite=True
- diff-n527: git=True, rewrite=True

### full-gpt-terra

```text
full-gpt-terra (model gpt-6.1-terra, harness codex exec)
runs: p1r1, p2r1, p3r1, p1r2, p2r2, p3r2
main        1200 of 1200 runs, 0 without an answer (.failed.json), 78 kept with a problem
reflection2 36 of 36 annotations without notes, 13 of 13 variants finished, 37 sets of notes
notes2      3420 of 3420 runs, 0 without an answer (.failed.json), 0 kept with a problem
earlier reflection design (optional):
reflection  0 of 8 variants finished, 0 of 64 sets of notes, 0 of 65 train.json
notes       0 of 5760 runs, 0 without an answer (.failed.json), 0 kept with a problem
5889 missing items (--missing lists them)
```

Failed files: 0; retained problem annotations: 78. Missing/invalid analysis: none.

Scoring exceptions: 0 AnCast, 0 fine-grained. These are failed scoring cases, not valid measured scores; original outputs remain unchanged. Details are in `RUN_STATUS.json`.

Third-round decisions:

- diff-g050a: git=True, rewrite=True
- diff-g050b: git=True, rewrite=True
- diff-g100a: git=True, rewrite=True
- diff-g100b: git=True, rewrite=True
- diff-n200: git=True, rewrite=True
- diff-n527: git=True, rewrite=True

### full-gpt-luna

```text
full-gpt-luna (model gpt-6-luna, harness codex exec)
runs: p1r1, p2r1, p3r1, p1r2, p2r2, p3r2
main        1200 of 1200 runs, 0 without an answer (.failed.json), 57 kept with a problem
reflection2 36 of 36 annotations without notes, 13 of 13 variants finished, 31 sets of notes
notes2      2880 of 2880 runs, 0 without an answer (.failed.json), 3 kept with a problem
earlier reflection design (optional):
reflection  0 of 8 variants finished, 0 of 64 sets of notes, 0 of 65 train.json
notes       0 of 5760 runs, 0 without an answer (.failed.json), 0 kept with a problem
5889 missing items (--missing lists them)
```

Failed files: 0; retained problem annotations: 60. Missing/invalid analysis: none.

Scoring exceptions: 2 AnCast, 0 fine-grained. These are failed scoring cases, not valid measured scores; original outputs remain unchanged. Details are in `RUN_STATUS.json`.

Third-round decisions:

- diff-g050a: git=False, rewrite=False
- diff-g050b: git=False, rewrite=True
- diff-g100a: git=False, rewrite=True
- diff-g100b: git=False, rewrite=True
- diff-n200: git=True, rewrite=True
- diff-n527: git=True, rewrite=False
