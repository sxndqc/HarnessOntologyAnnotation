# HarnessOntologyAnnotation

The draft paper **Guidelines, Lexicons or Gold Data? What Helps a Language Model Annotate Uniform Meaning Representation**, with its experiments. The question: when an LLM does a complex annotation task (UMR), which of the resources that human annotators learn from actually improves its annotation, and why?

1. **Guidelines.** How much does the guideline help in the prompt (one line, abridged, complete)? How much does it help as a search tool, and why is that help limited? Does a search policy help: task routing ("which NLP task is this decision?"), or one evolved with GEPA?
2. **Tools.** PropBank lookup, and the UMR inventory and a validator.
3. **Gold data.** Fixed and retrieved few-shot examples, gold search, and reflection on gold. Reflection uses GEPA or git-style edits, under three constraints: general rules, recorded cases, or free. What does it learn, does the model follow it, and does it transfer to the test set?

Only clean shared-task data is used: the DMR 2026 UMR parsing shared task test set (30 documents, UMR 2.2 test gold) and the clean training files.

## Layout

The repository root is the Overleaf project. The main file is `main.tex`, compiled with pdfLaTeX.

- `sections/`: abstract, intro, related, setup, rq1 (guidelines), rq2 (tools), rq3 (gold data), discussion, conclusion, limitations, appendix.
- `tables/`: the tables. Every number is a macro `\res{setting}{group}{metric}` from `tables/r3numbers.tex`, which `exp/round3/scripts/paper_numbers.py` generates (do not edit it by hand). A number that is not there yet prints as a red **TBD**, and a part whose experiment has not been run is red bracketed text, `\gap{...}`, so the paper compiles at any stage.
- `exp/round3/`: the experiments of this paper. `EXPERIMENTS.md` describes every experiment (in Chinese) for Codex to run; `README.md` describes the code.
- `exp/review-round2/`, `exp/`: the earlier rounds. Round 3 reuses round 2's scoring code and, until its reruns are done, two of round 2's conditions.
- `archive/v2-annoforge/`: the previous version of the paper (AnnoForge, recursive self-improvement of an annotation harness), with its sections, tables, figures and analysis script. `archive/v1`, `archive/B-instruction`: older versions. `obsolete/`: data of the AnnoForge version.
- `notes/`: reference checks.

## Updating the numbers

```bash
cd exp/round3
python3 pipeline/score.py --set all     # analysis/scores.json
python3 scripts/paper_numbers.py        # ../../tables/r3numbers.tex
```

Then compile `main.tex` (for example `latexmk -pdf main.tex`).
