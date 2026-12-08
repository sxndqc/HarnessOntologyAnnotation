# exp/current：现在用的实验（以规格清单为底座）

这个目录分两层，自成一套，不依赖别的目录；之前各轮在 `exp/archive/`。

- **所有实验共用的**：`resources/`（规格清单、guideline、PropBank、训练数据）、`prompts/`（写进 prompt 的各段文字）、
  脚本、`lib/`、`tools/`、`vendor/`。
- **完整测试集**：`testset/`（29 篇的原文和 gold，见 `testset/README.md`）。也是共用的，但模型和工具读不到。
- **某一次实验的**：`experiments/<名字>/`，里面是这次实验的配置、测试文档、按测试文档生成的材料、运行输出、日志和分析结果。

现在只有一次实验 `experiments/trial-sonnet/`：按 12 月 3 日的批注重新设计的条件的试跑，模型 Claude Sonnet 5.5
（effort medium），通过订阅的 `claude -p` 调用，整篇文档放进一个 prompt 一次标完。下面“条件”之前的几条都是说它。

- **文档：** 测试文件 zh-0029、zh-0035、en-0005、en-0006，各取前 25 句；gold 是 UMR 2.2 test-gold 的相同句子。
- **已有的运行：** 一句话基线 10 次（5 种措辞各 2 次，从上一轮拷来，当时叫 `s0-oneline`）；其余 8 个条件各 1 次（`t1`）。
- **读结果时注意：** 基线 10 次的标准差是 2.2 分（综合分），所以只有 1 次运行的条件之间 3 分以内的差别不能下结论。
- **结果：** `experiments/trial-sonnet/analysis/scores.md`（分数）、同目录的 `search_log.md`（查了什么、查与没查的句子）。

## 条件

底座是 `resources/umr_specification.md`：只有标签和形式规则（抽象概念及论元、关系、属性取值、命名实体类型、
文档级关系及三元组的读法），没有定义、用法和例子。

规格清单有两版。`umr_specification.md` 是现行版：抽象概念、抽象 roleset 和角色三部分按 UMR 标注工具的清单
（"AC Lists for UMR tool"）核对过；与清单不一致而保留的只有 `:possessor`（清单写 `:poss`，发布数据里只有 `:possessor`）、不用 `:wiki`、
补上清单里没有的 `:quote`。`:wiki` 已从测试 gold、`resources/training` 和 few-shot 例子里全部删去
（共 119 处），`analysis/` 的分数是对删去后的 gold 重算的。
清单五个 tab 都已用上：前三个是三份清单，第四个（frame 文件）和第五个（roleset 论元对照）给出
“不再使用的名字及其替代”、AMR 兼作具体化的谓词改写成哪个 `-91`、以及 AMR 情态谓词改记为情态强度。
命名实体类型、属性取值和文档级部分清单里没有，取自修订版 guideline（表 5、体貌格、文档级各节），
并与训练数据中实际出现的标签逐项核对过。`experiments/trial-sonnet/umr_specification_v1.md` 是第一版，
**`runs/*/t1` 的运行用的都是第一版**；`run.py` 现在读现行版，所以新的运行不要再叫 `t1`。

| 条件 | 规格之外 |
|---|---|
| `g0-oneline` | 不用规格，只有一句话的 guideline（`resources/guidelines/umr_guidelines_oneline.md`） |
| `g1-spec` | 无 |
| `g2-full-ctx` | 不用规格，完整 guideline 放进 prompt |
| `g3-search` | 检索完整 guideline |
| `g3-search-guide` | 检索，加手写的检索说明和 3 个示例（`prompts/search_guide.md`） |
| `l1-propbank` | 查 PropBank |
| `d1-fewshot-fixed` | 10 个训练句（贪心覆盖最多标签）加一段 5 句带文档级关系的例子 |
| `d2-fewshot-retr` | 10 个用 BM25 检索的训练句（以本篇每一句为查询，每个测试句最多配一个例子，同一句不重复），加同一段例子。`t1` 当时用的是词集合的 Jaccard 相似度 |
| `d3-gold-search` | 检索全部 clean 训练数据 |

