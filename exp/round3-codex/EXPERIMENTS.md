# 第三轮实验说明（交给 Codex 执行）

本文件是第三轮实验的完整说明：要回答的问题、每个实验的设定和命令、打分、分析和验收标准。
所有脚本和数据都已经在 `exp/round3-codex/` 里准备好（见第 3 节），能直接跑。没有写好的只有几个分析脚本
和两个可选工具，第 5、6 节给了它们的规格。

论文在单独的私有仓库 `harness-reflect-paper`（与 Overleaf 同步），已经按这三个问题重写：已有的
数字已经填进去，缺的数字显示为红色 TBD。论文里所有数字都从它的 `tables/r3numbers.tex` 读
（`\res{设定}{语言}{指标}`），这个文件由本仓库的 `scripts/paper_numbers.py` 生成，本仓库保留一份
`analysis/r3numbers.tex`。**不要改论文正文**：跑完实验、更新 `analysis/`（含 `analysis/r3numbers.tex`）
就够了，正文由我们来写，数字由我们拷到论文仓库。论文用到的全部数字键见第 6 节。

---

## 0. 要回答的问题

论文的问题：**大模型做复杂标注（UMR）时，怎样才能有效提升标注质量？** 分三个子问题。

| 问题 | 子问题 | 实验 | 条件（config.json 里的 name） | 文档 | 优先级 |
|---|---|---|---|---|---|
| RQ1 能不能用好 guideline | (a) 放进 context 有多大用 | E1a | g0-oneline、g1-abridged、g2-full-ctx、g2-full-file | test（30 篇） | P0（g0、g2-full-file 的重跑是 P1） |
| | (b) 作为检索工具有多大用，为什么作用有限 | E1b | g3-search，加检索日志分析 | test | P0 |
| | (c) 检索策略能不能学（先判断属于哪个 NLP 任务再检索；GEPA 进化检索策略） | E1c | g3-search-route、g3-search-gepa、g3-search-route-gepa | test-zhen（20 篇） | P1 |
| | (d) 上限：直接给出该文档需要的 guideline 章节 | E1d | g3-oracle | test-zhen | P2 |
| RQ2 能不能用好 PropBank 这类工具 | (a) PropBank | E2a | l1-propbank | test-zhen | P0 |
| | (b) 其他工具：UMR 名称清单、格式校验 | E2b | l2-inventory、l3-validate | test-zhen | P2 |
| RQ3 能不能用好金标数据 | (a) few-shot | E3a | d1-fewshot-fixed、d2-fewshot-retr | test-zhen | P0 |
| | (b) 作为检索工具 | E3b | d3-gold-search | test-zhen | P0 |
| | (c) 作为答案做反思：GEPA 与 git-style edit，三种约束（rules / cases / free） | E3c | d4-notes（反思脚本专用） | 训练块；test-zh、test-en | P1 |
| 总 | 所有手段一起（只用 clean 数据重跑） | E0 | s3-all-clean | test | P0 |

每个设定用同一个模型（GPT-6.1-sol，effort medium），通过 `codex exec` 用订阅登录跑；每个设定跑两种
措辞（r1：`prompts/`；r2：`prompts-r2/`，内容相同、措辞和顺序不同），报告两者的平均。这和第二轮相同，
所以第二轮的 s0-oneline、s1-full 两个设定可以先拿来用（config.json 的 `reuse_from_round2`），第三轮会在同样条件下重跑（E1a）。

---

## 1. 硬性规则

1. **只用 shared task 的 clean 数据。**
   - 测试：30 个测试文件，gold 是 UMR 2.2 test-gold（`data/gold_st22`）。
   - 训练：`resources/training/training-clean`。它去掉了 english_umr-0001 和 english_umr-0003，因为这两篇和
     测试文件 en-0006、en-0008 是同一篇文本。
   - 不用 dirty 数据，也不拿第二轮的 s3-all、a2-sentence-all 结果当任何条件的结果：它们的 search_annotations
     检索了 dirty 数据，所以 E0 要用 s3-all-clean 重跑。论文只把它们（`s3-tools-round2`、`a2-sentence-round2`）
     和第一轮 3 篇文档的试跑（`pilot-*`）作为带标记的对照列出，`paper_numbers.py` 自动生成，不用处理。
2. **en-0008 不计入任何汇总**（`docs.json` 里 `"aggregate": false`）。它 9 句里有 7 句原文出现在完整
   guideline 里，也在训练文件 english_umr-0003 里。这篇照常跑、照常打分，单独列出（组名 `en0008`）。
   en-0005 和 en-0007 是同一篇文本、两份不同的 gold，按 shared task 的设定都计入。
3. **测试文本不能进入任何学到的东西。** 反思得到的 notes 和检索策略由脚本检查（`scripts/reflect/core.py`
   `check_candidate`），抄了测试文本的会被退回：中文连续 8 字，其他语言连续 6 词。rules 约束下，抄训练块
   原文的也退回。另外，notes 不能复述 guideline：抄了 guideline 连续 120 字符的会被退回。
