# exp/current：现在用的实验（以规格清单为底座）

这个目录分两层，自成一套，不依赖别的目录；之前各轮在 `exp/archive/`。

- **所有实验共用的**：`resources/`（规格清单、guideline、PropBank、训练数据）、`prompts/`（写进 prompt 的各段文字）、
  脚本、`lib/`、`tools/`、`vendor/`。
- **完整测试集**：`testset/`（29 篇的原文和 gold，见 `testset/README.md`）。也是共用的，但模型和工具读不到。
- **实验素材**：`materials/<名字>/`，一套实验设计：用哪些测试文档、哪些条件（`design.json`）、测试文档的原文和 gold（`data/`）、
  按这些文档生成的 few-shot 例子（`prepared/`）、反思用的练习文档（`reflection/`）。与模型无关，Sonnet、Codex、Gemini 共用同一套。
- **某个模型的一次实验**：`experiments/<名字>/`，只有 `config.json`（用哪套素材、哪个模型）、运行输出、该模型写的笔记、
  日志和分析结果。换模型就新建一个这样的目录，素材和 prompt 不动。

现有的实验：

- `experiments/trial-sonnet/`：新设计的试跑（4 篇、每篇前 25 句、每个条件 1 次），已结束。它当时用的规格、例子、prompt 和
  检索工具存在它自己的 `as_run/` 里，见它的 README。
- `experiments/full-sonnet/`：素材 `materials/full` 在 Claude Sonnet 5.5 上的全量运行，进行中。见它的 README。

模型都是 Claude Sonnet 5.5（effort medium），通过订阅的 `claude -p` 调用，整篇文档放进一个 prompt 一次标完。

## 条件

底座是 `resources/umr_specification.md`：只有标签和形式规则（抽象概念及论元、关系、属性取值、命名实体类型、
文档级关系及三元组的读法），没有定义、用法和例子。

规格清单有两版。`umr_specification.md` 是现行版：抽象概念、抽象 roleset 和角色三部分按 UMR 标注工具的清单
（"AC Lists for UMR tool"）核对过；与清单不一致而保留的只有 `:possessor`（清单写 `:poss`，发布数据里只有 `:possessor`）、不用 `:wiki`、
补上清单里没有的 `:quote`。`:wiki` 已从测试 gold 和 `resources/training` 里全部删去。
清单五个 tab 都已用上：前三个是三份清单，第四个（frame 文件）和第五个（roleset 论元对照）给出
“不再使用的名字及其替代”、AMR 兼作具体化的谓词改写成哪个 `-91`、以及 AMR 情态谓词改记为情态强度。
命名实体类型、属性取值和文档级部分清单里没有，取自修订版 guideline（表 5、体貌格、文档级各节），
并与训练数据中实际出现的标签逐项核对过。试跑用的是第一版（`experiments/trial-sonnet/as_run/`）。

| 条件 | 规格之外 |
|---|---|
| `g0-oneline` | 不用规格，只有一句话的 guideline（`resources/guidelines/umr_guidelines_oneline.md`） |
| `g1-spec` | 无 |
| `g2-full-ctx` | 不用规格，完整 guideline 放进 prompt |
| `g3-search` | 检索完整 guideline |
| `g3-search-guide` | 检索，加手写的检索说明和 3 个示例（`prompts/search_guide.md`） |
| `l1-propbank` | 查 PropBank |
| `d1-fewshot-fixed` | 10 个训练句（贪心覆盖最多标签）加一段 5 句带文档级关系的例子 |
| `d2-fewshot-retr` | 10 个用 BM25 检索的训练句（以本篇每一句为查询，每个测试句最多配一个例子，同一句不重复），加同一段例子 |
| `d3-gold-search` | 检索全部 clean 训练数据 |

gold 例子和检索只用 clean 训练数据，并去掉与测试句相同的句子。`english_umr-0001`、`-0003` 与测试文件 en-0006、en-0008
同文，已从 `resources/training` 里删掉；
删后英文 clean 训练数据是 2 个文件、143 句、1183 词。
中文里 `chinese_umr-0020`、`-0019` 分别是 `-0010`、`-0015` 同一文本的另一份标注，也已删掉；删后中文是 18 个文件、527 句，
文档之间（训练之间、训练与测试之间）再没有相同或近似相同的文本。测试文件 en-0005 和 en-0007 也是同一文本的两份标注，只能用其中一篇。
工具说明沿用上一轮的"必须先查再写"。每个工具多一个 `sentences` 参数（这次查询是为哪几句），只记录、不影响结果。

## 反思（笔记）

模型在练习文档（训练数据，带 gold）上给自己写笔记，测试时把笔记放在规格之后（`reflect.py`）。只做中文。

- **训练量**：四个阶段，按整篇文档累计 53、99、200、527 句（`n050`、`n100`、`n200`、`n527`）；后一阶段只看新增的文档，
  在前一阶段的笔记上改。每个阶段两轮，每轮结束存一份笔记（`<阶段>-r1`、`-r2`）。
