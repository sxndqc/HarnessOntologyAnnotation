# round4-trial：以规格清单为底座的新设计，Sonnet 5.5 试跑

按 12 月 3 日的批注重新设计的条件，用 Claude Sonnet 5.5（effort medium，订阅的 `claude -p`）各试跑 1 次。
文档、输出格式、打分与 `exp/round3` 相同（4 篇测试文档，各取前 25 句）；`exp/round3` 没有改动。
每个条件只有 1 次运行，上一轮同样文档上 10 次运行的标准差是 0.5 到 3 分，所以这里 3 分以内的差别不能下结论。

## 条件

底座是 `resources/umr_specification.md`：只有标签和形式规则（抽象概念及论元、关系、属性取值、命名实体类型、
文档级关系及三元组的读法），没有定义、用法和例子。

| 条件 | 规格之外 |
|---|---|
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
没有跑：一句话基线（用上一轮的 10 次作对照）、反思轨迹。

## 文件

- `config.json`、`run.py`（运行）、`mcp_tools.py`（工具服务）、`prepare.py`（生成 few-shot 例子和 oracle 段落）。
- `tools/`：`review-round2/tools` 的副本，`search.py` 修了一处：形如 `` ```habitual```: … `` 的行内代码不再被当成代码围栏。
  原来的写法使约三分之一的章节标题识别不出来（Habitual、Activity、Mode、Participant roles 等并进别的章节）；
  上一轮 Sonnet 的两个检索设定用的是没修的版本。
- `usage_guard.py`：每 3 分钟读一次订阅使用率，到 80% 终止运行并写 `logs/STOPPED`。
- `score.py` → `analysis/scores.md`、`scores.json`；`search_log.py` → `analysis/search_log.md`、`search_log.json`。
- `runs/<条件>/t1/`：每篇的原始回答、`.umr`、`.meta.json`、`.calls.jsonl`。

```bash
python3 prepare.py
python3 usage_guard.py &          # 可选
python3 run.py --conds all
python3 score.py && python3 search_log.py
```
