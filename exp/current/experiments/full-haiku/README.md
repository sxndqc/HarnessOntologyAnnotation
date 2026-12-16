# full-haiku: the material `materials/full` with Claude Haiku 5.5

The same documents, conditions, prompts, tools and scoring as `experiments/full-sonnet`; only the annotator model
differs (`claude-haiku-5-5`, effort medium, through `claude -p`). The reflector is Claude Opus 5.5, as for Sonnet.
The run scripts are the ones of the GPT experiments (`run_main.sh`, `run_reflection2.sh`, `run_notes2_test.sh`,
`run_all.sh`); every script can be started again as it is. `usage_guard.py --exp full-haiku` stops the runs at the
usage limit it is given.