4. 不改 gold，不手改 `prompts/`、`prompts-r2/` 里的模板。确实要改时，改 `scripts/make_prompts.py` 后重新
   生成，并在 `notes/CHANGES.md` 记录改了什么、为什么。已经跑完的条件如果受影响，要重跑。
5. 只用 Codex 的订阅登录，不用 API key（`run_codex.py --check` 会检查）。
6. 提交到 git 的内容：
   - `runs/` 下每篇的 `.umr`、`.meta.json`、`.trace.json`、`.tool_calls.jsonl`，以及反思条件的
     `_notes.md`、`_search_policy.md`；
   - `reflect/` 下除 `fake-*` 以外的全部；
   - `analysis/` 下的 `.md`、`.json`，以及 `analysis/r3numbers.tex`。

   transcript、TASK.md、raw.txt 不提交（`.gitignore` 已经写好），但要在本机保留到论文完成，
   检索日志分析和个案分析会用到它们。
7. **不要改 `exp/round3/`。**那是主分支上另一个会话做的 Claude Sonnet 5.5 实验，用户决定原样保留；
   `paper_numbers.py` 只读它的 `analysis/ancast.json` 和 `skills/*.meta.json`（论文第 7 节，设定名 `sn-...`）。

---

## 2. 准备环境

在 `exp/round3-codex/` 下执行：

```bash
pip install -r requirements.txt
pip install ./vendor/umrancast          # AnCast++（ancast 命令和 ancast 包）
perl -v                                 # juːmæʧ 用 vendor/umrtools/compare_umr.pl
codex login                             # 订阅登录
python3 pipeline/run_codex.py --check   # 检查 codex、登录方式、Python 包
python3 scripts/prewarm_search.py       # 建检索缓存，必须在任何 Codex 会话之前跑一次
```

`prewarm_search.py` 这一步不能省：Codex 的沙箱只能写自己的运行目录，写不了
`resources/training/.records-<lang>.jsonl`。

冒烟测试（两篇短文档，一个条件，一种措辞）：

```bash
python3 pipeline/run_codex.py --smoke --conds g1-abridged --runs r1
python3 pipeline/score.py --set test --conds g1-abridged
```

反思脚本的冒烟测试不调用 Codex（`FAKE=1`：标注直接用改过的 gold，反思给固定回答），只用来检查流程，
数字没有意义：

```bash
FAKE=1 python3 scripts/reflect/gepa_run.py --target notes --lang en --constraint rules --name fake-gepa --budget 30
FAKE=1 python3 scripts/reflect/gitedit_run.py --lang en --constraint rules --name fake-git --budget 30
FAKE=1 python3 scripts/reflect/notes_test.py --name fake-git --runs r1
rm -rf reflect/fake-* runs/d4-notes/*-fake-* reflect/manifest.json   # 测完删掉
```

---

## 3. 已经准备好的东西

| 东西 | 位置 | 怎么来的 |
|---|---|---|
| 文档清单 | `data/docs.json` | `scripts/make_data.py` |
| 测试输入 | `data/input/<doc>.txt` | 同上 |
| 训练块及其 gold | `data/input/<块>.txt`、`data/gold_chunks/` | 同上 |
| 训练/开发划分 | `data/splits.json` | 同上 |
| 任务描述模板（16 个 × 2 种措辞） | `prompts/`、`prompts-r2/` | `scripts/make_prompts.py` |
| few-shot 例子 | `resources/fewshot/fixed/{zh,en}.md`、`resources/fewshot/retrieved/<doc>.md` | `scripts/fewshot.py` |
| 检索策略的两个种子 | `resources/search_policy/plain.md`、`resources/search_policy/route.md` | 手写 |
| 删节版 guideline | `resources/guidelines/umr_guidelines_abridged.md` | 第二轮的删节版，例句已换掉 |
| 工具 | `tools/` | 第二轮的拷贝，有两处改动，见下 |

各项细节：

- **训练块**：clean 训练文档切成 5 句一块，句子和变量重新编号为 1–5，文档级关系只保留两端都在块内的。
  - zh：chinese_umr-0001..0016 切出 99 个 train 块，0017..0020 切出 16 个 dev 块。
  - en：english_umr-0002 和 english_umr-0004 的第 1–100 句切出 21 个 train 块，english_umr-0004 的
    第 101–141 句切出 8 个 dev 块。
- **任务描述模板**：输出格式里的例句换成了训练数据 english_umr-0002 的一句，原来用的是测试文件 en-0008 的句子。
- **few-shot 例子**：只取自 clean 训练数据，和任何测试句相同的句子都排除了。
  - fixed：每种语言一套，用贪心法覆盖尽量多的构式，选 12 句，再加一篇完整的短文档。
  - retrieved：每篇测试文档一套，每句取字/词重合最多的 3 个训练句，最多 60 句。
- **删节版 guideline 的例句**：原来出自测试文件 en-0008（"He denied any wrongdoing"），已换成自编的
  "The company closed its factory last year."。