gold 例子和检索只用 clean 训练数据，并去掉与测试句相同的句子。`english_umr-0001`、`-0003` 与测试文件 en-0006、en-0008
同文，已从 `resources/training` 里删掉（`t1` 运行时它们还在目录里，靠脚本里的名单排除，效果相同）；
删后英文 clean 训练数据是 2 个文件、143 句、1183 词。
中文里 `chinese_umr-0020`、`-0019` 分别是 `-0010`、`-0015` 同一文本的另一份标注，也已删掉；删后中文是 18 个文件、527 句，
文档之间（训练之间、训练与测试之间）再没有相同或近似相同的文本。测试文件 en-0005 和 en-0007 也是同一文本的两份标注，只能用其中一篇。
工具说明沿用上一轮的"必须先查再写"。每个工具多一个 `sentences` 参数（这次查询是为哪几句），只记录、不影响结果。
还没有跑：反思轨迹；各条件的重复运行。

## 文件

共用：

- `resources/`：`umr_specification.md`（规格清单）、`guidelines-revised/`（修订版完整 guideline）、`guidelines/`（一句话
  guideline）、`propbank/`、`training/`（clean 训练数据）。模型能看到、工具能查到的只有这里的东西。
- `prompts/`：`system.md`（系统提示）、`instruction.md`（任务指令）、`tools/<工具>.md`（各工具的说明）、
  `search_guide.md`（检索说明和示例）、`output_format.md`（输出格式）。
- `run.py`（运行）、`mcp_tools.py`（工具服务）、`prepare.py`（生成 few-shot 例子）、
  `usage_guard.py`（每 3 分钟读一次订阅使用率，到 80% 终止运行并写该实验的 `logs/STOPPED`）、
  `score.py`、`search_log.py`。脚本用 `--exp <名字>` 指定实验；只有一个实验时可以不写。
- `lib/`：`umrdoc.py`（读写文档、解析回答）、`autoalign.py`（自动对齐）、`scoring.py`（AnCast++ 和 juːmæʧ）、
  `expdir.py`（找实验目录）。`vendor/`：AnCast++ 和 umrtools。
- `tools/`：检索和 PropBank 查询。guideline 检索每次只返回一段（最匹配的一节，过长的节按段落再切，每段不超过 8000 字符），
  并提示不合适就再搜；同一次运行里返回过的段不再返回，所以同样的关键词再搜会得到下一段。目录不返回；Part 7 的
  字母索引也不返回，而是用来排序：关键词是索引里的术语时，索引指向的章节（加粗的主章节优先）排在前面。
  其次按关键词在例子之外的正文里出现的次数排。**`t1` 的检索运行用的是改之前的版本（每次返回 3 段、目录和索引也会返回）。**
  `search.py` 相对上一轮修了一处：形如 `` ```habitual```: … `` 的行内代码不再被当成代码围栏。
  原来的写法使约三分之一的章节标题识别不出来（Habitual、Activity、Mode、Participant roles 等并进别的章节）；
  上一轮 Sonnet 的两个检索设定用的是没修的版本，所以没有拷过来。

每次实验（`experiments/<名字>/`）：

- `config.json`：模型、effort、测试文档、条件。
- `data/input`、`data/gold`：这次实验的测试文档和 gold。gold 只有打分时读。
- `prepared/`：`prepare.py` 按这些测试文档生成的 few-shot 例子和 `prepare.json`。
  `trial-sonnet` 里现在这份是删去 `:wiki` 和重复文件、改用 BM25 之后重新生成的，供下一次运行用；
  `t1` 运行当时用的那份在 git 历史里（提交 “exp/current: separate what all experiments share…” 及之前）。
- `runs/<条件>/<运行>/`：每篇的原始回答、`.umr`、`.meta.json`，有工具的条件另有 `.calls.jsonl`。
- `analysis/`：`scores.md`、`scores.json`、`search_log.md`、`search_log.json`。`logs/`：运行日志和使用率记录。

新开一次实验：建 `experiments/<新名字>/`，放进 `config.json` 和 `data/`，然后

```bash
pip install -r requirements.txt
python3 prepare.py --exp <名字>
python3 usage_guard.py --exp <名字> &          # 可选
python3 run.py --exp <名字> --conds all        # 不重跑标了 baseline 的条件
python3 score.py --exp <名字> && python3 search_log.py --exp <名字>
```
