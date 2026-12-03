# HarnessOntologyAnnotation

论文 **Guidelines, Lexicons or Gold Data? What Helps a Language Model Annotate Uniform Meaning Representation** 的实验（2026-12 按三个研究问题全面重写）。论文本身在私有仓库 [sxndqc/harness-reflect-paper](https://github.com/sxndqc/harness-reflect-paper)；之前的 AnnoForge 版在 `archive/v2-annoforge/`。

研究的问题：大模型做复杂标注（UMR）的时候，人类标注员用来学这项任务的三种资源，哪种真正能提升标注效果，为什么？

1. **Guideline**：放在 prompt 里有多大用（一行描述、缩略版、完整版、完整版作为文件）？作为搜索工具有多大用，为什么用处有限？搜索策略能不能学：先判断"这是哪个 NLP 任务"再搜（task routing），或者用 GEPA 进化搜索策略？
2. **工具**：PropBank 查询（总体和分项：谓词义项、核心角色），以及 UMR 名称清单和格式检查器。
3. **金标数据**：固定 / 按文档检索的 few-shot，可检索的 gold 语料，以及在 gold 上反思。反思用 GEPA 和 git-style edit 两种方法，配三种约束（general rules / cases / free），分析学到了什么、模型实际遵循什么、能否迁移到测试集。

只用 DMR 2026 UMR parsing shared task 的 clean 数据：测试集 30 篇文档（gold 为 UMR 2.2 test-gold），训练数据只用 clean 部分，并去掉与测试文档重复的两篇英文训练文档。

## 目录

论文的 LaTeX 在单独的私有仓库 [sxndqc/harness-reflect-paper](https://github.com/sxndqc/harness-reflect-paper)，与 Overleaf 同步（整个本仓库有 4,700 多个文件、约 190 MB，超过 Overleaf 的限制，所以论文单独放）。本仓库是实验：

- `exp/round3-codex/`：本文的实验。`EXPERIMENTS.md`（中文）是交给 Codex 的完整实验说明：每个实验的命令、分析脚本、优先级、成本和验收清单；`README.md` 说明代码。`scripts/paper_numbers.py` 也负责把下面几处已有的结果写进论文。
- `exp/round3/`：主分支上另一个会话做的 Claude Sonnet 5.5 实验（原样保留，不要改）：五个设定在 4 篇截到 25 句的测试文档上各跑 10 次，训练集审阅和修订版 gold（模型审阅，未经人工确认），三种反思方法各两轮，以及论文原方法的 12 轮改进。先看 `exp/round3/analysis/report.html`、`ancast-report.html`。论文第 7 节（Section `sec:sonnet`）用的就是它的 `analysis/ancast.json`。
- `exp/review-round2/`：第二轮 Codex（GPT-6.1-sol）实验，4 个设定 × 2 种措辞 × 48 篇（`runs/s0-oneline`、`s1-full`、`s3-all`、`a2-sentence-all`）。论文用其中的一行描述和完整 guideline 文件两组暂代第三轮重跑；整篇标（`s3-all`）和逐句标（`a2-sentence-all`）的 gold 检索同时检索了 clean 和非 clean 训练数据，论文里带 † 注明。
- `exp/runs/`：第一轮，只有 3 篇测试文档（zh-0028、zh-0032、en-0008），Opus 5.5 和 GPT-6.1-sol 走 API、Claude Code 各一次；论文附录“Earlier Runs”。第三轮沿用这些轮次的打分代码。
- `archive/v2-annoforge/`：上一版论文（AnnoForge）；它的反思轨迹（中文、英文各 10 轮）在新论文 RQ3 的 pilot 和附录里，英文那条用了非 clean 训练数据、测试含 en-0008，已注明；`archive/v1`、`archive/B-instruction`：更早的版本；`obsolete/`：AnnoForge 版的数据。
- `notes/`：参考文献核实记录。

## 更新论文里的数字

论文正文的每个数字都是宏 `\res{设定}{组}{指标}`，取自论文仓库的 `tables/r3numbers.tex`；这个文件由本仓库的 `exp/round3-codex/scripts/paper_numbers.py` 生成，不要手改。还没有的数字显示为红色 **TBD**，还没做的实验的解读显示为红色方括号（`\gap{...}`），所以任何阶段都能编译。

```bash
cd exp/round3-codex
python3 pipeline/score.py --set test                                 # -> analysis/scores.json（--set all 另含训练块）
python3 scripts/paper_numbers.py --paper ../../../harness-reflect-paper   # -> analysis/r3numbers.tex 和论文仓库的 tables/r3numbers.tex
```

（`--paper` 指向论文仓库的检出；不加时只写 `analysis/r3numbers.tex`。）然后在论文仓库提交、推送，再在 Overleaf 里 GitHub → Pull changes。

## 现状

- 论文里已有的数字：
  - 一行描述 vs. 完整 guideline 作为文件：AnCast++ 34.8 → 39.9（共享任务两个微调系统 28.4 和 26.1），提升来自句图和时间关系。这两组暂用第二轮的运行，第三轮重跑完成后自动替换。
  - 第二轮整篇标 42.5、逐句标 44.5（带 †，gold 检索含非 clean 数据）。
  - Sonnet 重复实验（均值、标准差、Welch 区间、置换检验、Holm 校正）。
  - 第一轮 3 篇文档的试跑；AnnoForge 中英文反思轨迹。
- 其余实验待 Codex 按 `exp/round3-codex/EXPERIMENTS.md` 运行。
- 一个已修复的发现：第一版 guideline 搜索工具漏掉了 13 个缩进的标题，约 14% 的 guideline 被归到错误的章节下；论文 RQ1 里写了这一点，所有实验用修复后的工具。