- **`tools/` 的两处改动**：
  1. `search.py`：章节解析现在能识别前面带 1–3 个空格的标题。完整 guideline 有 13 个这样的标题，包括
     Part 3-1-2 Named entities、3-2-1 Participant roles、3-2-2-x，以及 Part 5 Cheat Sheet 和
     Part 6 Integrated examples。第二轮的工具看不见这些标题，把它们的正文（约 5 万字符，占 guideline
     的 14%）归到了前一个标题下。这本身就是“检索作用有限”的一个原因，论文里会写。
  2. `cli.py`：每次工具调用在 `.tool_calls.jsonl` 里记下返回了什么：guideline 段落的标题、gold 句的
     文件和编号、PropBank 框架。`run_codex.py` 把这个文件拷到 `runs/<条件>/<run>/<doc>.tool_calls.jsonl`。

脚本：

| 脚本 | 做什么 |
|---|---|
| `pipeline/run_codex.py` | 跑标注（第二轮的改版，见文件头说明） |
| `pipeline/score.py` | 打分：juːmæʧ、AnCast++、umrjudge 一起算，结果按文件缓存 |
| `scripts/paper_numbers.py` | 由 `analysis/scores.json` 和 `reflect/` 生成 `analysis/r3numbers.tex`（`--paper <论文仓库>` 同时写进论文仓库） |
| `scripts/reflect/core.py` | 反思实验的公共部分：标注、打分、反馈文本、调用反思模型、泄漏检查 |
| `scripts/reflect/gepa_run.py` | GEPA 进化 notes 或检索策略 |
| `scripts/reflect/gitedit_run.py` | git-style edit 进化 notes |
| `scripts/reflect/notes_test.py` | 用某条轨迹的检查点（或任意 notes 文件）标注测试文件 |

`pipeline/score.py` 已经用第二轮的 s0-oneline、s1-full 验证过：zh 的 juːmæʧ 与第二轮的
`analysis/jumach.md` 一致（两种措辞平均 40.89、43.26）。

---

## 4. 实验

所有命令都在 `exp/round3-codex/` 下执行。`run_codex.py` 可以中断后接着跑：已经完成的文档会跳过。
遇到用量限制时，它会等待后重试；限制一直不解除就停下来，以退出码 3 结束，之后再跑同一条命令即可。

### E0 所有手段一起，只用 clean 数据（P0）

```bash
python3 pipeline/run_codex.py --conds s3-all-clean
```

工具有 search_guidelines、propbank_lookup、search_annotations，guideline 是删节版，在 prompt 里。
跑 30 篇 × 2 种措辞，共 60 个会话。这是论文里所有手段一起用的结果，替代第二轮用了 dirty 数据的 s3-all。

### E1 guideline

#### E1a guideline 放进 context（P0；两个重跑的设定 P1）

```bash
python3 pipeline/run_codex.py --conds g1-abridged,g2-full-ctx      # P0
python3 pipeline/run_codex.py --conds g0-oneline,g2-full-file      # P1：第二轮两个设定在第三轮条件下重跑
```

四个设定，从短到长：

| 设定 | guideline | 结果来源 |
|---|---|---|
| g0-oneline | 一句话（775 字符），在 prompt 里 | P1 重跑；跑完之前论文用第二轮的 s0-oneline |
| g1-abridged | 删节版（14k 字符），在 prompt 里 | P0 新跑 |
| g2-full-ctx | 完整版（366k 字符，约 9 万 token），整份放进 prompt | P0 新跑 |
| g2-full-file | 完整版作为目录里的文件，prompt 里没有 guideline 正文，模型自己决定读不读、读哪里 | P1 重跑；跑完之前论文用第二轮的 s1-full |

为什么要重跑 g0、g2-full-file：第二轮的结果和第三轮有两处不同。
- 第二轮的任务描述是目录里的文件，模型读了才知道任务；第三轮整个放在 prompt 里。
- 第二轮输出格式的例句来自测试文件 en-0008。

两处都不大，但要让 E1a 的四个设定严格可比，就要在同样的条件下重跑。第二轮的结果打分时叫
g0-oneline-round2、g2-full-file-round2；`paper_numbers.py` 在第三轮结果出来之前用它们代替，并写出
`\setres{g0-oneline}{all}{fromround2}{1}` 作为标记。重跑完，标记自动消失。

- g2-full-ctx 的 prompt 很长。如果有会话因为 context 超长失败，在 `notes/E1a.md` 里记下：哪些文档、
  报了什么错。不要换模型，也不要截断 guideline。超长本身就是一个结果。
- 要看的问题：同样是完整 guideline，放在 context 里（g2-full-ctx）和让模型自己读（g2-full-file）哪个好；
  两者和删节版（g1）比又怎样。
- en-0008 单独看：第二轮的 full-file 在 en-0008 上的 AnCast++ 是 76.7，one-line 只有 48.2，因为它在
  guideline 里找到了原句的标注并照抄（连 guideline 里拼错的 `:wiki "Edmond_Pope"` 都抄了）。这说明模型确实
  会去读 guideline 文件。g2-full-ctx 和重跑的 g2-full-file 在 en-0008 上的分数也要单独报告。

