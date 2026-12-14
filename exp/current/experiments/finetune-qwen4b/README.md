# Fine-tuned Qwen3-4B sentence parser on the Chinese test documents

Training and decoding were done in `sxndqc/pseudo-data-ft` (`run_sharedtask.sh`, Slurm jobs 77235 and 77437, commit bb5ca22).
`outputs/<setting>/zh-*.umr` are its predictions rewritten in the form of the test files; `analysis/finetune.json`
holds their scores from `lib/scoring.py`, the scorer used for every other experiment here.

Settings: `base` is the model trained on silver data only; `eN-lrM` adds N epochs on the 527 gold training
sentences at a learning rate of M x 1e-5. One run per setting.

The text of zh-0028, zh-0029, zh-0030 and zh-0036 is in the parser's silver training data; the json reports
these four documents and the other eleven separately.
