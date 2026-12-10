# Changes made while running (Codex fills this in)

2026-12-09 10:08 America/New_York (resume after power interruption):

- Added `.runtime/recover_power.py` to retire only the verified project supervisor/finalizer and their process descendants, archive stale project PID files, verify checkpoints and save output hashes. No other process or external file was changed.
- Archived recovery evidence under `power-recovery-20261209-100749` in `.runtime`; 17 unfinished calls were recorded as interrupted in timing telemetry (no fabricated model answers). All JSON checkpoints and annotation output sets passed integrity checks; hashes cover 7,904 saved model outputs/notes.
- Restarted the existing resumable campaign at the previously validated shared cap of 60, retaining all five concurrency trial reports and all finished annotations/notes. Restarted the project-local final validation/packaging watcher. No prompts, models, effort, retries or experiment/scoring procedures were changed.

2026-12-09 (isolation repair and concurrency ramp completed; full experiments running):

- Read `SkillParseUMR/src/agent.py` as reference only: explicit tool registration, empty built-in tools, and no inherited settings. No files there changed.
- Diagnostic files under `.runtime/diagnostic/` confirm the installed CLI exposes built-in resource tools whenever an MCP server is configured. Disabling shell/plugins alone is insufficient.
- Prepare a project-local model catalog overriding only tool availability (direct tool mode for no-tool calls and code mode for UMR-tool calls; no built-in patch/shell/search/experimental/collaboration tools); model IDs, context sizes, reasoning and experiment prompts stay unchanged.
- Keep `codex exec` as in the reference GPT subscription path (`src/openrouter.py::_codex`, `HANDOFF.md`). No app-server replacement was implemented. In the harness, exclude the built-in `codex`/`functions` namespaces from code-mode access, disable user-input/plan tools, and use the project-local model catalog to disable extra model-default tools. The only nested callable tools in the model-visible diagnostic are the prescribed UMR tools. This changes available tooling, not task text or UMR tool schemas/results.
- Set all three `config.json` files to `codex_system=instructions_file`, the first passing preferred mode; model IDs remain sol 6.2, terra 6.1, luna 6, reflector astra 6.2.
- Added per-call timing/error metadata in `.runtime/calls.jsonl` for actual concurrency and throughput measurement, without recording prompts or credentials.
- Added `verify_isolation.py`: offline audit of the actual model-visible tool list for all four models and three tool configurations; also verified the live code-mode registry contains only the allowed UMR tool.
- Added `run_campaign.py`: project-locked, resumable 6/10/20/40/60 trial supervisor with actual call concurrency/timing statistics; trials reuse ordinary six-run experiment tasks, then start the unchanged full experiment scripts under a shared cap.
- Updated `AUDIT_REPORT.md` with verified isolation, dependency and smoke results; archived smoke outputs under `.runtime/smoke` to exclude them from scoring.
- Added `RUN_REPORT.md` with the actual models, CLI, isolation changes, passing checks and current in-progress status; final results/third rounds remain pending.
- After inspecting minority-language refusals in the 40-call trial, distinguish transport stability (actual cap reached, replies received, no call/rate errors) from annotation completeness. Completeness remains reported and all original retries/failures remain untouched. A project-local one-shot safeguard lets the current trial finish before any supervisor policy restart; it does not interrupt trial calls.
- Used `.runtime/transition_after_trial.py` and `.runtime/resume_after_review.py` for the completed 40-call boundary review. Preserved the original assessment, changed only the transport-stability interpretation after checking all 10 failures were minority-language answers, and resumed at 60. No annotation outputs or prompts changed.
- Added `finalize_results.py`: after all full scripts finish, validate required counts and analysis files, append final statuses and third-round decisions, write `RUN_STATUS.json`, and package `umr-gpt-results.zip`. Incomplete outputs remain explicitly labeled incomplete. Credentials and runtime authentication files are excluded from the archive.
- Completed and documented all five trial tiers in `TRIAL_REPORT.md`; started all three full scripts at a shared cap of 60 and verified live progress. Trial outputs are reused as ordinary required main tasks.
- Make the project-wide OS-lock concurrency cap configurable for the authorized 6/10/20/40/60 ramp. Keep dependencies in `.venv` and all caches/logs/temp files in `.runtime`.

2026-12-09 (local adaptation, in progress):

- Added `lib/local_runtime.py` and `local_exec.py`: project-local Codex login/runtime, temporary directories, package caches and resource roots; stripped API credentials/provider overrides; require private ChatGPT auth; shared OS locks cap all annotator/reflector calls at 10. No experiment prompt or scoring changes.
- Updated `lib/harness_codex.py`: force ChatGPT/OpenAI authentication, disable additional built-in tools/skills/plugins/hooks, ignore execpolicy files, use project-local temporary folders, inspect started as well as completed tool events, and stop on forbidden tools/fatal model errors. Preserve call timeout, prompts, effort and run/retry design. Isolation changes may affect availability, never repair model answers.
- Harness selftest now requires exactly NO-TOOLS, removes the outside-project hostname probe, and uses the documented system-mode preference. Only harness diagnostic prompts changed, not experimental prompts.
- Added `.runtime/` and `.venv/` to `.gitignore`; installed dependencies in `.venv`, including DSPy 3.5.0, and recorded exact installed versions in `requirements-local.lock`. Download and DSPy caches stay in `.runtime`. Original requirements unchanged.
- Added `test_local_runtime.py` to verify subscription rejection, environment confinement, forbidden-event rejection and the cross-process limit of 10. Saved protected-input hashes and original harness/config copies under `.runtime`.

2026-12-09: Added `AUDIT_REPORT.md` to record local security checks, execution blockers, subscription login check, and a provisional runtime estimate. Updated this change log. No experiment code, prompts, materials, configs, model outputs, or notes were changed; no effect on experimental results. No model calls or full runs were started.

### Report recovery (2026-12-09)

Registered the already-vendored AnCast module using `.venv` site-packages `umr_project_vendor.pth`; scoring code and protected inputs remain unchanged. Search-log reporting now treats scalar keyword/sentence arguments as single items instead of crashing or splitting strings into characters. Raw model/tool outputs are unchanged. Preserved initial failed logs as `.log.before-repair` and reran Terra search reporting and Terra/Luna fine scoring locally.

Final reporting now lists AnCast and fine-scoring exceptions separately from output coverage, preserving original model outputs and scoring algorithms. Results archive includes the repaired search-log reporting script.