#### E1b guideline 作为检索工具（P0）

```bash
python3 pipeline/run_codex.py --conds g3-search
```

prompt 里是删节版 guideline，完整版只能通过 `tools/search_guidelines.py` 检索。

然后写 `pipeline/search_log.py`，读取 g3-search（之后也读 E1c 各条件、E0）每篇的 `.tool_calls.jsonl`
和 `.meta.json`，输出 `analysis/search_log.md` 和 `analysis/search_log.json`。内容按条件、语言汇总：

1. **调用次数**：每篇、每句的平均次数和分布；有多少篇一次都没查。
2. **检索词**，每个调用按下面分类：
   - (a) UMR 的术语：角色名（`:ARG1`、`:temporal`）、抽象概念（`-91`、`-92`）、属性名和值（aspect、
     modal strength、`full-affirmative`…）、guideline 的章节名用词；
   - (b) 普通英文词；
   - (c) 句子里的原词（中文词，或和句子相同的英文词）；
   - (d) 混合。

   用一个小词表加规则判断；词表来自 guideline 的标题和 Part 7 的索引词。
3. **返回的章节**：按 Part 汇总分布，列出最常返回的 15 个标题。有多少次返回的是 Part 1 介绍、Part 7
   索引这类泛泛的段落。
4. **命中**：一次调用是否找到了“对的那部分”。用 `resources/search_policy/route.md` 第 1 步的表来判断：
   检索词属于表里哪一行（哪个 NLP 任务），返回的前 3 个标题里有没有那一行列出的 Part。报告命中率，按检索词
   类别分开报告。属于不了任何一行的调用记为“无法判断”。
5. **同一篇里的重复检索**：几乎相同的检索词（去掉大小写和顺序后相同）查了不止一次的比例。
6. **调用次数和分数的关系**：每篇的调用次数与该篇 AnCast++ comp 的 Spearman 相关；把调用次数分成三档，
   每档的平均分。
7. **个案**：从 transcript 里挑 3 个例子，各摘 10–20 行，写进 `analysis/search_log.md`，供论文引用：
   - 一个检索后改对了的；
   - 一个检索到了对的段落、仍然标错的（对照 umrjudge 的单元）；
   - 一个检索词没命中的。

论文要用的数字（写进 `scores.json` 以外的、`paper_numbers.py` 能读的地方，见第 6 节）：
- 每篇平均调用次数；
- (a)(b)(c) 三类检索词各占的比例；
- 命中率，总体和分类别；
- 返回 Part 1、Part 7 的比例。

#### E1c 检索策略能不能学（P1）

三步：

```bash
# 1) 固定的“先判断任务再检索”策略（resources/search_policy/route.md），直接测
python3 pipeline/run_codex.py --conds g3-search-route

# 2) 用 GEPA 在中文训练块上进化检索策略，种子两个：普通策略（plain）、任务路由策略（route）
python3 scripts/reflect/gepa_run.py --target search_policy --lang zh --seed-file resources/search_policy/plain.md --name gepa-search-plain
python3 scripts/reflect/gepa_run.py --target search_policy --lang zh --seed-file resources/search_policy/route.md --name gepa-search-route

# 3) 用进化出的最佳策略（reflect/<name>/best.md）测
python3 pipeline/run_codex.py --conds g3-search-gepa,g3-search-route-gepa
```

- 检索策略只是任务描述里 “How to search the guidelines” 这一节，其余部分不变。GEPA 的反思 prompt 会
  看到每个块的标注、gold、judge 找到的错误，以及模型的检索记录（检索词和返回的标题）。
- 预算：每条轨迹 150 次 metric call，一次 = 一个 5 句的块被标注一次。大约 6–8 次提议。
- 检索策略只用 rules 约束（不许写具体个案）。
- E1c 的 GEPA 运行要排在 E3c 之前或者和它并行。之后对 g3-search-route、g3-search-gepa、
  g3-search-route-gepa 跑 `pipeline/search_log.py`，和 g3-search 比较：检索词类别和命中率有没有变化，
  分数有没有变化。

#### E1d 上限：给出该文档需要的 guideline 章节（P2）

先写 `scripts/make_oracle.py`，为 test-zhen 的每篇生成 `resources/oracle/<doc>.md`：

1. 从该篇的 **gold** 里取出用到的构式：
   - 抽象概念（`-91`、`-92`）；
   - 非 ARG 角色；
   - 实体类型（有 `:name` 的）；
   - 出现的属性名和值；
   - 文档级关系类型（temporal、modal、coref 的每种关系）。
2. 每种构式用 `tools/search.search_guidelines` 查一次（检索词就是构式名），取第一个段落；
   **整节**收进来，同一节只收一次。
3. 按 guideline 原来的顺序排列，总长上限 40k 字符，超出时去掉出现次数最少的构式对应的章节。
4. 在文件开头写一行说明：这些章节是按该文档的 gold 选出来的。

