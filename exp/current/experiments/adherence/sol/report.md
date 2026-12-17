# 笔记遵循度与残余错误：GPT-6.2 sol（反思模型 GPT-6.2 astra）

- 笔记：`experiments/full-gpt-sol/reflection2/diff-n527/r3-git/notes.md`（364 行，约 14.6 万字符）
- 带笔记的输出：`runs/n-diff-n527-r3-git/`，6 轮 x 15 篇中文测试文档（236 句/轮）；对照：`runs/r0-spec-pb-search/`，同样 6 轮
- 180 份输出全部完整（`problem` 均为 null，句数齐全），所以下面的 N 没有因为缺句而打折
- 方法：自己写的 penman/正则脚本（同目录下 `lib.py`、`lib2.py`、`b1.py`–`b13.py`、`resid.py`、`sample.py`、`strata.py`），没有调用任何模型，没有重算分数。计数单位是“出现处 x 轮次”；gold 一栏的分母是出现处的个数

背景分数（仅供对照，取自 `analysis/scores.json`、`fine.json`，中文）：综合 38.4 → 44.5，句级 43.0 → 48.3，情态 48.0 → 58.4，时间 13.8 → 17.7，共指 4.2 → 8.2。

## 第一部分：逐条遵循度

### 笔记的构成

这份笔记几乎每一行都是一段话，里面有一个结构模板和若干来自练习文档的具体句子；364 行里有 324 行带一个 6 字以上的中文句式。按每行的主要功能分层（脚本按关键词初分，再按通读修正，都是估计值）：

| 层 | 脚本初分 | 通读后的估计 | 说明 |
|---|---|---|---|
| (a) 格式 / 合式性 | 6 | 约 6 行（2%） | 反向角色不成环、修饰语写成节点、钟点写法、名字切分、-00 |
| (b) 全语料约定与标签偏好 | 25 | 约 30 行（8%） | individual-person、but-91、量词、焦点副词、体貌、:quote、实体类型 |
| (c) 抽象谓词与构式的结构模板 | 228 | 约 130 行（36%） | identity-91、include-91、have-condition-91、因果、等、是否…… |
| (d) 篇章默认（情态、时间、共指） | 28 | 约 50 行（14%） | 很多行只有后半段讲篇章，脚本会漏 |
| (e) 记录下来的词条 / 单句分析 | 77 | 约 150 行（40%） | 脚本归入 (c) 的行里约一半实际上只分析练习文档里的某一句 |

(e) 层的触发率（字符串粗查，测试文本去空格后匹配）：脚本归为 (e) 的 77 行里，69 行与测试文本至少共有一个 2 字以上的中文词（多是“表示、宣布、发现”这类常用词，不算真正触发），只有 10 行（13%）共有一个 3 字以上的串，2 行共有 4 字以上的串。全部 364 行合计，有 3 字以上共同串的是 31 行（8.5%）；笔记里出现的 3107 个中文词串中 829 个（27%）在测试文本里出现过。我实际找到、能观察遵循情况的词条级触发是 15 个左右（下表 34–45 号，另有 IUCN、有媒体关注、事发时 三处见逐条说明之后）。换句话说，词条层的笔记绝大部分在这 15 篇测试文档上根本没有机会起作用。

### 汇总表（45 条）

“带笔记 n/N”“对照 n/N”是照笔记做的次数；29–32 号是文档层的计数，分母的含义写在各条说明里。

