# trial-sonnet：新设计的试跑（已结束）

按 12 月 3 日的批注重新设计的条件的第一次试跑。Claude Sonnet 5.5（effort medium），订阅的 `claude -p`，整篇文档一个 prompt。

- **文档：** zh-0029、zh-0035、en-0005、en-0006，各取前 25 句（`data/`）。
- **运行：** `runs/<条件>/t1/`，8 个条件各 1 次；`runs/g0-oneline/` 是一句话基线的 10 次（5 种措辞各 2 次，从上一轮
  Sonnet 实验拷来，当时叫 `s0-oneline`）。
- **结果：** `analysis/scores.md`、`analysis/search_log.md`。基线 10 次的标准差是 2.2 分（综合分），
  所以只有 1 次运行的条件之间 3 分以内的差别不能下结论。

## 当时用的材料（`as_run/`）

顶层共用的规格、prompt、检索工具和训练数据在试跑之后都改过，所以这次试跑实际用的那一份单独存在这里：

| 文件 | 内容 | 之后顶层改了什么 |
|---|---|---|
| `as_run/umr_specification.md` | 第一版规格清单 | 按 UMR 工具的清单核对并补全 |
| `as_run/fewshot/` | 当时的 few-shot 例子 | 删了 `:wiki` 和重复的训练文件；检索由词集合的 Jaccard 相似度改为 BM25 |
| `as_run/config_as_run.json` | 当时的配置，含任务指令和各工具的说明 | 指令和说明移到 `prompts/`，文字没变 |
| `as_run/prompts/` | 当时的输出格式和检索说明 | 检索说明改了一句（每次只返回一段） |
| `as_run/tools/` | 当时的 `search.py`、`mcp_tools.py`、`prepare.py` | 检索改为每次返回一段、目录和索引不再返回 |
| `as_run/prepare.json` | 例子选了哪些句子 | |

另外当时还跑过一个 `g3-oracle` 条件（把 gold 的标签对应的 guideline 章节直接放进 prompt），后来决定不要，运行和材料都删了。

`data/gold` 和 `analysis/` 是试跑之后更新过的：gold 删去了 `:wiki`（模型本来就不输出），分数是对删后的 gold 重算的，
各条件的综合分因此比当时高 0.3–0.4。

这个目录不再往里加新的运行；用顶层现在的脚本对它重跑，得到的不是当时的条件。