这是“完美检索”的上限：如果模型在 context 里有恰好需要的章节都提升不大，说明问题不在检索。然后：

```bash
python3 pipeline/run_codex.py --conds g3-oracle
```

### E2 工具

#### E2a PropBank（P0）

```bash
python3 pipeline/run_codex.py --conds l1-propbank
```

然后写 `pipeline/propbank_use.py`，输出 `analysis/propbank_use.md`：

1. 每篇平均查了多少个 lemma。
2. 预测中的每个事件概念（`xxx-01` 这种）按两个维度分：
   - 它的 lemma 有没有查过：从 `.tool_calls.jsonl` 的参数里取；
   - 匹配到的 gold 概念的 sense 是否相同：用 umrjudge 的 `b_event_sense` 单元。

   分别计算查过的和没查过的 sense 正确率，并和 g1-abridged 中同一 lemma 的 sense 正确率比较。
3. umrjudge 分项。论文的说法是“PropBank 对总分影响不大，但对分项有用”，要看这几项和 g1-abridged
   比较的变化：
   - `b_event_sense`；
   - `d_core_args_event`；
   - `e_core_labels`。

#### E2b 其他工具（P2）

在 `tools/` 下实现两个工具，并在 `tools/cli.py` 里登记，命令名为 `umr_inventory`、`validate_umr`。
它们的行为必须和 `scripts/make_prompts.py` 里 `TOOL_DOC` 写给模型的说明一致：

- **`umr_inventory TERM...`**：查 UMR 的名称清单。
  - 每个角色、抽象概念、实体类型、属性和值、文档级关系，给出：意思、取哪些角色、一个短例子、
    它取代的旧名（AUTH、DCT、`:modstr` 等）。
  - `--list roles|concepts|types|attributes|relations` 打印一类的全部名称；
  - 未知名称给出最接近的几个。

  数据从删节版 guideline、完整版的 Part 5 Cheat Sheet 和 Part 7 索引里整理，存为
  `resources/inventory.json`。条目里**不能**有测试文本。
- **`validate_umr FILE [--sentence N]`**：格式校验，不判断意义。报告这些问题：
  - 图解析不了（用 penman）；
  - 变量不是 s+句号 开头，或者重复；
  - 角色名或属性值不在清单里；
  - 事件没有 `:aspect`；
  - 文档级关系的端点不是本文档的变量，也不是常量；
  - 用了旧名。

  可以复用 `lib/umrdoc.py` 和 `run_codex.py` 的 `valid_document`。

然后：

```bash
python3 pipeline/run_codex.py --conds l2-inventory,l3-validate
```

### E3 金标数据

#### E3a few-shot（P0）

```bash
python3 pipeline/run_codex.py --conds d1-fewshot-fixed,d2-fewshot-retr
```

两种 few-shot：
- d1：固定一套例子（zh 约 34k 字符，en 约 4k 字符）；
- d2：每篇检索出相似的训练句（平均约 53k 字符，最多 90k）。

例子都在 prompt 里。

#### E3b 金标作为检索工具（P0）

```bash
python3 pipeline/run_codex.py --conds d3-gold-search
```

工具是 `search_annotations`：按关键词返回 clean 训练数据里的整句 gold 标注。之后对 d3 也做一份
E1b 那样的调用统计，写进 `analysis/search_log.md` 的另一节：
- 调用次数；
- 检索词是原词还是概念名；
- 返回了多少句。

#### E3c 金标作为答案：反思（P1）

反思学到的东西是一段 **notes**，放在任务描述的 “Notes from earlier annotations” 一节里（条件
d4-notes：删节版 guideline，没有工具，加 notes）。notes 从空开始，用训练块学，用开发块选，最后在测试
文件上测。被进化的只有 notes：guideline、输出格式等其余部分固定，所以反思没法把 guideline 改写进去。
反思 prompt 还明确禁止复述 guideline，抄了 guideline 连续 120 字符的 notes 会被退回。

两种方法 × 三种约束，中文全做，英文只做 rules：

```bash
# 中文：6 条轨迹
python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint rules
python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint cases
python3 scripts/reflect/gepa_run.py --target notes --lang zh --constraint free
python3 scripts/reflect/gitedit_run.py --lang zh --constraint rules
python3 scripts/reflect/gitedit_run.py --lang zh --constraint cases
python3 scripts/reflect/gitedit_run.py --lang zh --constraint free
# 英文：2 条轨迹
python3 scripts/reflect/gepa_run.py --target notes --lang en --constraint rules
python3 scripts/reflect/gitedit_run.py --lang en --constraint rules
# 测试：每条轨迹的检查点 0、1、2、4、best，两种措辞
python3 scripts/reflect/notes_test.py --all
```

- 轨迹可以并行跑，每条一个进程。它们同时调 Codex，所以 `config.json` 的 `jobs` 要相应调小
  （总并发 ≈ 进程数 × jobs）。
- 两种方法都能中断后接着跑：GEPA 的状态在 `reflect/<name>/gepa/`，git-edit 的在
  `reflect/<name>/history.json`。