- **三种做法**：`gepa`（A：对照自己的标注和 gold 自己总结，用 DSPy 的 GEPA，一轮是一次 GEPA 迭代：在 3 篇上反思一次，
  再在该阶段全部文档上验收，分数不降才采用）；`diff`（B：先标一遍，程序列出与 gold 的全部差异，模型先归类差异再改笔记，
  每篇文档改一次）；`read`（C：不标注，只读 gold，每篇文档改一次）。
- **第四种做法 `git`**（git 式改进）：先标一遍，程序列出与 gold 的差异；模型先写出发现的问题，再对现有笔记提出
  编辑——改哪条（modify）、加哪条（add）、删哪条（delete），每条带一行说明（`commits.json`）。程序逐条应用，
  `old` 不是笔记里恰好一行的编辑不应用；笔记从不整份重写。反思时除 guideline 检索外还有 PropBank 查询。
  不按分数取舍编辑。条件名 `d7-git-…`。
- **两种写法**：`free`（可以记具体错误点，也可以总结规则）；`induce`（不许抄例子，只能归纳）。
- 笔记都是 bullet point；不限长度，只说“太长可能不好跟”。反思时都有 guideline 检索工具，并且“先查再写”是反思的一步
  （只提供工具而不要求时，模型一次也不查）。不给检索说明：给与不给查询次数相同，命中看不出差别。
- **评测**：每份笔记（6 个变体 × 4 阶段 × 2 轮 = 48 份）在它见过的全部练习文档上标一遍（`train.json`，看欠拟合），
  在测试文档上作为条件 `d4-gepa-…`、`d5-diff-…`、`d6-read-…` 跑（看过拟合）。`reflection/none/all/train.json` 是没有笔记时
  练习文档上的分数。


## 文件

共用：

- `resources/`：`umr_specification.md`（规格清单）、`guidelines-revised/`（修订版完整 guideline）、`guidelines/`（一句话
  guideline）、`propbank/`、`training/`（clean 训练数据）。模型能看到、工具能查到的只有这里的东西。
- `prompts/`：`system/p1.md`、`p2.md`、`p3.md`（三个写法很不一样的系统提示，`run.py --system` 选一个；
  p1 一句话的身份，p2 一段有经验的语言学家的工作方式，p3 流水线式的操作规则，都不含任何标注规则）、`instruction.md`（任务指令）、`tools/<工具>.md`（各工具的说明）、
  `search_guide.md`（检索说明和示例）、`output_format.md`（输出格式）。
- `run.py`（运行）、`mcp_tools.py`（工具服务）、`prepare.py`（生成 few-shot 例子）、
  `usage_guard.py`（每 3 分钟读一次订阅使用率，到 80% 终止运行并写该实验的 `logs/STOPPED`）、
  `score.py`、`score_fine.py`（`judges/umrjudge` 的细粒度检查，改过的版本：不含粒度、wiki、重入）、`search_log.py`、
  `reflect.py`（反思）。脚本用 `--exp <名字>` 指定实验；只有一个实验时可以不写。
- `lib/`：`umrdoc.py`（读写文档、解析回答）、`autoalign.py`（自动对齐）、`scoring.py`（AnCast++ 和 juːmæʧ）、
  `expdir.py`（找实验目录）。`vendor/`：AnCast++ 和 umrtools。
- `tools/`：检索和 PropBank 查询。guideline 检索每次只返回一段（最匹配的一节，过长的节按段落再切，每段不超过 8000 字符），
  并提示不合适就再搜；同一次运行里返回过的段不再返回，所以同样的关键词再搜会得到下一段。目录不返回；Part 7 的
  字母索引也不返回，而是用来排序：关键词是索引里的术语时，索引指向的章节（加粗的主章节优先）排在前面。
  其次按关键词在例子之外的正文里出现的次数排。
  `search.py` 相对上一轮修了一处：形如 `` ```habitual```: … `` 的行内代码不再被当成代码围栏。
  原来的写法使约三分之一的章节标题识别不出来（Habitual、Activity、Mode、Participant roles 等并进别的章节）；
  上一轮 Sonnet 的两个检索设定用的是没修的版本，所以没有拷过来。

素材（`materials/<名字>/`）：`design.json`（文档、条件、系统提示、每个系统提示跑几次）、`data/input`、`data/gold`（gold 只有打分时读）、
`prepared/`（few-shot 例子和 `prepare.json`）、`reflection/`（练习文档 `input`、`gold` 和 `stages.json`）。

每次实验（`experiments/<名字>/`）：

- `README.md`、`config.json`（素材、模型、effort）。
- `runs/<条件>/<运行>/`：每篇的原始回答、`.umr`、`.meta.json`，有工具的条件另有 `.calls.jsonl`。
- `reflection/<做法>-<写法>/`：`<阶段>-r<轮>/notes.md`、`info.json`、`train.json`；`steps/` 是每一步的 prompt、笔记、
  标注和查询记录；`log.jsonl`。
- `analysis/`：`scores.md`、`scores.json`、`fine.md`、`fine.json`、`search_log.md`、`search_log.json`。`logs/`：运行日志和使用率记录。