| 编号 | 层 | 笔记行（节选） | 出现处 | 带笔记 n/N | 对照 n/N | 与 gold 一致? | 结论 |
|---|---|---|---|---|---|---|---|
| 1 | (a) | L191: Audit every inverse attachment once … Do not write :ARG0 back to tha… | 全部 236 句 x 6 轮（查 a:ARGx b 且 b:ARGy a 的二元环） | 1416/1416 | 1416/1416 | 是 | 遵循且正确，但对照组本来就不犯（无行为变化） |
| 2 | (a) | L163: Write lexical modifiers, quantifier words and classifier units as co… | 所有 :mod / :unit 边（带笔记约 803 条/轮） | 4818/4818 | 4428/4428 | 是 | 遵循且正确；对照组同样 0 违例 |
| 3 | (a) | L346: prefer h22m33 for both 22:33 and 22点33分; normalize an explicitly pos… | zh-0026 的 7 个钟点（s11 三个、s16、s19、s30 两个）x 6 轮 | 34/42 | 0/42 | 不一致 | 遵循（5/6 轮用 hHHmMM，1 轮用另一条笔记的 HHhMMm）；写法族与 gold 一致，但数值与 gold 不同（gold 不换算 24 小时、不补零） |
| 4 | (a) | L6: Keep current -92 names and numbering even where older graphs spell the… | have-org-role / have-rel-role 节点（带笔记 247 个 / 6 轮） | 247/247 | 213/213 | 否 | 遵循，对照同样全用 -92；测试 gold 多数是 -91（29 个 -91 对 8 个 -92）——笔记与测试 gold 相左，gold 自身也不一致 |
| 5 | (a) | L22: Look up senses after checking segmentation … A missing roleset calls … | 全部谓词；gold 有 35 个 -00 谓词 | 79/210 | 76/210 | 不一致 | 部分遵循、无法完全核对：-00 总数从 62.5/轮降到 40.5/轮（gold 35），但与 gold 同句同词的 -00 命中没有提高（13.2 对 12.7 / 35） |
| 6 | (b) | L333/L177/L320: use individual-person consistently for specifically named … | 所有带 :name 的人（带笔记 672 个 / 6 轮） | 672/672 | 3/698 | 不一致 | 遵循且基本正确（gold 89/108 是 individual-person）；gold 在 zh-0027、0029、0034、0035 里另有 19 个 person :na… |
| 7 | (b) | L31: Check each classifier independently: 款、套、名、个、具、篇、首、辆 etc.; demonstrat… | gold 的 143 个 :unit（按 句+量词 对齐） | 686/858 | 429/858 | 是 | 遵循且正确：gold 量词召回 80%（对照 50%），精确率 77%（对照 79%） |
| 8 | (b) | L94: Put the classifier of an ordinal inside the ordinal: 第二辆车 → 车 :ord (o… | 含“第N+量词 / 首次 / 首位”的 34 句 x 6 轮（含少量噪声句） | 124/204 | 36/204 | 不一致 | 遵循；gold 有 ordinal-entity 的 15 句里 10 句也把量词放在里面，但 zh-0023 的 gold 写成 :ord (第一) :unit (批) |
| 9 | (b) | L26: P，但Q normally but-91 :ARG1 P :ARG2 Q, not and-unexpected merely becau… | 含 但/却/虽然/尽管 的 27 句 x 6 轮 | 150/162 | 8/162 | 不一致 | 遵循；gold 14/27 句是 but-91，10/27 句是 contrast-91（zh-0029、0030、0034、0036），在后者上属于照字面过度套用 |
| 10 | (b) | L32: Preserve overt focus on the predicate it qualifies: 还/亦发现, 更发现, 亦附设, … | 也/还/都/则/却/就/已/已经/曾 共 106 个词 x 6 轮 | 519/636 | 117/636 | 不一致 | 遵循；gold 只在 45/106 处有这个节点——一半是对的，一半是过度套用 |
| 11 | (b) | L38: Build the content argument first; decide :quote by attribution, not p… | :quote 边；gold 只有 4 句有（都在 zh-0024） | 6/24 | 24/24 | 不一致 | 遵循过头：无引语处的多余 :quote 从 272/1392 句次降到 77/1392，但 gold 有 :quote 的 4 句也只剩 6/24 |
| 12 | (b) | L12: **Keep referential event nouns bare:** 惨剧 …, 宴会 …, 演唱会 …, also 事件、事故、… | 典礼 11 句、仪式 4 句、会面 13 句、比赛 1 句、表演 3 句（x 6 轮） | 152/192 | 45/192 | 不一致 | 遵循；对 典礼/仪式/事件 正确，对 会面/比赛/表演 是过度套用（gold 12/13 句写 会面-01） |
| 13 | (b) | L11: In a press history normally retain printed 《 … 》 in a newspaper name … | 带《》的 5 句 x 6 轮 | 12/30 | 0/30 | 否 | 笔记互相冲突，行为不稳定：12/30 把《》写进 name；gold 0/5、对照 0/30 —— 遵循 L11 时与 gold 相左 |
| 14 | (b) | L16: Country-region suits 加东、加西、中国大陆 …；L277: Taiwan in this account is cou… | “中国大陆”“大陆”“台湾”的命名实体（带笔记 126 个 / 6 轮） | 126/126 | 63/117 | 不一致 | 遵循；gold 多数一致（大陆 7/7、台湾 6/10 是 country-region；台湾另有 province 2、country 2） |
| 15 | (b) | L81/L254: Keep Chinese magnitudes when they characterize a population: hav… | 5 处带 万/亿 的数量（zh-0021 s5、zh-0031 s3、zh-0024 s11、zh-0032 s5、zh… | 16/30 | 0/30 | 否 | 约一半遵循；测试 gold 5 处里 4 处写成阿拉伯数字（200000、300000、100000），have-quant-91 一次也没有——笔记与 gold 相左 |
| 16 | (b) | L36: Separate the generic function (process for a command's purpose, a pha… | p1r1 中与 gold 同句同词的 717 个带体貌的谓词 | 483/717 | 405/682 | 否 | 体貌笔记整体收益小（一致率 67% 对 59%）；process 仍然滥用：模型标 process 的 103 处里 gold 只有 5 处是 process |
| 17 | (c) | L2: **Test for equation before using :mod, 是-01 or have-role-91.** 《X》是一款…… | gold 含 identity-91 的 67 句 x 6 轮 | 293/402 | 80/402 | 是 | 遵循且正确（对照多用 have-role-91 / have-mod-91 / 是-01） |
| 18 | (c) | L13: Preserve an overt head whose content is specified. X被杀事件, 自杀事件 … → 事件… | gold 没有 identity-91 的 169 句 x 6 轮（看多出来的 identity-91）；另精读 4 例 | 153/1014 | 21/1014 | 否 | 照字面过度套用：15% 的句次多出 gold 没有的 identity-91；精读的 4 例 gold 都是 :mod / :purpose |
| 19 | (c) | L15: For X等人 … admits include-91 :ARG1 (and X … 等) :ARG2 人/一行人；L56/L137: t… | X等人 3 句（zh-0026 s16、s18，zh-0027 s15）+ X等N 8 句，x 6 轮 | 58/66 | 42/66 | 不一致 | 遵循；等人→include-91 18/18（gold 仅 1/3）；等+名词→:example 40/48（对照 42/48、gold 8/8），另 8/48 被换成 inclu… |
| 20 | (c) | L37: Distinguish embedded choice (确定-01 :ARG1 (umr-choice :op1 P :op2 Q)) … | 含“是否”的 5 句 x 6 轮 | 30/30 | 14/30 | 否 | 遵循，但与测试 gold 相左：gold 0/5 用 truth-value（用 :polarity umr-unknown/amr-unknown 或 umr-choice） |
| 21 | (c) | L28: 若P则Q admits have-condition-91, but 当P时/后就Q often expresses time. | 含“如果”的 3 句（zh-0021 s2、zh-0030 s5、s9）x 6 轮 | 18/18 | 3/18 | 是 | 遵循且正确（gold 3/3 是 have-condition-91；对照 15/18 用 :condition） |
| 22 | (c) | L93: 其中/…中 introducing a breakdown favors include-91, not an extra top-lev… | 含“其中”的 4 句 x 6 轮 | 12/24 | 8/24 | 不一致 | 部分遵循；gold 只有 1/4 用 include-91，另外 :mod 其中 节点 13/24（gold 1/4） |
| 23 | (c) | L85: Keep the informative predicate as head when a phase only qualifies it… | 含 开始/继续 的 13 句 x 6 轮 | 23/78 | 2/78 | 否 | 部分遵循（4 句上稳定套用）；只有 1 句（zh-0023 s17）与 gold 一致，gold 多数把 开始/继续 作中心语 |
| 24 | (c) | L30: Use 前 :op1 (temporal-quantity :quant 25 :unit 年) for 25年前 | “N 年前 / N 天后 / 半分钟后”7 处 x 6 轮 | 27/42 | 1/42 | 不一致 | 遵循，较对照更接近 gold（对照写 后 :extent (temporal-quantity)）；gold 7 处里 2 处完全同形、3 处是 后 :op1 其他写法 |
| 25 | (c) | L208: For 在/当P时Q, first try Q :temporal P directly … Retain 后 or 期间 when t… | 含“时/时分”的 17 句 x 6 轮 | 99/102 | 99/102 | 不一致 | 遵循（对照同样不写 时 节点，无变化）；gold 5/17 句保留 时 :op1 P |
| 26 | (c) | L259: Test 据X报告，P by paraphrasing X报告P: when X is the reporter, root at 报告… | zh-0030 s1、zh-0024 s18（各 6 轮） | 12/12 | 12/12 | 不一致 | 遵循（对照相同）；zh-0024 s18 与 gold 一致，zh-0030 s1 gold 以 根据-01 为根 |
| 27 | (c) | L192: T发生爆炸，致使P、Q → root 爆炸-01 … and :cause-of (and P Q)；L78: … with an ov… | 含 导致/造成/使/引发 的 13 句 x 6 轮 | 68/78 | 78/78 | 不一致 | 笔记相互牵制：因果动词保留为谓词 68/78（gold 8/13），:cause(-of) 12/78（gold 4/13）；zh-0033 s1 上 3 轮按 L192、3 轮按… |
| 28 | (c) | L133: Keep the overt necessity predicates rather than representing their e… | 含“应该/应”的 3 句、“可以/可”的 4 句 x 6 轮 | 21/42 | 0/42 | 否 | 半数遵循；gold 0/3（应该）和 1/4（可以）把情态词写成谓词——与测试 gold 相左 |
| 29 | (d) | L42: **Choose the main temporal anchor before adding date links.** News co… | 全部时间三元组（带笔记 1506 条/轮，gold 717 条） | 228/239 | 80/239 | 是 | 遵循且方向正确：以 DCT 为父的三元组 228/轮（对照 80，gold 239），:contained 83/轮（对照 318，gold 57）；但按（句,词）近似对齐的精确率… |
| 30 | (d) | L43: Don't mediate every transition through 最终、之后、随即 via :depends-on …；L42… | :depends-on 三元组与经由时间词节点的链 | 99/28 | 166/28 | 不一致 | 部分遵循：:depends-on 98.7/轮（对照 165.5，gold 28）；精读 35 句中仍有约 12 句经由 最近/曾/后/截至/date-entity 等节点绕行 |
| 31 | (d) | L41: … identity definitions, narrated acts, ordinary reported contents and… | 全部情态三元组（带笔记 1223 条/轮，gold 933 条） | 1090/1223 | 1033/1426 | 是 | 遵循且正确：非 author 的父节点 131.5/轮（对照 341.3，gold 56）；purpose / have-condition 常量 0（对照 30.4）；近似精确率… |
| 32 | (d) | L44/L45/L220: Keep reference selective … test a proposed coreference tripl… | 全部共指三元组（带笔记 403 条/轮，gold 68 条） | 403/68 | 620/68 | 不一致 | 部分遵循：条数减少三分之一，但仍是 gold 的 6 倍；近似精确率 3.8%（对照 1.8%），召回 22%（对照 17%） |
| 33 | (d) | L41: Suspected claims under 怀疑、疑似、可能 often receive author neutral-affirmat… | 含“可能”的 10 句 x 6 轮（看该句是否出现 neutral-* 强度） | 38/60 | 48/60 | 否 | 遵循（多数用 neutral-affirmative），但测试 gold 对“可能”8/10 句用 partial-affirmative——与 gold 相左 |
| 34 | (e) | L8: 工作人员 → 人员 :ARG0-of (工作-01 :place … :aspect habitual); 负责人 → 人 ARG0 of … | zh-0026 s18“工作 人员”x 6 轮 | 6/6 | 0/6 | 否 | 遵循，但测试 gold 写成一个概念 工作人员——笔记与 gold 相左 |
| 35 | (e) | L174: 前 in 前总统 usually modifies 总统, not a separate date. | “前 总统/主席/委员/参议员/男友”5 句 x 6 轮 | 30/30 | 22/30 | 是 | 遵循且正确（gold 可查的 3 句都是 :mod (前)） |
| 36 | (e) | L51: 中国政府 or 美国铸币局 may name the institution 政府/铸币局 and attach the country … | “中国 政府”5 句 x 6 轮 | 30/30 | 0/30 | 不一致 | 遵循；gold 3/5 同形（government-organization :name "政府" :place country），1/5 是普通名词 政府 :place coun… |
| 37 | (e) | L10: BBC as reporter company, Twitter as platform cultural-artifact. | zh-0027 s4、s7 的“Twitter”x 6 轮 | 12/12 | 0/12 | 否 | 遵循，但测试 gold 是 company（且挂 :place，模型挂 :medium）——笔记与 gold 相左 |
| 38 | (e) | L107: For dynastic history use the era as expressed: 秦代 or 清代 can be lexic… | zh-0022 s8“唐代”x 6 轮 | 6/6 | 2/6 | 是 | 遵循且正确（按类比从 秦代/清代 推到 唐代） |
| 39 | (e) | L30: 截至 :op1 date-entity for a cutoff | zh-0031 s3“截至 1 月 15 日”x 6 轮 | 6/6 | 1/6 | 不一致 | 遵循；gold 同样以 截至 为节点挂日期，但角色写的是 :ARG0 |
| 40 | (e) | L95: 此后 may be 后 :op1 此, with 此 resuming a prior event. | zh-0021 s9“此后”x 6 轮 | 6/6 | 0/6 | 否 | 遵循，但测试 gold 是整体 此后——笔记与 gold 相左 |
| 41 | (e) | L91: 以方/以色列方面 resuming Israel as actor can use the country directly.（与 L16… | zh-0033 s8“以方”x 6 轮 | 2/6 | 0/6 | 是 | 未稳定遵循：2/6 直接用国家（与 gold 一致），2/6 按 L16 写 方 :mod country，2/6 保留 以方 |
| 42 | (e) | L6: Keep lexical kin nouns when sufficient (父亲 :possessor 他们). For X的女儿Y, … | zh-0027 s8“其 父亲”、s7“父母”x 6 轮 | 11/12 | 2/12 | 不一致 | 遵循；gold 一处同形（父亲 :possessor），一处用 have-rel-role-91（父母） |
| 43 | (e) | L1: Use person for 他们 and lexical 人 :quant 2 for 二人. | “二人/两人”6 句 x 6 轮 | 27/36 | 2/36 | 否 | 遵循，但测试 gold 写整体 二人（0/6 是 人 :quant 2）——笔记与 gold 相左 |
| 44 | (e) | L16: Look through 的 and adjacent nouns for the relation they express: 英国人 … | “美国人”“中国人”2 句 x 6 轮 | 11/12 | 0/12 | 不一致 | 遵循；拆分与 gold 一致，但 gold 的角色是 :mod（可查的 1 句） |
| 45 | (e) | L18: 检查关键词 retains 检查-01 ARG1 词 :mod 关键；L358: In a keyword system use 系统 :… | zh-0029 s15“关键词”x 6 轮 | 6/6 | 0/6 | 否 | 照字面套用到不该用的地方：笔记出自一篇游戏说明，这里是评论文里的普通名词，gold 是 关键词 |

### 逐条说明与例子

**1. 遵循且正确，但对照组本来就不犯（无行为变化）**

> L191: Audit every inverse attachment once … Do not write `:ARG0` back to that same 人 inside 工作.

脚本在 1416 个带笔记的句图和 1416 个对照句图里都没有找到“反向角色再指回自己”的二元环；gold 也没有。这条笔记针对的是练习文档上的错误，在测试文档上有无笔记都不出现，所以它“被遵循”，但看不出是笔记的功劳。

- 例：zh-0026 s18
  - 带笔记：`(s18w / 人员 :ARG0-of (s18r / 工作-01 :aspect habitual))`
  - 对照：`(s18w / 人员 :mod (s18j / 工作))`
  - gold：`(s18x2 / 工作人员)`

**2. 遵循且正确；对照组同样 0 违例**

> L163: Write lexical modifiers, quantifier words and classifier units as concept nodes, e.g. `:mod (m / 该) :unit (u / 篇)`, not symbolic attribute constants.

带笔记 6 轮共约 4818 条 :mod/:unit 边，没有一条把值写成常量；对照也是 0。gold 里反而有 1 处常量（zh-0026 s34 `:unit "名"`）。同第 1 条：遵循，但没有可观察的行为变化。

- 例：zh-0031 s3
  - 带笔记：`:unit (s3u / 栋)`
  - 对照：`(对照同为节点)`
  - gold：`:unit (s3x10 / 栋)`

**3. 遵循（5/6 轮用 hHHmMM，1 轮用另一条笔记的 HHhMMm）；写法族与 gold 一致，但数值与 gold 不同（gold 不换算 24 小时、不补零）**

> L346: prefer `h22m33` for both 22:33 and 22点33分; normalize an explicitly post-noon 1点32分 to `h13m32`（与 L248 `Write exact clock readings with both hour digits, e.g. `00h15m`` 相互矛盾）

“下午 4 时 03 分”：带笔记 5 轮写 `h16m03`，p2r2 整篇写成 `16h03m`（那是 L248 的格式——两条笔记给了两种写法，模型在不同轮次各取其一）；对照写字符串 `"16:03"` 或只写小时。gold 是 `h4m3`、`h7m15`、`h4m56`、`h4许`：同属 h..m.. 写法，但不做 24 小时换算也不补零，所以笔记要求的“规范化”在 AnCast 上并不能与 gold 对上。p1r1 的 s11 还把前两个钟点并成一个 `and`，只留下 2 个 :time。

- 例：zh-0026 s19
  - 带笔记：`:time (s19t / h16m03)`
  - 对照：`:time "16:03"`
  - gold：`:time (s19h / h4m3)`

**4. 遵循，对照同样全用 -92；测试 gold 多数是 -91（29 个 -91 对 8 个 -92）——笔记与测试 gold 相左，gold 自身也不一致**

> L6: Keep current `-92` names and numbering even where older graphs spell them `-91`.

规格说明本来就写 -92，所以有无笔记模型都 100% 用 -92。测试 gold 里 have-org-role-91 有 25 个、-92 只有 8 个，have-rel-role 4 个全是 -91。笔记预料到了“older graphs spell them -91”，但让模型坚持 -92，在这批文档上每个这样的节点都算概念不匹配；另外带笔记的输出还给这些关系加 `:aspect state`，gold 没有。

- 例：zh-0032 s3
  - 带笔记：`:ARG1-of (s3h / have-org-role-92 :ARG2 (s3j / country … "日本") :ARG3 (s3t / 首相) :aspect state)`
  - 对照：`同（have-org-role-92）`
  - gold：`:ARG1-of (s3h / have-org-role-91 :ARG3 (s3x1 / 首相) :ARG2 (s3c1 / country …))`

**5. 部分遵循、无法完全核对：-00 总数从 62.5/轮降到 40.5/轮（gold 35），但与 gold 同句同词的 -00 命中没有提高（13.2 对 12.7 / 35）**

> L22: Look up senses after checking segmentation … A missing roleset calls for `-00`, not an invented `-01`.

我不能离线核对每个 -01 是否“编造”（没有重跑 PropBank 查询），只能数 -00：带笔记后 -00 少了三分之一，数量更接近 gold，但 gold 标 -00 的 35 处里模型只在约 13 处也标 -00，与对照相同。其余的差别多是切分不同（gold `联系-01`，模型 `联系上-00`；gold `继续-00`，模型 `继续-01`）。细粒度评分里词义一项反而从 89.7 降到 85.8。

- 例：zh-0021 s9
  - 带笔记：`(s9x / 斜贯-00 …) … :ARG1-of (s9j / 继续-01 :aspect activity)`
  - 对照：`(斜贯-00 …)`
  - gold：`斜贯-00；继续-00`

**6. 遵循且基本正确（gold 89/108 是 individual-person）；gold 在 zh-0027、0029、0034、0035 里另有 19 个 `person :name`**

> L333/L177/L320: use `individual-person` consistently for specifically named humans, including surname-only mentions …

这是行为变化最大的一条：对照 698 个有名字的人里只有 3 个 `individual-person`，带笔记 672 个全部是。gold 82% 一致；不一致的全是 gold 自己换了写法（zh-0034 的 6 个、zh-0027 的 7 个、zh-0035 的 4 个是 `person`）。笔记里“Overt 他/他们 can still be `person`”也照做了（代词 person 12.3/轮，individual-person 2/轮；gold 是 10 和 5）。

- 例：zh-0024 s18
  - 带笔记：`(s18m / individual-person :name (s18n / name :op1 "马云"))`
  - 对照：`(s18p / person :name (s18n / name :op1 "马云"))`
  - gold：`(s18i2 / individual-person :name (s18n / name :op1 "马云"))`

**7. 遵循且正确：gold 量词召回 80%（对照 50%），精确率 77%（对照 79%）**

> L31: Check each classifier independently: 款、套、名、个、具、篇、首、辆 etc.; demonstratives may also have units.

:unit 边从 94.5/轮升到 150.2/轮（gold 144）。没对上的主要是 gold 不写量词的地方（`一所私立学校` gold 只有 `:quant`）和把“万美元”“亿元”当单位的地方。

- 例：zh-0023 s9
  - 带笔记：`(s9t / 任务 :quant 2 :unit (s9c / 次) …)`
  - 对照：`6 轮都没有 `:unit (次)``
  - gold：`(任务 … :quant (s9x14 / 两) :unit (s9x15 / 次))`

**8. 遵循；gold 有 ordinal-entity 的 15 句里 10 句也把量词放在里面，但 zh-0023 的 gold 写成 `:ord (第一) :unit (批)`**

> L94: Put the classifier of an ordinal inside the ordinal: `第二辆车` → 车 `:ord (ordinal-entity :value 2 :unit 辆)`; likewise 第三次 and 第一批次.

`首位`、`第二次`、`第三个`、`第一名` 都得到 `:unit`，对照基本不写。zh-0026、zh-0029、zh-0035 的 gold 同此；zh-0023 的 gold 则完全不用 ordinal-entity（`动物 :ord (第一) :unit (批)`），所以同一条笔记在不同文档上得分相反。“首次”一律写成 `ordinal-entity :value 1`（30/30，对照也是 30/30），gold 5 处里 3 处如此、1 处是 `:mod 首次`。

- 例：zh-0026 s6
  - 带笔记：`(s6h / 元首 :mod (s6u2 / 卸任) :ord (s6o / ordinal-entity :value 1 :unit (s6w / 位)))`
  - 对照：`(s6h / 元首 … :ord (s6o / ordinal-entity :range-start (s6d / 分治-01 …) :value 1))`
  - gold：`(s6x12 / 元首 … :ord (s6o / ordinal-entity :value (s6x15 / 1) :unit (s6x16 / 位)))`

**9. 遵循；gold 14/27 句是 but-91，10/27 句是 contrast-91（zh-0029、0030、0034、0036），在后者上属于照字面过度套用**

> L26: `P，但Q` normally `but-91 :ARG1 P :ARG2 Q`, not `and-unexpected` merely because Q is surprising. Initial 但/可是/但是 can leave one operand implicit …

对照用 `and-but / and-contrast / and-unexpected / :concession`（84+38 次），带笔记几乎全部改成 `but-91`，句首“但”也按笔记写成只有 `:ARG2` 的单边 but-91（zh-0024 s3）。gold 在新闻、百科类文档里确实是 but-91；在四篇评论类文档里同样的“但…却”标成 `contrast-91`，模型 6 轮里只有 1 次用 contrast-91。笔记里其实写了“`而…则…` opposing the fates of two groups favors contrast-91”，但没有被用到“但…却”上。

- 例：zh-0036 s9
  - 带笔记：`(s9b / but-91 :ARG1 (可以-01 …) :ARG2 (缓-01 :ARG1 (归属感) :mod (却) :polarity - :aspect state))`
  - 对照：`(and-contrast :op1 … :op2 …)`
  - gold：`(contrast-91 :ARG1 (缓-01 …) :ARG2 (缓-01 :aspect state :ARG2 (归属感) :modal-strength full-negative :polarity -))`

**10. 遵循；gold 只在 45/106 处有这个节点——一半是对的，一半是过度套用**

> L32: Preserve overt focus on the predicate it qualifies: `还/亦发现`, `更发现`, `亦附设`, `都声称`, `则声称`, `却是Y` often take :mod … 共 qualifies the sale, 已 its attained status

带笔记后“已”12/12、“已经”8/8、“曾”9/9、“也”24.8/28 都成了 `:mod` 节点，对照只有 1、0.2、0.8、7.3。gold 分别只有 6、2、5、11 个。也就是说模型把“often take :mod”当成了“一律写”，每多写一个 gold 没有的节点都是一次精确率损失；写了的地方标签也常不同（gold `:temporal (曾)`，模型有时 `:mod (曾)`）。

- 例：zh-0031 s3
  - 带笔记：`(s3c / 造成-01 … :mod (s3y / 已) :aspect performance)`
  - 对照：`(造成-01 …)（无 已）`
  - gold：`(s3x / 造成-02 :ARG0 (野火 :mod (这些)) :ARG1 (死亡-01 …) :aspect performance)（无 已）`

**11. 遵循过头：无引语处的多余 :quote 从 272/1392 句次降到 77/1392，但 gold 有 :quote 的 4 句也只剩 6/24**

> L38: Build the content argument first; decide `:quote` by attribution, not punctuation alone. An indirect police tally under 声称 or `有消息指P` can have no quote edges.

:quote 边从 93.3/轮降到 18.7/轮（gold 5）。方向是对的，但笔记把间接引语的 :quote 一并劝掉了：zh-0024 s8、s13、s19 的“表示/告诉”gold 有 :quote，带笔记 0/18 保留（对照 18/18）；只有直接引语 s7（“他说：‘…’”）6/6 保留。同时仍在 zh-0026 s20–22、zh-0029 s2/s11/s18、zh-0034 s2–3 等 gold 没有 :quote 的带引号句上 6/6 地加 :quote。

- 例：zh-0024 s8
  - 带笔记：`(s8b2 / 表示-01 :ARG0 … :ARG1 (重返-01 …))（无 :quote）`
  - 对照：`… :aspect performance :quote s8s)`
  - gold：`gold 该句有 :quote`

**12. 遵循；对 典礼/仪式/事件 正确，对 会面/比赛/表演 是过度套用（gold 12/13 句写 会面-01）**

> L12: **Keep referential event nouns bare:** 惨剧 …, 宴会 …, 演唱会 …, also 事件、事故、比赛、爆炸案、仪式、挑战 in comparable uses. Do not create a `-00` event …

典礼：光杆 65/66（对照 32/66，其余写成 `典礼-00`），gold 9/11 光杆；仪式 24/24（对照 13/24），gold 4/4。这部分是笔记的直接收益。但模型把同一条规则推到“会面”上：48/78 写成光杆 `会面`，对照 78/78 是 `会面-01`，gold 12/13 句是 `会面-01`（只有 s14 这一句光杆）。“比赛”5/6 光杆、gold `比赛-01`。笔记列的是练习文档里的名词，模型按类比扩大了范围。

- 例：zh-0026 s14
  - 带笔记：`(s14j / 举行-01 :ARG1 (s14m / 会面) :place …)`
  - 对照：`(s14m / 会面-01 :place …)`
  - gold：`(举行-01 :ARG1 (s14x2 / 会面) …)；但 s29：(结束-01 :ARG0 (会面-01 :aspect activity))`

**13. 笔记互相冲突，行为不稳定：12/30 把《》写进 name；gold 0/5、对照 0/30 —— 遵循 L11 时与 gold 相左**

> L11: In a press history normally retain printed 《 … 》 in a newspaper name …；L178: In an episode profile omit 《 》 from show, film and cited outlet names；L291: … can have unbracketed names

三条笔记按体裁给了相反的做法。测试文档不属于其中任何一种体裁，模型就按“报纸名”触发 L11：《成都晚报》《纽约时报》在多数轮次带书名号，《新闻联播》、公约名、歌名不带。gold 一律不带。这是“记录了具体语料的做法、但没有可迁移的判别条件”的典型。

- 例：zh-0033 s8
  - 带笔记：`(s8n / newspaper :name (s8n2 / name :op1 "《" :op2 "纽约时报" :op3 "》"))`
  - 对照：`(s8n / newspaper :name (s8m / name :op1 "纽约时报"))`
  - gold：`(s8n / newspaper :name (s8n2 / name :op1 "纽约时报"))`

**14. 遵循；gold 多数一致（大陆 7/7、台湾 6/10 是 country-region；台湾另有 province 2、country 2）**

> L16: Country-region suits 加东、加西、中国大陆 …；L277: Taiwan in this account is country-region.

对照把“台湾”写成 territory（26）、country-region（18）、country-partition（9）、geo-political-entity（9）、location（4）；带笔记 66/66 是 country-region。类型对了，挂接角色仍常不同（上例 `:source` 对 `:place`）。

- 例：zh-0026 s35
  - 带笔记：`(s35k / 客人 :source (s35g / country-region :name … "台湾"))`
  - 对照：`p1r1 同为 country-region；p3r1：(客人 :mod (country-partition :name … "台湾"))`
  - gold：`(s35x7 / 客人 :place (s35c / country-region :name … "台湾"))`

**15. 约一半遵循；测试 gold 5 处里 4 处写成阿拉伯数字（200000、300000、100000），have-quant-91 一次也没有——笔记与 gold 相左**

> L81/L254: Keep Chinese magnitudes when they characterize a population: `have-quant-91 :ARG2 (x / 1760万) :unit 人` …；L50: retain scaled units such as `:quant 14 :unit 万元`.

对照一律展开成数字（652000000、200000、18000000000）。带笔记后 zh-0021 s5 有 5/6 轮保留 `6.52亿`（其中 3 轮套上 `have-quant-91 … :unit 人`），zh-0024 s11 6/6 写 `:unit (亿元 …)`，zh-0032 s5 2/6 写 `30万`。gold 只有 zh-0021 s5 是 `:quant 6.52 :unit (亿)`，其余都是展开的数字。这条是练习语料某一篇的写法，照做在测试集上多数是丢分。

- 例：zh-0032 s5
  - 带笔记：`(s5w / 核废水 :quant (s5m / 30万) :unit (s5t / 吨) …)`
  - 对照：`(核废水 … :quant (mass-quantity :quant 300000 :unit (吨)))`
  - gold：`(s5x2 / 核废水 :unit (s5x3 / 吨) :quant 300000 …)`

**16. 体貌笔记整体收益小（一致率 67% 对 59%）；`process` 仍然滥用：模型标 process 的 103 处里 gold 只有 5 处是 process**

> L36: Separate the generic function (`process` for a command's purpose, a phase's characteristic act, a game's topic) from the bounded move performed (`performance`) …；L35: Aspect describes the construal …

带笔记后 `perfective` 从 26/轮降到 0.5/轮、`activity` 从 117 降到 64，这是对的。但 `process` 仍有 113/轮（gold 全部只有 26）：笔记多处写“proposed acts as process”“intended … process”，模型把几乎所有内嵌的、未实现的事件都标成 process，而 gold 在这些位置是 state（31）、performance（12）或干脆不标体貌（42）。另有约 200 个节点是模型标了体貌、gold 没标（identity-91、have-org-role-92 上的 `:aspect state` 等）。

- 例：zh-0035 s24
  - 带笔记：`(捐款-01 :ARG0 s24p … :aspect process)`
  - 对照：`(捐款-01 … :aspect process)`
  - gold：`(捐款-01 :aspect state …)`

**17. 遵循且正确（对照多用 have-role-91 / have-mod-91 / 是-01）**

> L2: **Test for equation before using `:mod`, 是-01 or have-role-91.** `《X》是一款…游戏` → `identity-91` ARG1 named `game`, ARG2 …

identity-91 从 20/轮升到 102/轮（gold 86），have-role-91 从 21.8 降到 0.8（gold 2）。细粒度评分里抽象谓词核心论元一项从 29.6 升到 48.1，主要来自这里。

- 例：zh-0023 s16
  - 带笔记：`(s16i / identity-91 :ARG1 (s16d / 狗) :ARG2 (s16a / 动物 :mod (哺乳) :mod (大型) :ord (ordinal-entity :value 1 :unit (批)) :ARG0-of (进入-01 …)) :aspect state)`
  - 对照：`(s16h / have-role-91 :ARG1 (s16d / 狗) :ARG3 (s16m / 动物 …) :aspect state)`
  - gold：`(s16i / identity-91 :ARG1 (s16d / 狗) :ARG2 (s16a / 动物 :mod (大型) :mod (哺乳) :ord (第一) :unit (批) :mod (进入-01 …)) :aspect state)`

**18. 照字面过度套用：15% 的句次多出 gold 没有的 identity-91；精读的 4 例 gold 都是 `:mod` / `:purpose`**

> L13: Preserve an overt head whose content is specified. `X被杀事件`, `自杀事件` … → 事件 identified with 杀-01 … Similarly 能力、机会、情报、准备工作、标语、方式、形式 can be identified with their content.

笔记给的名词是 事件、能力、机会、方式等；模型把模板推广到任何“名词 + 内容”的组合：`重组令`→令=重组-01，`登月的壮举`→壮举=登月-00（zh-0023 s14），`没能返回地球的情况`→情况=返回-01（zh-0023 s15），`政府安抚投资者的举动`→举动=安抚-01（zh-0024 s5，gold 是 `举动 :purpose 安抚-01`）。每次都多出一个 identity-91 节点、一个多余的 `:aspect state`，以及文档层多余的时间、情态三元组。

- 例：zh-0024 s17
  - 带笔记：`(令 :ARG1-of (identity-91 :ARG2 (重组-01 :ARG1 s17o :aspect process) :aspect state))`
  - 对照：`(令 :topic (s17z / 重组-01 :ARG1 s17a :aspect performance))`
  - gold：`(下达-01 … :ARG1 (令 :mod (重组)) :aspect performance)`

**19. 遵循；`等人`→include-91 18/18（gold 仅 1/3）；`等+名词`→:example 40/48（对照 42/48、gold 8/8），另 8/48 被换成 include-91（变差）**

> L15: For `X等人` … admits `include-91 :ARG1 (and X … 等) :ARG2 人/一行人`；L56/L137: the named items illustrate the head: attach `:example` to 巨擎/邻国/地区 and do not add 等 as another member.

“等+名词”对照组本来就会写 `:example`，笔记没有带来收益，反而让 zh-0032 s2、zh-0034 s7、zh-0035 s7 在 2–3 轮里改成 include-91（两条笔记的适用条件靠“是否跟踪某一行人”来区分，模型分不稳）。“X等人”则 100% 按笔记写成 include-91；gold 三句里只有 zh-0026 s18（“马英九一行人”）用了 include-91。

- 例：zh-0026 s16
  - 带笔记：`(开门-01 :ARG0 (s16g / 人 :ARG2-of (s16i / include-91 :ARG1 (s16a2 / and :op1 (individual-person … "习近平") :op2 … "宋涛" …))))`
  - 对照：`(and :op1 (person … "习近平") … :op5 (等))`
  - gold：`gold 该句没有 include-91，也没有 :example`

**20. 遵循，但与测试 gold 相左：gold 0/5 用 truth-value（用 `:polarity umr-unknown`/`amr-unknown` 或 umr-choice）**

> L37: Distinguish embedded choice (`确定-01 :ARG1 (umr-choice :op1 P :op2 Q)`) from binary 是否P (`truth-value :polarity-of P`) or a disjunction.

对照一半用 truth-value、一半在内嵌谓词上写 `:mode interrogative :polarity umr-unknown`；带笔记 30/30 是 truth-value。gold 在 zh-0024 s5 写 `能-01 … :polarity amr-unknown`，在 zh-0029 s17 写 `:polarity umr-unknown :mode interrogative`，在 zh-0033 s6 写 `umr-choice :op1`——恰好是笔记说“不要”的那几种。

- 例：zh-0033 s6
  - 带笔记：`(评论-01 :ARG0 s6g :ARG1 (s6q / truth-value :polarity-of (s6f / 发动-01 :ARG0 s6g :ARG1 (连环爆炸) :aspect performance)) :manner (直接) :polarity - …)`
  - 对照：`(评论-01 … :ARG1 (truth-value :polarity-of (发动-01 …)))`
  - gold：`(评论-02 :ARG0 (政府 …) :ARG1 (s6u / umr-choice :op1 (s6x6 / 发动-01 :ARG1 (爆炸-01 :manner (连环)))) :manner (直接 :polarity -) …)`

**21. 遵循且正确（gold 3/3 是 have-condition-91；对照 15/18 用 `:condition`）**

> L28: `若P则Q` admits have-condition-91, but 当P时/后就Q often expresses time.

样本很小（3 句），但 6 轮全部一致。全语料 gold 有 11 个 have-condition-91，带笔记只有 3.8/轮：没有显式“如果”的条件句（zh-0030 s7 “证照不全那岂不是…”，gold 用 have-condition-91）模型 6 轮里只偶尔写出；“即使/即便”两句既没有 have-condition-91 也没有让步关系。

- 例：zh-0021 s2
  - 带笔记：`(s2c / have-condition-91 :ARG1 (s2h / 出现-01 :ARG1 (日食) :aspect performance) :ARG2 (s2a3 / and :op1 (have-place-91 …) …))`
  - 对照：`(出现-01 :ARG1 (日食-00 …) :condition (and :op1 (在-01 …) …))`
  - gold：`(s2h / have-condition-91 :ARG1 (s2x / 出现-01 :ARG1 (日食) :aspect performance) :ARG2 (s2a / and :op1 (穿过-01 …) …))`

**22. 部分遵循；gold 只有 1/4 用 include-91，另外 `:mod 其中` 节点 13/24（gold 1/4）**

> L93: `其中/…中` introducing a breakdown favors include-91, not an extra top-level claim.

这句的 include-91 来自“之一”而不是“其中”，对照也写了。真正由“其中”引出的 zh-0021 s5（“其中超过 6.52 亿人…”）带笔记 6/6 加 include-91，gold 没有；zh-0022 s2（“其中太平洋玳瑁分布于…”）gold 把两个分句挂成 `:example`，模型写成并列。

- 例：zh-0021 s10
  - 带笔记：`(geographic-entity :name … "尼亚加拉" "瀑布" :ARG1-of (include-91 :ARG2 (瀑布 :quant 3 :mod (大) :place (世界)) :ARG3 1 :aspect state)) :mod (其中) :mod (也)`
  - 对照：`(… :ARG1-of (include-91 :ARG2 (瀑布 :quant 3 …) :aspect state)) :mod (完全) :mod (也)`
  - gold：`(river :name … :ARG1-of (include-91 :ARG2 (瀑布 :mod (and :op1 (世界) :op2 (三-大)))))`

**23. 部分遵循（4 句上稳定套用）；只有 1 句（zh-0023 s17）与 gold 一致，gold 多数把 开始/继续 作中心语**

> L85: Keep the informative predicate as head when a phase only qualifies it: `开始面临问题` → 面临-01 `:ARG1-of (开始-01)`; likewise 联合起来 with 开始, or 进行 with 继续.

zh-0023 s17“也开始迈向商业化”带笔记 6/6 写成 `迈向-01 :ARG1-of (开始-01)`，与 gold 一致，对照 0/6——这是这条笔记唯一的命中。zh-0021 s9、zh-0027 s14、zh-0032 s5 同样被翻转，gold 却是 `继续-00`/`开始-01` 作中心语或 `:mod`。其余 9 句（“继续打击”“开始运营”等）模型保持中心语，与 gold 一致。

- 例：zh-0021 s9
  - 带笔记：`(斜贯-00 … :temporal (后 :op1 (此)) :ARG1-of (s9j / 继续-01 :aspect activity) :aspect activity)`
  - 对照：`(继续-01 :ARG1 (斜贯-00 …))`
  - gold：`gold：继续-00 作中心语（`:op1 (继续-00 …)`）`

**24. 遵循，较对照更接近 gold（对照写 `后 :extent (temporal-quantity)`）；gold 7 处里 2 处完全同形、3 处是 `后 :op1` 其他写法**

> L30: Use `前 :op1 (temporal-quantity :quant 25 :unit 年)` for 25年前

结构对了；剩下的差别是数值写法（gold `半`、`四`、`三十`，模型 `0.5`、`4`、`30`）和 gold 自己的变体（zh-0027 s9 `后 :quant (四) :unit (天)`，zh-0023 s6 `后 :op1 (have-duration-91 …)`）。

- 例：zh-0026 s18
  - 带笔记：`(consecutive :temporal (s18h / 后 :op1 (s18d / temporal-quantity :quant 0.5 :unit (分钟))) …)`
  - 对照：`(… :temporal (后 :extent (temporal-quantity …)))`
  - gold：`(示意-01 … :temporal (s18x3 / 后 :op1 (s18t / temporal-quantity :quant (s18x4 / 半) :unit (s18x5 / 分钟))) …)`

**25. 遵循（对照同样不写 时 节点，无变化）；gold 5/17 句保留 `时 :op1 P`**

> L208: For `在/当P时Q`, first try `Q :temporal P` directly … Retain 后 or 期间 when the phrase actually denotes an offset or interval.

笔记把模型本来的做法固定了下来。gold 在 zh-0023（3 句）、zh-0026 s22、zh-0027 s13 保留“时”节点，其余 12 句直接挂 :temporal。

- 例：zh-0026 s22
  - 带笔记：`(说-01 :ARG0 … :temporal (s22g / 握手-01 :ARG0 (and …) :aspect performance) …)`
  - 对照：`(说-01 … :temporal (握手-01 …))`
  - gold：`(… :temporal (s22x2 / 时 :op1 (s22x3 / 握手-01 :aspect activity)) :aspect activity)`

**26. 遵循（对照相同）；zh-0024 s18 与 gold 一致，zh-0030 s1 gold 以 `根据-01` 为根**

> L259: Test `据X报告，P` by paraphrasing `X报告P`: when X is the reporter, root at 报告-01 with X ARG0 and P ARG1.

只有两处可查，都靠读图。情态上 gold 对这句的 报道、出 都标 `neutral-affirmative`，模型按笔记（“author affirms the reported acts”）标 `full-affirmative`。

- 例：zh-0030 s1
  - 带笔记：`(s1r / 报道-01 :ARG0 (newspaper :name … "北京" "晚报") :ARG1 (出-04 :ARG0 (网站 …) :ARG1 (故障) :frequency (频) …) :aspect performance)`
  - 对照：`同（报道-01 为根）`
  - gold：`(s1x / 根据-01 :ARG1 (报道-01 :ARG0 (newspaper …) :aspect performance) :ARG0 (出-04 :ARG1 (故障-01) …))`

**27. 笔记相互牵制：因果动词保留为谓词 68/78（gold 8/13），`:cause(-of)` 12/78（gold 4/13）；zh-0033 s1 上 3 轮按 L192、3 轮按 L78**

> L192: `T发生爆炸，致使P、Q` → root 爆炸-01 … and `:cause-of (and P Q)`；L78: … with an overt causal verb, keep that verb；L28: `P，使Q` often gives P `:cause-of Q`

gold 自己两种写法都有（8 句保留因果动词，4 句用 :cause/:cause-of，zh-0033 s1 两者并用）。三条笔记各描述了一种，没有给出可判别的条件，所以同一句在不同轮次得到不同的根。zh-0027 s3“禁止…，导致…加重”6/6 以 `导致-01` 为根，gold 是 `consecutive` 加 `:cause`。

- 例：zh-0033 s1
  - 带笔记：`p1r1：(造成-01 :ARG0 (爆炸-01 …) :ARG1 (and :op1 (死-01 …) :op2 (受伤-01 …)))；p2r1：(爆炸-01 … :cause-of (and …))`
  - 对照：`(造成-01 :ARG0 (爆炸-01 …) …)`
  - gold：`(爆炸-01 :ARG1 (and :op1 (传呼机) :op2 (对讲机) …) … :cause-of (造成-01 :ARG1 (and :op1 (死-01 …) :op2 (受伤-01 …))))`

**28. 半数遵循；gold 0/3（应该）和 1/4（可以）把情态词写成谓词——与测试 gold 相左**

> L133: Keep the overt necessity predicates rather than representing their entire contribution by modal strengths.（另见 L143 `X须VP` normally has stative 须-01、L331 overt stative 可-02）

对照 0/42 把“应该/可以”写成谓词，带笔记 12/18 和 9/24。gold 的做法是不建节点，只把强度降为 partial-/neutral-affirmative。带笔记的图多一层谓词，文档层又多出 `应该-02 :unspecified …` 这样的链，两边都对不上。“需要/需”本来就多写成谓词（24/24 对 20/24，gold 3/4），不受影响。

- 例：zh-0029 s1
  - 带笔记：`(s1x / 应该-02 :ARG0 (and :op1 (出面-01 :ARG0 (机构 …) :ARG1 (调查-01 …)) :op2 (公布-01 …)) :aspect state)；情态：应该-02 :unspecified 出面-01`
  - 对照：`(and :op1 (出面-01 … ) :op2 (公布-01 …))；情态：author :partial-affirmative`
  - gold：`(and :op1 (公布-01 …) :op2 (出面-01 …))；情态：(author :partial-affirmative 出面-01)`

**29. 遵循且方向正确：以 DCT 为父的三元组 228/轮（对照 80，gold 239），:contained 83/轮（对照 318，gold 57）；但按（句,词）近似对齐的精确率只有 10.8%（对照 9.0%）**

> L42: **Choose the main temporal anchor before adding date links.** News commonly starts or resets with `(document-creation-time :before 发布/推出/表示)` directly …；L206/L172: Use `(date :overlap …)` rather than automatically :contained

两栏是“每轮以 DCT 为父的三元组数 / gold 的同类条数（239）”。DCT 锚点的数量几乎与 gold 持平，这是时间分从 13.8 升到 17.7 的来源。但模型仍然每句平均写 6.4 条时间三元组（gold 3.0），其中 909 条/轮是事件间 `:overlap`（gold 228）；带笔记的 `:overlap` 反而比对照（682）多，因为笔记反复示范 `(A :overlap B)` 这种“直接连接”。

- 例：zh-0030 s1
  - 带笔记：`(document-creation-time :before 报道-01) (document-creation-time :depends-on 最近) (最近 :contained 出-04) (报道-01 :overlap 出-04)`
  - 对照：`—`
  - gold：`gold 该句没有时间三元组`

**30. 部分遵循：:depends-on 98.7/轮（对照 165.5，gold 28）；精读 35 句中仍有约 12 句经由 最近/曾/后/截至/date-entity 等节点绕行**

> L43: Don't mediate every transition through 最终、之后、随即 via `:depends-on` …；L42: Don't construct a root scaffold or redundant paths through every time modifier.

“with_notes/control”两栏这里是每轮 :depends-on 的条数对 gold 的 28 条。笔记用了十几行反复说“不要经过每个时间修饰语”，模型减少了但没有停：`曾`、`最近`、`后`、`截至` 这些被 L32/L29/L30 要求写成节点的词，随后又被当成时间图里的节点连进去（zh-0023 s15：`(document-creation-time :before 曾) (曾 :overlap 进入-01)`）。两组笔记在这里互相抵消。

- 例：zh-0024 s4
  - 带笔记：`(document-creation-time :overlap 最近) (表示-01 :contained 最近) … (婉拒-01 :overlap 曾) (邀请-01 :depends-on 回国-01)`
  - 对照：`—`
  - gold：`(document-creation-time :before 表示-01) (表示-01 :after 支持-01) (婉拒-01 :before 邀请) (邀请 :after 回国-01)`

**31. 遵循且正确：非 author 的父节点 131.5/轮（对照 341.3，gold 56）；purpose / have-condition 常量 0（对照 30.4）；近似精确率 49%（对照 34%）**

> L41: … identity definitions, narrated acts, ordinary reported contents and many purposes receive author `full-affirmative` … Avoid automatic `purpose`, `have-condition` or `null-conceiver` intermediary constants；L47/L100/L204

两栏是“父节点为 author 的条数 / 全部条数”。这是情态分从 48.0 升到 58.4 的来源。残留的 130 条/轮链式结构主要是两类：言说者链（外界→会面、政府→设有、individual-person→捐款；同一句在不同轮次时有时无，上例即是）和“情态谓词→unspecified”（应该-02、可以-01、要求-02、难以-00）。gold 对这两类几乎都直接挂 author。

- 例：zh-0035 s24
  - 带笔记：`p1r1：(author :full-affirmative 表示-01) (author :full-affirmative individual-person) (individual-person :full-affirmative 捐款-01)；p2r1：(author :full-affirmative 捐款-01)`
  - 对照：`(author :full-affirmative person) (person :full-affirmative 捐款-01)`
  - gold：`(author :full-affirmative 表示-01) (author :unspecified 捐款-01) (author :full-affirmative 捐款-01)`

**32. 部分遵循：条数减少三分之一，但仍是 gold 的 6 倍；近似精确率 3.8%（对照 1.8%），召回 22%（对照 17%）**

> L44/L45/L220: Keep reference selective … test a proposed coreference triple by removing it: is there an anaphor whose interpretation would be lost? … A repeated bare name … isn't by itself a reason to build a chain

“with_notes/control”两栏是每轮条数对 gold 的 68 条。测试 gold 的共指极稀（15 篇共 68 条，zh-0021、zh-0030 为 0），而笔记一边说“selective”，一边又有多行要求“maintain chains for each returning protagonist”“Follow the repeated city and venue as well as people”（L322、L347）。模型的做法是：重复出现的专名一律连（马云、中国政府、马英九），这正是 L44 说不要的。还有关系类型错误：实体之间用 `:same-event`（zh-0021 s4 `日食 :same-event 日全食`）。

- 例：zh-0024 s4
  - 带笔记：`(s3.individual-person :same-entity individual-person) (s1.government-organization :same-entity government-organization)`
  - 对照：`另有 (s1.表示-01 :same-event 表示-01) 等`
  - gold：`gold 该句没有共指`

**33. 遵循（多数用 neutral-affirmative），但测试 gold 对“可能”8/10 句用 partial-affirmative——与 gold 相左**

> L41: Suspected claims under 怀疑、疑似、可能 often receive author `neutral-affirmative`

带笔记后含“可能”的句子里 partial-* 只出现在 9/60 句次、neutral-* 出现在 38/60；gold 10 句里 8 句有 partial-affirmative、3 句有 neutral-*。全语料看，gold 有 15 个 neutral-negative，模型只有 3/轮；笔记没有改变强度的选择，只减少了数量（中性/部分强度的三元组从 185/轮降到 99/轮，gold 103）。

- 例：zh-0031 s6
  - 带笔记：`(author :full-affirmative government-organization) (government-organization :neutral-affirmative 发生-01)`
  - 对照：`同左，另有 (government-organization :neutral-affirmative 火灾)`
  - gold：`(author :partial-affirmative 发生-01)`

**34. 遵循，但测试 gold 写成一个概念 `工作人员`——笔记与 gold 相左**

> L8: 工作人员 → `人员 :ARG0-of (工作-01 :place … :aspect habitual)`; 负责人 → 人 ARG0 of 负责-01

词条被原样执行（连 `:aspect habitual` 都带上了）。gold 在这里既不拆词也不建事件，于是多出一个事件节点、一条情态三元组和一条时间三元组。

- 例：zh-0026 s18
  - 带笔记：`(示意-01 :ARG0 (s18w / 人员 :ARG0-of (s18r / 工作-01 :aspect habitual)) …)`
  - 对照：`(示意-01 :ARG0 (人员 :mod (工作)) …)`
  - gold：`(示意-01 :ARG0 (s18x2 / 工作人员) …)`

**35. 遵循且正确（gold 可查的 3 句都是 `:mod (前)`）**

> L174: 前 in 前总统 usually modifies 总统, not a separate date.

对照有 8/30 次写成 `:temporal`、`former` 或漏掉，带笔记 30/30。

- 例：zh-0026 s1
  - 带笔记：`have-org-role-92 :ARG2 (country … "中华民国") :ARG3 (s1z / 总统 :mod (s1q / 前))`
  - 对照：`同；另有 4/30 写成 :temporal / former`
  - gold：`have-org-role-91 :ARG2 (中华民国) :ARG3 (s1x7 / 总统 :mod (s1x8 / 前))`

**36. 遵循；gold 3/5 同形（`government-organization :name "政府" :place country`），1/5 是普通名词 `政府 :place country`**

> L51: 中国政府 or 美国铸币局 may name the institution 政府/铸币局 and attach the country separately.

这是词条级笔记迁移成功的例子：对照 0/30，带笔记 30/30，而且模型把它推广到“以色列政府”“匈牙利政府”。但 gold 在 zh-0024 s4 写 `政府 :place country`，在 zh-0033 写 `政府 :mod country` / `government :place country`，所以推广出去的部分并不都对。

- 例：zh-0024 s17
  - 带笔记：`(government-organization :name (name :op1 "政府") :place (country :name (name :op1 "中国")))`
  - 对照：`(政府 :mod (country :name … "中国"))`
  - gold：`(government-organization :name (name :op1 "政府") :place (country :name (name :op1 "中国")))`

**37. 遵循，但测试 gold 是 `company`（且挂 `:place`，模型挂 `:medium`）——笔记与 gold 相左**

> L10: BBC as reporter `company`, Twitter as platform `cultural-artifact`.

同一句笔记里“BBC … company”和“Twitter … cultural-artifact”并列，模型准确取了后一个。gold 两处一处是 company，另一处未见命名实体。

- 例：zh-0027 s7
  - 带笔记：`(表示-01 :ARG0 … :medium (cultural-artifact :name (name :op1 "Twitter")) …)`
  - 对照：`(:medium (computer-program :name … "Twitter"))`
  - gold：`(表示-01 … :place (company :name (name :op1 "twitter")) …)`

**38. 遵循且正确（按类比从 秦代/清代 推到 唐代）**

> L107: For dynastic history use the era as expressed: 秦代 or 清代 can be lexical time nodes

只有 1 处，但 6 轮一致；笔记里没有“唐代”这个词，模型做了正确的类推。

- 例：zh-0022 s8
  - 带笔记：`(达-01 … :temporal (s8t / 唐代) :mod (已) :aspect performance)`
  - 对照：`4/6 轮写 date-entity :era / dynasty`
  - gold：`(… :mod (已) :temporal (s8x10 / 唐代) :aspect state)`

**39. 遵循；gold 同样以 截至 为节点挂日期，但角色写的是 `:ARG0`**

> L30: `截至 :op1 date-entity` for a cutoff

结构、挂接位置（挂在句根 and 上）都与 gold 相同，只差一个看起来是 gold 笔误的角色名。

- 例：zh-0031 s3
  - 带笔记：`(and :temporal (s3t / 截至 :op1 (s3d / date-entity :month 1 :day 15)) …)`
  - 对照：`多数轮次不建 截至 节点`
  - gold：`(and :temporal (s3x15 / 截至 :ARG0 (s3d2 / date-entity :month 1 :day 15)) …)`

**40. 遵循，但测试 gold 是整体 `此后`——笔记与 gold 相左**

> L95: 此后 may be `后 :op1 此`, with 此 resuming a prior event.

笔记写的是“may be”，模型当作“一律”。对照本来与 gold 一致，带笔记后变错，并多出一条 `此` 的共指三元组。

- 例：zh-0021 s9
  - 带笔记：`:temporal (s9h / 后 :op1 (s9p / 此))`
  - 对照：`:temporal (s9t / 此后)`
  - gold：`:temporal (s9x3 / 此后)`

**41. 未稳定遵循：2/6 直接用国家（与 gold 一致），2/6 按 L16 写 `方 :mod country`，2/6 保留 `以方`**

> L91: 以方/以色列方面 resuming Israel as actor can use the country directly.（与 L16 `美方` → 方 `:mod` country 冲突）

这条词条正好出现在测试集里，而且笔记是对的，但笔记里另有一条同类词条（L16）给了相反的模板，模型在两者之间摇摆。

- 例：zh-0033 s8
  - 带笔记：`p1r1：(安装-01 :ARG0 (s8f / 方 :mod (s8i / country :name (s8n3 / name :op1 "以"))) …)`
  - 对照：`(安装-01 :ARG0 (s8a / 以方) …)`
  - gold：`(安装-01 :ARG0 s8c …)（s8c 为前文的 country 以色列）`

**42. 遵循；gold 一处同形（父亲 :possessor），一处用 have-rel-role-91（父母）**

> L6: Keep lexical kin nouns when sufficient (`父亲 :possessor 他们`). For `X的女儿Y`, a classmate … use `have-rel-role-92`

对照 10/12 用 have-rel-role-92，带笔记 11/12 用词汇化亲属名词。gold 同一篇文档里两种都有。

- 例：zh-0027 s8
  - 带笔记：`(拖到-01 :ARG0 (s8f / 父亲 :possessor s8w) …)`
  - 对照：`(person :ARG1-of (have-rel-role-92 :ARG2 s8w :ARG3 (父亲) …))`
  - gold：`(拖到-01 :ARG0 (s8x14 / 父亲 :possessor s8i2) …)`

**43. 遵循，但测试 gold 写整体 `二人`（0/6 是 `人 :quant 2`）——笔记与 gold 相左**

> L1: Use `person` for 他们 and lexical `人 :quant 2` for 二人.

zh-0027 s4 里模型还进一步把 `人 :quant 2` 用 identity-91 等同于 `(and 阿程 阿聪)`（照 L15“他们四人 can identify counted 人 with the plural person”），gold 只有 `二人`。

- 例：zh-0027 s2
  - 带笔记：`(出售-01 :ARG1 (胶囊) :ARG2 (s2p / 人 :quant 2) …)`
  - 对照：`(出售-01 :ARG1 (胶囊) :ARG2 (s2u / person :refer-person 3rd :refer-number dual :quant 2) …)`
  - gold：`(出售-01 :ARG1 (s2x8 / 胶囊) :ARG2 (s2x22 / 二人))`

**44. 遵循；拆分与 gold 一致，但 gold 的角色是 `:mod`（可查的 1 句）**

> L16: Look through 的 and adjacent nouns for the relation they express: `英国人` → 人 `:place` country

对照不拆（`美国人`、`中国人`），带笔记 11/12 拆成 `人 :place country`。节点对了，边的标签仍与 gold 不同。

- 例：zh-0036 s3
  - 带笔记：`(比-01 :ARG1 (s3p / 人 :place (s3c / country :name (s3n / name :op1 "美国"))) …)`
  - 对照：`(s3u / 美国人 :refer-number plural)`
  - gold：`(s3x8 / 人 :refer-number non-singular :mod (s3c / country :name (s3n / name :op1 "美国")))`

**45. 照字面套用到不该用的地方：笔记出自一篇游戏说明，这里是评论文里的普通名词，gold 是 `关键词`**

> L18: 检查关键词 retains 检查-01 ARG1 `词 :mod 关键`；L358: In a keyword system use 系统 :part (词 :mod 关键)

过度套用最干净的例子：触发条件只是“出现了这个词”，6 轮全部照做，对照 6 轮全部与 gold 一致。

- 例：zh-0029 s15
  - 带笔记：`(放到-01 :ARG1 (s15w / 词 :mod (s15j / 关键) :part-of (文字 :mod (这样) :quant 1 :unit (组))) …)`
  - 对照：`(放到-01 :ARG1 (s15g / 关键词 :part-of (文字 …)) …)`
  - gold：`(放到-01 … :ARG1 (s15x4 / 关键词 :ARG1-of (include-91 :ARG2 (文字 :quant 1 :mod (这样) :unit (组)))) …)`

### 照字面套用到不该用的地方，以及与测试 gold 相左的笔记

(i) 过度套用（笔记被执行，但触发范围比它该管的大）：

- 18 号 `Preserve an overt head whose content is specified … can be identified with their content`：重组令、登月的壮举、安抚投资者的举动 都被写成 identity-91；gold 没有 identity-91 的句子里，带笔记有 15% 的句次多出一个（对照 2%）。
- 45 号 `检查关键词 retains 检查-01 ARG1 词 :mod 关键`：评论文里的“关键词”6/6 被拆开。
- 12 号 `Keep referential event nouns bare`：推到“会面”（48/78 光杆，gold 12/13 是 会面-01）和“比赛”。
- 10 号 `Preserve overt focus … often take :mod`：已/已经/曾/也 几乎一律成节点，gold 只有不到一半。
- 9 号 `P，但Q normally but-91`：评论类文档里 gold 的 10 句 contrast-91 全被写成 but-91。
- 11 号 `decide :quote by attribution`：连 gold 有 :quote 的间接引语也去掉了（0/18）。
- 40、43 号 `此后 may be 后 :op1 此`、`lexical 人 :quant 2 for 二人`：“may be / can”被当成“一律”。
- 19 号 `X等人 … admits include-91`：18/18，gold 只有 1/3；并且挤占了本来正确的 `:example`（8/48）。

(ii) 与测试 gold 相左的笔记（照做反而丢分）：

- 4 号 `Keep current -92 names … even where older graphs spell them -91`（gold 29 个 -91 对 8 个 -92）
- 13 号 `In a press history normally retain printed 《 … 》 in a newspaper name`（gold 0/5 保留）
- 15 号 `Keep Chinese magnitudes … have-quant-91 :ARG2 (x / 1760万) :unit 人`（gold 4/5 写阿拉伯数字，have-quant-91 为 0）
- 20 号 `binary 是否P (truth-value :polarity-of P)`（gold 0/5）
- 28 号 `Keep the overt necessity predicates rather than representing their entire contribution by modal strengths`（应该：gold 0/3）
- 33 号 `Suspected claims under 怀疑、疑似、可能 often receive author neutral-affirmative`（gold 8/10 句用 partial-affirmative）
- 34 号 `工作人员 → 人员 :ARG0-of (工作-01 …)`、37 号 `Twitter as platform cultural-artifact`、40 号 `此后`、43 号 `二人`
- 3 号 `normalize an explicitly post-noon 1点32分 to h13m32`（gold 写 `h4m56`，不换算）
- 16 号里的 `process`：笔记把“内嵌的、拟议的”事件说成 process，gold 在这些位置只有 5/103 是 process

另外有三组笔记自己互相矛盾，导致同一句在不同轮次写法不同：钟点 `h22m33`（L346）对 `00h15m`（L248）；《》保留（L11）对省略（L178、L291）；`以方` 直接用国家（L91）对 `美方 → 方 :mod country`（L16）；因果动词保留（L78）对 `:cause-of`（L192、L28）。

未列入表格、只看了一两处的词条：`世界自然保护联盟（IUCN）`（L82“parenthetical … can extend the name”）带笔记 6/6 把 IUCN 并进同一个 name，gold 同（还带括号）；`有媒体关注`（L61）根是 关注-01，12/12（对照同），但 11/12 多写了 `:quant (有)`，gold 没有；`事发时`（L205）3/6 写成 `事发-01 :ARG0 implicit-argument`，gold 是光杆 `事发`。


## 第二部分：有了笔记以后还错在哪里

### 方法与总量

两种办法并用。(1) 全量自动对比：p1r1 的 236 句与 gold 按“同句、同词（去掉词义号）”对齐节点和边，再看 p2r1 是否重复同一处差别（`resid.py`）。(2) 精读 35 句（12 篇文档各取 2–3 句，7–26 词，随机种子固定，`sample.py`），把 gold、p1r1 的句图和文档层三元组逐项对照，并看 p2r1 是否一致。

自动对比（p1r1；括号内是对照 p1r1）：

- 节点：gold 4785 个，对上 3740 个，78%（对照 71%）；模型另多出约 1140 个 gold 没有的节点。
- 边：gold 5612 条。两端节点都对上且方向一致的 3106 条（55%），标签也相同的 2664 条（47.5%；对照 39.8%）。丢失的原因：一端节点不存在 1385 条（25%）；两端都在但没有连在一起 581 条（10%）；方向反了 94 条（2%）；连上了但标签不同 442 条（8%，其中核心论元 103、外围角色 339）。
- 体貌：两边都标了的 717 个谓词里 234 个不同（33%）；另有 201 个是模型标了、gold 没标，45 个相反。
- 词义：两边都有词义号的 852 个谓词里 55 个不同（6.5%，含 have-org-role-91/92）。
- 文档层（按 句+词 近似对齐）：情态 P 49% / R 64%；时间 P 10.8% / R 22.6%；共指 P 3.8% / R 22%。
- 稳定性：p1r1 的各类差别有 76%–94% 在 p2r1 原样出现（节点缺失 699/764，体貌 178/234，外围标签 272/339，核心论元标签 78/103）。所以残余错误大部分是系统性的，不是采样噪声。

精读 35 句时各类差别涉及的句数（手工计数，一句可计入多类）：

| 类别 | 句数 / 35 | 有没有笔记管 | 规则能不能修 |
|---|---|---|---|
| 时间关系（锚点、多余的链、gold 无而模型有） | 30 | 有，十几行；只执行了一半 | 数量和锚点能靠规则修；事件间的先后要读懂文本 |
| 共指多连 | 26（gold 只有 7 句有共指） | 有，但笔记自己既说“少连”又说“每个人物都连” | 能：只连代词和指示语 |
| 体貌 | 约 24 | 有（L35/36/58/74），基本无效 | 部分能（内嵌事件别默认 process）；其余要看 gold 的习惯 |
| 外围角色标签与挂接（:mod / :quant / :manner / :place / :frequency） | 约 20 | 零散词条，无通则 | 部分能（列表式的对应），gold 自身不一致 |
| 抽象谓词结构、连接词与根的选择 | 18 | 有，多而互相冲突 | 一部分是笔记造成的，删笔记即可；其余要读懂句子 |
| 命名实体类型、名字范围、实体概念 | 14 | 有，都是练习文档里的专名 | 类型表能修一部分 |
| 情态依存（言说者链、情态谓词 → unspecified） | 13 | 有，已大幅改善 | 能：一律挂 author 即可接近 gold |
| 事件多切或少切 | 9 | 无通则 | 要读懂句子 |
| 核心论元 | 8 | 零散 | 多数要查框架并读懂句子 |
| 极性、疑问、情态强度 | 8 | 有（是否、可能），与 gold 相左 | 能，但要按测试 gold 的写法改 |
| 词义 | 4 | L22，无效 | 靠查表 |
| gold 本身可疑或不一致 | 9 | — | — |

### 各类的例子

**1. 时间关系：锚点和数量。** 模型每句平均 6.4 条时间三元组，gold 3.0 条；gold 的典型写法是每句一条 `(document-creation-time :before 主事件)` 加一两条事件间关系。残余错误有三种。

- 用前一句的事件当锚点，而不是 DCT（35 句里 8 句，两轮都如此）。zh-0021 s10：模型 `(s9 斜贯-00 :contained 覆盖-01)`，gold `(document-creation-time :before 覆盖-01)`。zh-0026 s8：模型 `(s7 访问-01 :depends-on 当时) (当时 :contained 预测-01)`，gold `(document-creation-time :before 预测-01)`。笔记 L42、L206 说了“reset to DCT”，但 L43、L190 又说“Within a scene, link nearby salient acts directly”，模型在叙事性文档里选了后者。
- 经由时间词节点绕行（约 12 句）。zh-0023 s15：模型 `(document-creation-time :before 曾) (曾 :overlap 进入-01)`；zh-0031 s3：`(document-creation-time :before date-entity) (date-entity :overlap 截至) (截至 :contained 造成-01)`，gold 只有 `(死亡-01 :contained 造成-02) (受损-01 :contained 造成-02) (造成-02 :after 迫使-01)`。笔记明确禁止（L42“Don't … redundant paths through every time modifier”），没有被遵守。
- 给抽象谓词也排时间（约 7 句）。zh-0035 s21：`(identity-91 :overlap have-org-role-92) (identity-91 :before have-org-role-92)`——同一对节点同时 overlap 和 before；gold 只有 `(document-creation-time :before 是-01)`。这一类没有笔记管，是 18、17 号笔记多造出来的节点带来的副作用。

规则能修数量和锚点（“每句先写一条 DCT 关系；时间词、identity-91、have-*-9x 不进时间图”）；事件间的 before/after（gold `(表示-01 :after 支持-01)` 这种）要读懂文本，而且 gold 自己的方向用法也不统一（zh-0024 s4 的 `:after` 表示“支持在表示之后”）。

**2. 共指：仍然是 gold 的 6 倍。** 35 句里模型 26 句有共指，gold 7 句。模型的三元组几乎都是“重复的专名相连”。

- zh-0024 s4：模型 `(s3 individual-person :same-entity individual-person) (s1 government-organization :same-entity government-organization)`（马云、中国政府各连一次），gold 无。
- zh-0021 s4：模型 `(s1 日食 :same-event 日全食) (s1 日偏食 :same-event 日偏食)`——两端是实体，却用了 `:same-event`，两轮相同；gold 无。
- 反过来 gold 有而模型没有的：zh-0031 s3 gold `(野火 :same-event s2 火灾)`，模型方向相反地写了 `(s2 火灾 :same-event 野火)`（这条按无向对齐算对上）；zh-0029 s7 gold `(s6 其 :same-event 举)`，模型也有。也就是说真正的指代模型大多找到了，问题是另外加了五倍的专名链。

笔记 L44 的话是对的（“A repeated bare name … isn't by itself a reason to build a chain”），但 L322、L347、L348 又要求“maintain chains for each returning protagonist … Follow the repeated city and venue as well as people”。一条简单规则（只为代词、指示语、零形式建共指）就能把精确率提高几倍。

**3. 体貌。** 三分之一的谓词体貌与 gold 不同，带笔记只比对照好 8 个百分点。主要的错法：

- 内嵌、未实现的事件标 `process`：zh-0026 s29 `看看-01 :aspect process`、`来-01 :aspect process`，gold 是 activity；zh-0035 s24 `捐款-01 :aspect process`，gold state；zh-0027 s3 `销售-01 :aspect process`、`加重-01 :aspect process`，gold endeavor、state。
- 状态与完成相混：zh-0023 s8 `达-01 :aspect state`，gold performance；zh-0024 s19 `强调`（模型 performance，gold state）。
- 惯常：gold 用 habitual 的 43 处模型只对上少数（zh-0024 s17 `进行-01`、`改革-01` gold habitual，模型 activity；zh-0033 s6 `继续-01` gold habitual，模型 process）。

笔记 L35、L36、L58、L74 都在讲体貌，但都是“某种文体里某个动词可以是什么”，而且反复出现“can be process”。能用规则修的只有一条：“内嵌不等于 process”（L58 末尾其实写了“Embedded does not mean `process`”，没起作用）。其余的要么靠对 gold 习惯的大量例子，要么 gold 本身就不稳（zh-0029 s1 把“出面、调查、公布”都标 state）。

**4. 外围角色的标签与挂接。** 节点都对，边的名字不同，是数量最大的一类小错（自动统计 339 条标签不同、283 条挂在别处）。

- zh-0021 s10：模型 `:mod (完全)`，gold `:manner (完全)`；模型另加 `:mod (其中) :mod (也)`。
- zh-0026 s8：模型 `:mod (再次)`，gold `:frequency (再次)`。zh-0021 s4：模型 `北美洲 :quant (绝大部分)`，gold `北美洲 :mod (部分)`。
- zh-0022 s3：模型 `产地 :possessor (物种)`、`海域 :place (and …)`，gold `产地 :source-of (物种)`、`海域 :mod (and …)`。
- zh-0033 s13：模型把“一年内”挂成 `停止-01 :temporal (内 :op1 (temporal-quantity …))`（照 L29“`内 :op1 (时间 …)`”），gold 是 `:duration (temporal-quantity …)`。

没有通则性的笔记（只有针对个别词的）。一张“副词 → 角色”的对应表能修一部分；但 gold 在 `:mod`、`:manner`、`:degree`、`:quant` 之间自己就不一致，上限有限。

**5. 抽象谓词结构、连接词与根。** 这类里有一半是笔记带来的新错。

- 多出来的 identity-91、have-degree-91、include-91（见 18 号）。zh-0023 s8：模型 `轨道 … :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最) :aspect state)`（照 L34），gold `记录 :mod (最高)`。全语料 have-degree-91 模型 12.3 个/轮，gold 4 个。
- 情态词写成谓词（28 号）：zh-0036 s9 `可以-01 :ARG0 (consecutive …)`，gold 只在 缓-01 上写中性强度；zh-0024 s5 `需-01 :ARG1 (观察-01 …)`，gold `观察-01 … :temporal (还 :mod (需))`。
- 并列还是从属、谁是根：zh-0033 s13 模型以 `通过-01` 为根、`决议-01` 带 `要求-02`，gold 以 `要求-01` 为根、`通过-01` 放进 `:temporal (前 :op1 …)`；zh-0027 s7 模型把后半句也放进 `表示-01` 的内容，gold 是 `and(表示-01, 冷淡-01)`；zh-0026 s29 模型 `话别-01 :manner (握手-01)`，gold 把二者并列。
- 连接词：`consecutive` 对 `and`（zh-0026 s29、zh-0023 s14 各反一次）、but-91 对 contrast-91（9 号）、`multi-sentence`（zh-0036 s15，gold 是一个 identity-91）。

前两种删掉或收窄相应笔记就能修。后两种取决于对句子的理解，而且 gold 在同类句子上也有两种写法（zh-0030 s1 gold 以 `根据-01` 为根，zh-0024 s18 gold 以 `透露-01` 为根）。

**6. 命名实体与实体概念。**

- 类型：zh-0021 s10 尼亚加拉瀑布 模型 `geographic-entity`，gold `river`；zh-0026 s10 习马二会 模型 `event`，gold `conference`；zh-0031 s1 加利福尼亚州 模型 `state`，gold `region`；zh-0022 s2 模型 `world-region :name "印太"`，gold `ocean :name "印太"`。
- 命名还是词汇：zh-0022 s2 模型 `taxon :name "太平洋" "玳瑁"`，gold `玳瑁 :mod (ocean :name "太平洋")`；zh-0035 s17 模型 `military :name "国民警卫队"`，gold `警卫队 :mod (国民)`；zh-0021 s4 模型 `continent :name "大洋洲"`，gold 词汇 `大洋洲`；zh-0023 s8 则相反，gold 把“双子星11号”写成一个词汇概念。
- 名字范围：zh-0031 s5 模型把“美国”并进机构名（照 L108“A formal string … can be one multiword government-organization name”），gold 写 `:place (country "美国")`；zh-0033 s13 模型 `local-region :name "约旦" "河" "西岸"`，gold `西岸 :part-of (river "约旦" "河")`。

笔记里的类型都是练习文档的专名（世界中央厨房、戴立克、TARDIS），迁移不过来。一张按类给出的类型表能修一部分；“命名还是词汇”在 gold 里没有一致的界线。

**7. 情态依存。** 已经是改善最大的部分，残留两种：

- 言说者链时有时无：zh-0026 s8 模型 `(author :full-affirmative 外界) (外界 :partial-affirmative 会面-01)`，gold `(author :partial-affirmative 会面-01)`；zh-0033 s10 模型 `(government-organization :full-negative 设有-01)`，gold `(author :full-affirmative 设有-01)`；zh-0035 s24 p1r1 有链、p2r1 没有。笔记 L47、L100、L204 要求“先由 author 判断”，模型在“表示、预测、否认、警告”后面仍有约一半的轮次建链。
- 情态谓词之下一律 `unspecified`：zh-0029 s1 `(应该-02 :unspecified 出面-01)`，gold `(author :partial-affirmative 出面-01)`；zh-0033 s13 `(要求-02 :unspecified 停止-01)`，gold `(author :full-affirmative 停止-01)`。这是笔记 L40、L144、L216 教的“local modal chains”（来自游戏规则类练习文档），用到了新闻和评论上。全语料 `unspecified` 模型 77 条/轮，gold 14 条。

规则可修：在这批 gold 上“全部挂 author，强度按 可能/应该/否定 调整”就很接近。

**8. 事件多切或少切。** zh-0021 s6 模型为“发生在 2023 年的”建 `发生-01`，gold 直接 `event … :temporal (date-entity :year 2023)`；zh-0023 s8 模型为“飞行高度”建 `飞行-01 :ARG0 s8v`，gold `高度 :mod (飞行)`；zh-0024 s4 模型为“据报”建 `报-01`，gold 不建；zh-0026 s29 模型有 `希望-01`，gold 省掉（gold 的省略本身可疑）。相反 gold 有而模型没有的：zh-0024 s5 的 `能-01`、zh-0030 s9 的 `能-01`。没有笔记管“轻动词、名词化要不要成事件”的通则（L20 只列了几个词）。需要逐句判断。

**9. 核心论元。** zh-0026 s10 模型 `传言-01 :ARG2 (外界)`，gold `:ARG0 (外界)`；zh-0031 s3 模型 `受损-01 :ARG0 (建筑物)`，gold `:ARG1`；zh-0031 s5 模型 `警告-01 :ARG2 (出现-01 …)`，gold `:ARG1`；zh-0033 s1 模型 `爆炸-01 :ARG0 (and 传呼机 对讲机)`，gold `:ARG1`；zh-0035 s17 模型 `提供-01`、支持的对象放在 `支持-01 :ARG1`，gold `提供-02 … :ARG2 (and 典礼 认证-01)`。另外，-00 谓词模型用 `:actor / :theme`（zh-0033 s10 `撇清-00 :actor … :theme (关系)`），gold 用 `:ARG0 / :ARG1`——这一点是规则可修的。其余的要查框架文件并判断是受事还是施事（非宾格动词是主要来源）。

**10. 极性、疑问、强度。** zh-0029 s7 gold 把“搞不明白…到底是什么？”写成 `明白-01 :mode interrogative :polarity umr-unknown`，模型写 `搞-02 :polarity - :ARG1 (identity-91 … :ARG2 (umr-unknown) :mode interrogative)`；zh-0023 s15“没能返回”模型 `返回-01 :polarity -`，gold `:mod (没能)`（情态里再标 full-negative）；zh-0030 s1 gold 对“据…报道”的内容标 neutral-affirmative，模型 full-affirmative。笔记管到了（是否、可能、据传），但给的写法与测试 gold 不同（20、33 号）。

**11. gold 本身的问题（35 句里约 9 句）。** zh-0033 s10“匈牙利政府…否认该公司设有厂房”gold 把 `否认-01` 的 ARG0 写成“公司”，模型写“政府”（模型对）；zh-0023 s15 gold 漏了“进入太空”；zh-0026 s29 gold 漏了“希望”；zh-0027 s12 gold 以 `只能` 为根、`购买-01` 作它的 ARG0；zh-0035 s21 gold 的 identity-91 有两个 :ARG2；zh-0023 s8 gold `公里 :quant 1374`；zh-0029 s1 gold 把三个动作都标 `state`。再加上第一部分看到的不一致（-91/-92、person/individual-person、but-91/contrast-91、时 节点、政府 的三种写法），说明相当一部分“残余错误”在任何笔记下都消不掉。

## 小结

1. 被稳定遵循的是“把写法 A 换成写法 B”的全局约定和整齐的模板：individual-person（672/672，对照 3/698）、but-91（150/162）、identity-91、量词 :unit、have-condition-91、以 author 和 DCT 为默认父节点。这些大多与测试 gold 一致，是分数提高的来源。
2. 词条也照做（工作人员、此后、二人、关键词、Twitter、中国政府 都是 6/6 或接近），但 364 行里只有约 8% 的行在测试文本中有 3 字以上的触发串；触发到的 12 个词条里只有 3 个与 gold 完全一致，5 个与 gold 相左。
3. 45 条里 gold 完全支持的 10 条，gold 不一致或只支持一半的 21 条，与测试 gold 相左的 14 条（-92、《》、万/亿、truth-value、情态词作谓词、可能=neutral、process 等）。
4. 过度套用很常见：“often / may / can”被当成“一律”（已/曾/也 → :mod，此后 → 后 :op1 此，会面 → 光杆名词，内容名词 → identity-91，:quote 连 gold 有的也去掉）。
5. 没被遵循的是否定式、要克制的笔记：不要经时间词绕行、不要给重复专名建共指、内嵌不等于 process。数量降了三到四成，但时间三元组仍是 gold 的 2 倍、共指是 6 倍。
6. 笔记内部有矛盾（钟点格式、《》、以方、因果动词、共指“少连”对“每个人物都连”），同一句在不同轮次因此写法不同。
7. 有了笔记仍然错的，按影响排：时间关系（近似精确率 11%）、共指多连（4%）、体貌（33% 不同）、外围角色标签和挂接（gold 边的 18%）、节点缺失造成的丢边（25%）、根与连接词的选择、实体类型。
8. 其中靠规则能修的：时间锚点和数量、共指只连指代语、情态全挂 author、-00 谓词用 ARG 角色、删掉或收窄与 gold 相左的那 14 条。要读懂文本才能修的：事件先后、根与从属、事件切分、核心论元。
9. 精读的 35 句里约 9 句 gold 自己有错或不一致，这部分是任何笔记都拿不到的分。
10. 没能核对的：-01 是否“编造”（没有重查 PropBank）；对齐（alignment）一栏没有看；文档层的精确率/召回率是按“句号+词”近似对齐算的，不是 AnCast 的数；(a)–(e) 的行数是估计；26、38–41、45 等词条每条只有 1–2 处出现，结论只代表这几处。