**三种约束**（`core.CONSTRAINT`）：
- rules：只写一般规则，不许写具体的词、句子或标注，抄训练块原文会被退回；
- cases：记录具体个案（词和正确的标注片段）；
- free：不限制。

**两种方法**：
- **GEPA**：用 gepa 库（0.1.4）的 `gepa.optimize`。Pareto 选候选；每次迭代取 3 个训练块的 minibatch；
  新候选在 minibatch 上比父候选好才保留，保留后在全部 dev 块上打分。提议这一步是我们自己的
  （`custom_candidate_proposer`），以便加约束和检查。它的 prompt 以 GEPA 的默认反思 prompt 为基础，
  去掉了 “include all niche and domain specific factual information” 一句，因为那句会诱导模型
  抄 guideline 和训练句。
- **git-style edit**（这是我们对“git-style edit”的实现，论文里会这样说明）：
  - 只有一条版本线；
  - 每次改动是一个 commit：一行提交说明，加对 notes.md 的 unified diff；notes 从不整篇重写；
  - 反思模型能看到 git log：之前所有 commit 的说明和分数，以及被 revert 的原因，最近 5 个附 diff；
  - commit 在 minibatch 上比 HEAD 好，并且 dev 平均分不低于 HEAD，才保留，否则 revert；
    被 revert 的 commit 留在 log 里。

**共同设定**：

| 项 | 值 |
|---|---|
| 训练集 | chunks-<lang>-train：zh 99 块，en 21 块 |
| 开发集 | chunks-<lang>-dev：zh 16 块，en 8 块 |
| 分数 | 每块的 AnCast++ comprehensive |
| 预算 | 150 次 metric call（zh），100 次（en） |
| minibatch | 3 块 |
| 标注模型 | r1 那种措辞 |
| 反思模型 | `REFLECTOR_MODEL`，默认 gpt-6.1-sol；effort high（`REFLECTOR_EFFORT`），通过 `codex exec` 调用，只读、不用工具 |
| notes 上限 | 6000 字符 |

预算适中，“不需要进化很多轮”。

**检查点**：
- GEPA 第 k 个候选 = 第 k 次被保留的提议，按发现顺序；
- git-edit 第 k 版 = 第 k 个被保留的 commit；
- best = dev 平均分最高的那一个；
- 检查点 0 是空 notes，所有轨迹共用，即 E3c 的基线（设定名 notes-empty）。

每个检查点在 test-<lang> 上用 r1、r2 各跑一次。

**E3c 之后的分析**（都写进 `analysis/`）：

1. **曲线**：`scripts/reflect/curves.py`，输出 `analysis/reflection_curves.md` 和 `.json`。每条轨迹、
   每个检查点 k 列出三个数：
   - 产生它的那次 minibatch 上的提升，父候选 → 它；
   - dev 平均分；
   - test 分数，r1、r2 的平均及各自的值。

   论文的论点是“一轮之后用处不大，一次就过拟合，不能持续优化”，看的就是三条曲线的差：minibatch 上
   提升大，dev 上小，test 上更小或没有。另外报告：
   - 被保留的提议占全部提议的比例；
   - notes 长度随 k 的变化。
