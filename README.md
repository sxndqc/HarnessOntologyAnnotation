# HarnessOntologyAnnotation

论文 **Guidelines, Lexicons or Gold Data? What Helps a Language Model Annotate Uniform Meaning Representation** 的稿子和实验（2026-12 按三个研究问题全面重写；之前的 AnnoForge 版在 `archive/v2-annoforge/`）。

研究的问题：大模型做复杂标注（UMR）的时候，人类标注员用来学这项任务的三种资源，哪种真正能提升标注效果，为什么？

1. **Guideline**：放在 prompt 里有多大用（一行描述、缩略版、完整版、完整版作为文件）？作为搜索工具有多大用，为什么用处有限？搜索策略能不能学：先判断"这是哪个 NLP 任务"再搜（task routing），或者用 GEPA 进化搜索策略？
2. **工具**：PropBank 查询（总体和分项：谓词义项、核心角色），以及 UMR 名称清单和格式检查器。
3. **金标数据**：固定 / 按文档检索的 few-shot，可检索的 gold 语料，以及在 gold 上反思。反思用 GEPA 和 git-style edit 两种方法，配三种约束（general rules / cases / free），分析学到了什么、模型实际遵循什么、能否迁移到测试集。

只用 DMR 2026 UMR parsing shared task 的 clean 数据：测试集 30 篇文档（gold 为 UMR 2.2 test-gold），训练数据只用 clean 部分，并去掉与测试文档重复的两篇英文训练文档。

## 目录

论文只需要仓库根目录下的这些文件（共 24 个）：

- `main.tex`：主文件，pdfLaTeX 编译；`acl.sty`、`acl_natbib.bst`：ACL 模板；`references.bib`。
- `sections/`：abstract、intro、related、setup、rq1（guideline）、rq2（工具）、rq3（金标数据）、discussion、conclusion、limitations、appendix。
- `tables/`：各表。正文的每个数字都是宏 `\res{设定}{组}{指标}`，取自 `tables/r3numbers.tex`；这个文件由 `exp/round3/scripts/paper_numbers.py` 生成，不要手改。还没有的数字显示为红色 **TBD**，还没做的实验的解读显示为红色方括号（`\gap{...}`），所以任何阶段都能编译。

其余都是实验和旧版本，Overleaf 不需要：

- `exp/round3/`：本文的实验。`EXPERIMENTS.md`（中文）是交给 Codex 的完整实验说明：每个实验的命令、分析脚本、优先级、成本和验收清单；`README.md` 说明代码。
- `exp/review-round2/`、`exp/` 的其他目录：前两轮实验。第三轮沿用第二轮的打分代码。
- `archive/v2-annoforge/`：上一版论文（AnnoForge）；`archive/v1`、`archive/B-instruction`：更早的版本；`obsolete/`：AnnoForge 版的数据。
- `notes/`：参考文献核实记录。

## 放到 Overleaf

整个仓库有 4,700 多个文件、约 190 MB，超过 Overleaf 的限制（GitHub 同步建议项目小于 100 MB、每次提交少于 100 个文件），所以不能直接导入整个仓库。另外，Overleaf 从 GitHub 导入的是仓库的**默认分支**，目前默认分支是 `claude/happy-mccarthy-ml6ttj`，上面还是 AnnoForge 旧版；新版在 `claude/sleepy-ramanujan-bcal7b`。

只把论文的 24 个文件打成 zip，在 Overleaf 里 New Project → Upload Project 上传：

```bash
zip -r paper-overleaf.zip main.tex acl.sty acl_natbib.bst references.bib sections tables
```

实验出了新数字之后，只需要在 Overleaf 里替换 `tables/r3numbers.tex` 这一个文件。

## 更新数字

```bash
cd exp/round3
python3 pipeline/score.py --set all     # -> analysis/scores.json
python3 scripts/paper_numbers.py        # -> ../../tables/r3numbers.tex
```

## 现状

- 已有数字：一行描述 vs. 完整 guideline 作为文件，juːmæʧ 32.6 → 35.8（共享任务两个微调系统为 23.8 和 22.2）；按 AnCast++，提升来自句图和时间关系，模态和共指几乎不变。这两组暂用第二轮的运行，第三轮重跑完成后自动替换（论文里带"来自第二轮"的标记）。
- 其余实验待 Codex 按 `exp/round3/EXPERIMENTS.md` 运行。
- 一个已修复的发现：第一版 guideline 搜索工具漏掉了 13 个缩进的标题，约 14% 的 guideline 被归到错误的章节下；论文 RQ1 里写了这一点，所有实验用修复后的工具。
