# full-sonnet：素材 `materials/full` 在 Claude Sonnet 5.5 上的全量运行（进行中）

- **文档（`materials/full/data/`，整篇）：** `testset/` 里有文档级标注、且文本不在发布的训练集里的那些，共 23 篇、603 句：

  | 语言 | 篇数 | 句数 | 文档 | 说明 |
  |---|---|---|---|---|
  | 中文 | 15 | 236 | zh-0021 到 zh-0036 | |
  | 英文 | 1 | 29 | en-0005 | 见下 |
  | 捷克语 | 4 | 120 | cs-0001 到 cs-0004 | 文档级只有共指 |
  | Arapaho | 2 | 55 | arp-0003、arp-0005 | |
  | Navajo | 1 | 163 | nv-0004 | 训练数据只有 5 句 |

- **没用的测试文档：** en-0006、en-0008（文本在发布的训练集里）；en-0007（与 en-0005 同文）；en-0000、cs-0000
  （各是同样 100 个互不相干的句子，没有任何文档级标注，句子来自几十篇不同的文章，拆不成连贯的文档）。
- **条件：** `materials/full/design.json` 里的 9 个主条件，含一句话基线。`l1-propbank` 只跑中文和英文（别的语言没有 PropBank）。
- **次数：** 每个条件在 3 个系统提示下各跑 2 次，共 6 次（`prompts/system/p1`、`p2`、`p3`；运行名 `p1r1`、`p1r2`、
  `p2r1`……）；系统提示之后的内容完全相同。
- **输入：** 只有原文。Arapaho 和 Navajo 的 gold 文件里有语素切分、注释和英文翻译，不给模型。
- **材料：** `materials/full/prepared/` 是用现在的训练数据生成的 few-shot 例子（BM25）。Navajo 的训练数据只有 5 句，全部用作那段
  带文档级关系的例子，所以它没有单句例子，固定和检索两种给法对它是同一份。

- **反思：** 只做中文，48 个笔记条件，见上层 README 的“反思”。笔记在 `reflection/`。测试先只用 p1 跑一次。

容器在回合结束后会休眠，后台进程随之停止；两个脚本都可以原样重跑，已完成的会跳过。

```bash
python3 usage_guard.py --exp full-sonnet --limit 0.80 --every 300 --keep &
experiments/full-sonnet/run_main.sh zh "r1 r2"            # 主条件；其他语言：run_main.sh "en cs arp nv" "r1 r2"
experiments/full-sonnet/run_reflection.sh                 # 反思、笔记在练习文档和测试文档上的评测
TESTS="p2:r1 p3:r1" experiments/full-sonnet/run_reflection.sh   # 笔记条件换系统提示再跑
```