2. **学到了什么**：`scripts/reflect/items.py`，输出 `analysis/items.md` 和 `.json`。
   - 把每条轨迹的 best notes 拆成条目，每条是一条规则或一个个案。
   - 每个条目由反思模型（`core.reflect_call`）按下面的 prompt 分类，一次给一条轨迹的全部条目，
     要求输出 JSON lines。
   - 分类后要人工抽查：随机抽 30 条，把模型的标签和你自己判断的标签都列在
     `analysis/items_check.md` 里，算一致率。

   分类 prompt（英文，原样使用）：

   > Below are notes that an annotator of Uniform Meaning Representation (UMR) learned by comparing its
   > annotations with expert gold annotations. Split them into items (one rule or one recorded case per
   > item; keep the item's own words) and classify each item on three scales.
   > ABSTRACTION: A1 instance (names particular words, a sentence or an annotation of a particular
   > document); A2 lexical (about particular words or a closed list of words, such as 的, 了, "say");
   > A3 construction (about a kind of construction, described schematically, such as "a verb of saying
   > with a clause object"); A4 procedure (how to work or what to check, not about a kind of construction).
   > DOMAIN: concept (which concepts, multi-word expressions, implicit events), sense, participant-role,
   > non-participant-role, named-entity (names, dates, quantities), abstract-predicate (-91/-92 concepts),
   > aspect, other-attribute (polarity, refer-number, refer-person, mode, degree, quant), discourse
   > (relations between clauses), coref, temporal, modal, format.
   > GUIDELINES (compare with the UMR guidelines you know): restates (the guidelines say it), specifies
   > (the guidelines leave it open or allow several options and the item picks one or makes it precise),
   > contradicts (the guidelines say otherwise), outside (the guidelines say nothing about it).
   > Answer with one JSON object per line: {"item": the item's text, "abstraction": ..., "domain": ...,
   > "guidelines": ..., "why": one short sentence}.

   报告：每条轨迹在三个维度上的分布。三种约束、两种方法之间比较：
   - rules 是否真的更抽象；
   - cases 是否多是 A1；
   - free 落在哪里。
3. **模型实际遵循了什么**：`scripts/reflect/compliance.py`，输出 `analysis/compliance.md` 和 `.json`。
   - 每条轨迹的 best notes，每篇测试文档的每种措辞，调用一次反思模型。输入：
     - 这份 notes 的全部条目，A4 和 format 除外；
     - 该篇的句子；
     - 用这份 notes 得到的标注；
     - 空 notes 的标注（notes-empty，同一措辞）；
     - gold。
   - 对每个条目、每个它适用的句子，回答四个问题：
     - applies：适用的句子编号；
     - followed：这次的标注是否遵循了它；
     - followed_without：空 notes 的标注是否本来就遵循了它；
     - gold_agrees：gold 是否和它一致。
   - 汇总到条目，再按 abstraction 和 domain 汇总：
     - 适用次数；
     - 遵循率；
     - 本来就遵循的比例；
     - 被 notes 改变的比例 = followed − followed_without；
     - gold 一致率；
     - 有益：遵循、gold 一致、空 notes 时没遵循；
     - 有害：遵循、gold 不一致、空 notes 时也没遵循。

   这一项回答“下一次执行时模型能真正 follow 什么”，以及“哪类学到的东西是对的”。
4. **按类别消融**：`scripts/reflect/ablate.py`。
   - 对象：中文 GEPA-free 和 git-free 两条轨迹的 best notes（条目最多、类别最全）。
     如果其他轨迹更合适，在 `notes/E3c.md` 里说明换成了哪条、为什么。
   - 每次去掉一个 domain 的全部条目（条目少于 3 条的 domain 并入 other），生成
     `analysis/items/ablate/<轨迹>-no-<domain>.md`。
   - 再按 abstraction 做一组：只留 A3+A4（tag `ablate-<轨迹>-only-A34`）、只留 A1+A2（tag `ablate-<轨迹>-only-A12`）。
   - 每个文件跑：

     ```bash
     python3 scripts/reflect/notes_test.py --notes <文件> --lang zh --tag ablate-<轨迹>-no-<domain>
     ```

   - 报告：每个类别去掉后 test 分数的变化，以及该类别对应的 umrjudge 分项的变化。例如去掉 aspect 类
     条目，看 `c_aspect`。
5. **错误类型的前后对比**：`scripts/reflect/errors.py`，输出 `analysis/reflection_errors.md`。
   - 对每条轨迹，比较 notes-empty 与 best 在 test 上的 umrjudge 分项 F1。
   - 对每个分项，同时列出学到的 notes 里有多少条目属于对应的 domain。
   - 这一项回答“错误类型改了之后效果如何”：notes 针对的分项有没有提高，没针对的有没有被拖累。
6. **（P2）notes 加所有工具**：用中文 GEPA-rules 的 best notes 跑 s3-all-notes 条件（E0 的设定加 notes），
   看学到的 notes 在有工具时是否还有用：

   ```bash
   python3 scripts/reflect/notes_test.py --notes reflect/gepa-notes-zh-rules/best.md --lang zh --tag s3notes-gepa-rules --cond s3-all-notes
   ```

---

## 5. 打分

```bash
python3 pipeline/score.py --jobs 8          # 全部 runs/，加上复用的第二轮结果
python3 scripts/paper_numbers.py            # 生成 analysis/r3numbers.tex
```

- `pipeline/score.py` 对每个输出同时算三种分数，按 (输出, gold) 的内容缓存：
  - juːmæʧ：一种语言的分数是把该语言各文件的计数加起来再算 F1；
  - AnCast++：comprehensive、sentence、modal、temporal、coref，一种语言的分数是各文件的平均；
  - umrjudge：分项 F1。
- 结果写进：
  - `analysis/scores.json`：逐文件、逐系统；
  - `analysis/scores.md`：每种语言一张表，按设定列出，即两种措辞的平均。
- en-0008 不计入。
- 论文用到的组：
  - 每种语言；
  - zhen：zh 15 篇 + en 4 篇；
  - all：29 篇；
  - en0008。

论文读取的设定名就是条件名，另有：
- notes-empty；
- `<轨迹>-k<k>`、`<轨迹>-best`，轨迹名如 gepa-notes-zh-rules、git-notes-zh-free；
- 消融的 tag。

指标见 `scripts/paper_numbers.py` 文件头。

---

## 6. 分析结果进论文的方式

`scripts/paper_numbers.py` 现在读 `analysis/scores.json` 和 `reflect/`。第 4 节的分析脚本请各自另写一个
JSON（`analysis/search_log.json`、`propbank_use.json`、`reflection_curves.json`、`items.json`、
`compliance.json`、`ablation.json`、`reflection_errors.json`），并扩展 `paper_numbers.py`，把论文要的数
写成同样的 `\setres{设定}{组}{指标}{值}`。

论文已经预留的键：

| 键 | 含义 |
|---|---|
| `\res{g3-search}{zhen}{calls}` | 每篇平均调用次数 |
| `\res{g3-search}{zhen}{q-umr}` / `{q-en}` / `{q-src}` | 三类检索词的比例（%） |
| `\res{g3-search}{zhen}{hit}` | 命中率（%） |
| `\res{g3-search}{zhen}{intro}` | 返回 Part 1/7 的比例（%） |
| 对 g3-search-route、g3-search-gepa、g3-search-route-gepa | 同样这几个键 |
| `\res{l1-propbank}{zhen}{lemmas}` | 每篇查了多少个 lemma |
| `\res{l1-propbank}{zhen}{sense-looked}` / `{sense-not}` | 查过 / 没查过的 sense 正确率 |
| `\res{d3-gold-search}{zhen}{calls}` | 每篇平均调用次数 |
| `\res{<轨迹>}{all}{A1}` … `{A4}` | 各抽象层次的条目比例（%） |
| `\res{<轨迹>}{all}{items}` | 条目数 |
| `\res{<轨迹>}{all}{restates}` / `{specifies}` / `{contradicts}` / `{outside}` | 与 guideline 的关系，各类比例（%） |
| `\res{<轨迹>}{all}{followed}` / `{changed}` / `{gold-agree}` / `{helpful}` / `{harmful}` | 遵循分析（%） |
| `\res{<轨迹>}{<abstraction 或 domain>}{followed}` 等 | 同上，按类别 |
| `\res{ablate-<轨迹>-no-<domain>}{zh}{d-comp}` | 相对该轨迹 best（`<轨迹>-best`）的变化，不是相对 g1-abridged；`paper_numbers.py` 已按 tag 名处理 |
| `\res{<轨迹>-k<k>}{train}{gain}` | 产生检查点 k 的那次 minibatch 提升，单位：分 |

---

## 7. 顺序、规模和成本

一个会话 = 一篇文档（或一个块）由 Codex 标注一次。

| 优先级 | 内容 | 会话数（约） |
|---|---|---|
| P0 | E0 s3-all-clean | 60 |
| | E1a g1-abridged、g2-full-ctx | 120 |
| | E1b g3-search | 60 |
| | E2a l1-propbank | 40 |
| | E3a d1、d2 | 80 |
| | E3b d3 | 40 |
| | 打分，search_log.py，propbank_use.py | — |
| | **P0 合计** | **约 400，加分析** |
| P1 | E1a 重跑 g0-oneline、g2-full-file | 120 |
| | E1c：两条 GEPA 轨迹（各 150 块） | 300 |
| | E1c：三个测试条件 | 120 |
| | E3c：中文 6 条轨迹（各 150 块） | 900 |
| | E3c：英文 2 条轨迹（各 100 块） | 200 |
| | E3c：检查点测试，中文约 25 个不同文本 × 30 | 750 |
| | E3c：检查点测试，英文约 9 个 × 10 | 90 |
| | E3c：分析 1、2、3、5 | — |
| | **P1 合计** | **约 2500，加约 100 次反思调用、约 300 次遵循判断调用** |
| P2 | E1d g3-oracle | 40 |
| | E2b l2、l3 | 80 |
| | E3c 消融：约 10 个文件 × 30 | 300 |
| | s3-all-notes | 30 |

建议顺序：

1. 冒烟；
2. P0 的六个条件，一起跑（`run_codex.py --conds s3-all-clean,g1-abridged,g2-full-ctx,g3-search,l1-propbank,d1-fewshot-fixed,d2-fewshot-retr,d3-gold-search`）；
3. 打分，加 E1b、E2a 分析；
4. E1c 和 E3c 的轨迹并行；
5. 检查点测试；
6. E3c 分析；
7. P2。

每完成一步就打分、生成 `r3numbers.tex`、提交并推送，不要等全部跑完。

---

## 8. 验收清单

- [ ] P0 每个条件：每篇两种措辞都有 `.umr`，没有 `.failed.json`。有失败的，在 `notes/` 里记下原因。
- [ ] `.meta.json` 的 `audit` 都看过：有越界读取（读包里的 gold、训练文件、联网）的会话要重跑，并记录。
- [ ] `analysis/scores.md`、`analysis/r3numbers.tex` 是最新的。
- [ ] 反思：
  - 每条轨迹有 `run.json`、`best.md`，以及 `lineage.json`（GEPA）或 `history.json`（git-edit），
    还有 `proposals/`；
  - `reflect/manifest.json` 列出所有测过的 notes；
  - 对所有 best notes 再跑一次 `core.check_candidate`，结果写进 `analysis/leak_check.md`，必须全部通过。
- [ ] `analysis/SUMMARY.md`（中文）：每个实验一段，写主要数字和你看到的现象，包括意外和失败。
      不要替论文下结论，只陈述事实。
- [ ] 本文件里有做不到或者改了做法的地方，写在 `notes/CHANGES.md`。
