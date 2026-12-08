# exp/current：现在用的实验（以规格清单为底座，Claude Sonnet 5.5）

按 12 月 3 日的批注重新设计的条件。模型 Claude Sonnet 5.5（effort medium），通过订阅的 `claude -p` 调用；整篇文档放进一个
prompt 一次标完。这个目录自成一套：数据、资源、脚本、打分工具和结果都在里面。之前各轮在 `exp/archive/`。

- **文档：** 测试文件 zh-0029、zh-0035、en-0005、en-0006，各取前 25 句；gold 是 UMR 2.2 test-gold 的相同句子。
- **已有的运行：** 一句话基线 10 次（5 种措辞各 2 次，从上一轮拷来，当时叫 `s0-oneline`）；其余 9 个条件各 1 次（`t1`）。
- **读结果时注意：** 基线 10 次的标准差是 2.2 分（综合分），所以只有 1 次运行的条件之间 3 分以内的差别不能下结论。
- **结果：** `analysis/scores.md`（分数）、`analysis/search_log.md`（查了什么、查与没查的句子）。

## 条件

底座是 `resources/umr_specification.md`：只有标签和形式规则（抽象概念及论元、关系、属性取值、命名实体类型、
文档级关系及三元组的读法），没有定义、用法和例子。

规格清单有两版。`umr_specification.md` 是现行版：抽象概念、抽象 roleset 和角色三部分按 UMR 标注工具的清单
（"AC Lists for UMR tool"）核对过；与清单不一致而保留的只有 `:possessor`（清单写 `:poss`，发布数据里只有 `:possessor`）、不用 `:wiki`、
补上清单里没有的 `:quote`。`:wiki` 已从 `data/gold`、`resources/training` 和 `resources/fewshot` 里全部删去
（共 119 处），`analysis/` 的分数是对删去后的 gold 重算的。
清单五个 tab 都已用上：前三个是三份清单，第四个（frame 文件）和第五个（roleset 论元对照）给出
“不再使用的名字及其替代”、AMR 兼作具体化的谓词改写成哪个 `-91`、以及 AMR 情态谓词改记为情态强度。
命名实体类型、属性取值和文档级部分清单里没有，取自修订版 guideline（表 5、体貌格、文档级各节），
并与训练数据中实际出现的标签逐项核对过。`umr_specification_v1.md` 是第一版，
**`runs/*/t1` 的运行用的都是第一版**；`run.py` 现在读现行版，所以新的运行不要再叫 `t1`。

| 条件 | 规格之外 |
|---|---|
| `g0-oneline` | 不用规格，只有一句话的 guideline（`resources/guidelines/umr_guidelines_oneline.md`） |
| `g1-spec` | 无 |
| `g2-full-ctx` | 不用规格，完整 guideline 放进 prompt |
| `g3-search` | 检索完整 guideline |
| `g3-search-guide` | 检索，加手写的检索说明和 3 个示例（`resources/search_guide.md`） |
| `g3-oracle` | 直接给出 gold 的标签对应的 guideline 章节（`prepare.py` 的 `ROUTES` 表） |
| `l1-propbank` | 查 PropBank |
| `d1-fewshot-fixed` | 10 个训练句（贪心覆盖最多标签）加一段 5 句带文档级关系的例子 |
| `d2-fewshot-retr` | 10 个和本篇词重合最多的训练句，加同一段例子 |
| `d3-gold-search` | 检索全部 clean 训练数据 |

gold 例子和检索只用 clean 训练数据，去掉 english_umr-0001、-0003（与测试文件 en-0006、en-0008 同文）和与测试句相同的句子。
工具说明沿用上一轮的"必须先查再写"。每个工具多一个 `sentences` 参数（这次查询是为哪几句），只记录、不影响结果。
还没有跑：反思轨迹；各条件的重复运行。

## 文件

- `config.json`：模型、文档、条件、工具说明。`OUTPUT_FORMAT.md`：输出格式。
- `run.py`（运行）、`mcp_tools.py`（工具服务）、`prepare.py`（生成 few-shot 例子和 oracle 段落）、
  `usage_guard.py`（每 3 分钟读一次订阅使用率，到 80% 终止运行并写 `logs/STOPPED`）。
- `score.py` → `analysis/scores.md`、`scores.json`；`search_log.py` → `analysis/search_log.md`、`search_log.json`。
- `lib/`：`umrdoc.py`（读写文档、解析回答）、`autoalign.py`（自动对齐）、`scoring.py`（AnCast++ 和 juːmæʧ）。
- `tools/`：检索和 PropBank 查询。`search.py` 相对上一轮修了一处：形如 `` ```habitual```: … `` 的行内代码不再被当成代码围栏。
  原来的写法使约三分之一的章节标题识别不出来（Habitual、Activity、Mode、Participant roles 等并进别的章节）；
  上一轮 Sonnet 的两个检索设定用的是没修的版本，所以没有拷过来。
- `resources/`：规格清单、检索说明、few-shot 例子、oracle 段落、修订版完整 guideline、一句话 guideline、PropBank、clean 训练数据。
- `data/input`、`data/gold`：4 篇测试文档的输入和 gold。`vendor/`：AnCast++ 和 umrtools。
- `runs/<条件>/<运行>/`：每篇的原始回答、`.umr`、`.meta.json`，有工具的条件另有 `.calls.jsonl`。

```bash
pip install -r requirements.txt
python3 prepare.py
python3 usage_guard.py &          # 可选
python3 run.py --conds all        # 不重跑 g0-oneline
python3 score.py && python3 search_log.py
```
