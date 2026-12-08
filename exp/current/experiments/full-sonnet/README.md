# full-sonnet：全量运行（还没有跑）

- **文档（`data/`，整篇）：** `testset/` 里有文档级标注、且文本不在发布的训练集里的那些，共 23 篇、720 句：

  | 语言 | 篇数 | 句数 | 文档 | 说明 |
  |---|---|---|---|---|
  | 中文 | 15 | 236 | zh-0021 到 zh-0036 | |
  | 英文 | 1 | 29 | en-0005 | 见下 |
  | 捷克语 | 4 | 120 | cs-0001 到 cs-0004 | 文档级只有共指 |
  | Arapaho | 2 | 55 | arp-0003、arp-0005 | |
  | Navajo | 1 | 163 | nv-0004 | 训练数据只有 5 句 |

- **没用的测试文档：** en-0006、en-0008（文本在发布的训练集里）；en-0007（与 en-0005 同文）；en-0000、cs-0000
  （各是同样 100 个互不相干的句子，没有任何文档级标注，句子来自几十篇不同的文章，拆不成连贯的文档）。
- **条件：** `config.json` 里的 9 个，含一句话基线。`l1-propbank` 只跑中文和英文（别的语言没有 PropBank）。
- **次数：** 每个条件在 3 个系统提示下各跑 1 次（`prompts/system/p1`、`p2`、`p3`，运行名也是 `p1`、`p2`、`p3`）；
  系统提示之后的内容三次完全相同。
- **材料：** `prepared/` 是用现在的训练数据生成的 few-shot 例子（BM25）。Navajo 的训练数据只有 5 句，全部用作那段
  带文档级关系的例子，所以它没有单句例子，固定和检索两种给法对它是同一份。

```bash
python3 usage_guard.py --exp full-sonnet &
for p in p1 p2 p3; do python3 run.py --exp full-sonnet --system $p --conds all; done
python3 score.py --exp full-sonnet && python3 search_log.py --exp full-sonnet
```
