# 笔记遵循度与残余错误：Claude Sonnet 5.5（反思模型 Claude Opus 5.5），full-sonnet

材料：笔记 `reflection2/diff-n527/r3-git/notes.md`（363 行）；带笔记的输出 `runs/n-diff-n527-r3-git/`，对照 `runs/r0-spec-pb-search/`，各 6 个 run × 15 篇中文测试文档（236 句）；gold 为 `materials/full/data/gold/zh-00NN.umr`。全部是只读分析，没有调用模型。统计脚本在本目录（`lib.py`、`occ.py`、`items_*.py`、`resid.py`、`misc.py`、`lookups.py`、`strata.py`）。

读表前要知道的三件事：

- 90 个带笔记的输出和 90 个对照输出都完整（`problem` 全为空）。带笔记的输出里有 3 篇共 11 句的图在生成时无法解析（p3r2 zh-0023 占 8 句，原因是概念里带空格，如 `(s3z / 载人 航天)`；p1r2 zh-0027 2 句、zh-0031 1 句），对照有 2 句。这些句子在文件里是占位图：在“禁止写 X”类条目里算没有违反，在“应写成 Y”类条目里算没有遵循。
- 测试文档的体裁和练习文档不同：练习是剧情梗概、游戏、传记、新闻；测试是科普百科（zh-0021/22/23）、时政百科（zh-0026、zh-0035）、新闻（zh-0024/27/31/32/33/34）和网络评论、产品介绍（zh-0028/29/30/36）。
- 测试 gold 自身不统一（同一个词在不同文档甚至同一文档里有两三种写法），所以“gold 是否同意”一栏里“不一致”很多。这一栏按出现处逐个数，不是我的主观判断。

## 第一部分：遵循度

### 笔记的构成

逐行读后按主要内容归类（一行常含多条，归类是估计）：

| 类 | 内容 | 行数 |
|---|---|---|
| a | 格式和合式规则 | 13 |
| b | 全语料的惯例和标签偏好 | 73 |
| c | 抽象谓词和构式的结构模板 | 104 |
| d | 篇章层默认（modal、temporal、coref） | 33 |
| e | 记录下来的词汇个案（义项、实体类型、某个词或短语的模板） | 140 |

e 类触发词在测试集里的出现率（字符串粗查）：135 行能抽出触发词，其中 58 行（43%）至少有一个触发词出现在测试文档里；只算两个字以上的触发词是 43 行（32%）。按单个触发词算，635 个里出现 109 个（17%）。也就是说，笔记里篇幅最大的一类，在测试集上大部分没有机会起作用。

### 计数方法

每条先用脚本在 `Words:` 里找触发词，得到“出现处”（句子数）；再对 6 个 run 的输出、6 个对照输出和 gold 用同一个正则或 penman 判断“是否写成笔记说的样子”。n/N 的 N 一般是 出现处 × 6。判断是句子级的（句内出现该结构即算），所以一句里有两个触发词时会略微高估。第 13、28–31 条的口径不同，表里写明了。


| 编号 | 类 | 笔记原文（节选） | 出现处 | 带笔记 n/N | 对照 n/N | gold 是否同意 | 结论 |
|---|---|---|---|---|---|---|---|
| 1 | a | Never write `:modal-strength` inside a graph. | 236 sentences x 6 runs (sentences free of it) | 1416/1416 | 1217/1416 | 不一致 | 遵循且正确 |
| 2 | a | Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, … `:time… | 236 sentences x 6 runs (free of :poss/:domain/:location/… ; :cause counted separately) | 1416/1416 | 1320/1416 | 不一致 | 遵循且正确（`:cause` 一项除外） |
| 3 | a | Never write these concepts: `cause-01`, …, `after`, `most`, `date-interval`, `more-than`, `r… | 236 sentences x 6 runs (free of all listed concepts) | 1416/1416 | 1228/1416 | 是 | 遵循且正确 |
| 4 | a | Every concept is a node with its own variable … Bare values are allowed only for digit numbe… | 236 sentences x 6 runs (free of bare word values) | 1412/1416 | 786/1416 | 是 | 遵循且正确 |
| 5 | a | Never relate a node to itself in `:coref` … the two variables must differ and come from diff… | 1447 coref triples with notes, 1690 without (6 runs) | 1438/1447 | 1630/1690 | 不一致 | 遵循；gold 自己有句内 coref |
| 6 | b | A named person is ALWAYS `individual-person`, never `person`. | named person nodes: 668 with notes / 665 control (6 runs) | 668/668 | 0/665 | 不一致 | 遵循且正确 |
| 7 | b | The middle dot is its own op: 亚莉安娜 · 格兰德 → `"亚莉安娜" "·" "格兰德"`. | 10 sentences with a name containing · | 58/60 | 22/60 | 是 | 遵循且正确 |
| 8 | b | Write these as `:mod (word)` on the event: 也, 亦, 已/已经, 曾, 均, 都, 仍/仍然, 又, 还, 才, 就, 便, 却, 则 … | 92 sentences containing one of 15 adverbs | 486/552 | 20/552 | 不一致 | 遵循；gold 只有一半这样写 |
| 9 | b | Quantities and classifiers: put `:quant` and `:unit` on the counted noun … 一名 男子 → `(名)` | 50 sentences with numeral + classifier | 246/300 | 0/300 | 是 | 遵循且正确 |
| 10 | b | 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`. | 6 sentences with the token 最 | 32/36 | 2/36 | 不一致 | 遵循；gold 不一致 |
| 11 | b | X 后 → `:temporal (后 :op1 X)` | 27 sentences with 后/之后 | 132/162 | 6/162 | 是 | 遵循且正确 |
| 12 | b | Senses: call `propbank_lookup` for every predicate before you write it. Never guess `-00`. | 5422 sense-numbered predicates with notes, 5011 control (6 runs): share whose lemma was looked up | 4369/5422 | 3257/5011 | 不一致 | 部分遵循 |
| 13 | b | Aspect: an event that is only attempted, planned, believed or predicted … → `process`, not p… | 438 aligned events labelled process with notes (6 runs); share where gold also has process | 39/438 | – | 否 | 过度应用，对测试 gold 是错的 |
| 14 | b | 在 X 上/中/下/内 → `:place (上/中/下/内 :op1 X)` | 49 sentences with 上/中/内/下 | 92/294 | 0/294 | 不一致 | 部分遵循；gold 多数不这样写 |
| 15 | b | Agent compounds in 者/人/员 are split … in stories and plot summaries. … In news, the gold kept… | 12 sentences with a …者 token (news / wiki / opinion) | 4/72 | 0/72 | 是 | 按体裁条件正确地没有应用 |
| 16 | c | X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)` / 但 opening a sentence → `(but-91 :… | 24 sentences with 但/但是/然而 | 137/144 | 10/144 | 不一致 | 遵循；gold 不一致 |
| 17 | c | 若/如果 X，Y → `(have-condition-91 :ARG1 Y :ARG2 X)` at the top. | 3 sentences with 如果 | 18/18 | 10/18 | 是 | 遵循且正确 |
| 18 | c | In news, 因/因为/由于 X ，Y … → `(Y … :cause X)` … In wiki articles (not news), 因为/由于/因而 X → `(hav… | 12 sentences with 因为/由于/因 (count = :cause written) | 19/72 | 32/72 | 否 | 笔记对测试 gold 是错的 |
| 19 | c | X ，所以/因此 Y … → `(Y … :ARG1-of (have-reason-91 :ARG2 X))` / 故/因而/于是 → `have-reason-91` | 7 sentences with 因此/所以/于是 | 29/42 | 0/42 | 否 | 遵循但对测试 gold 是错的 |
| 20 | c | Organization roles and office titles: `have-org-role-91` written as `:ARG1-of` on the holder… | 18 sentences with 总书记/总统/主席/主任/首相/市长/总理/部长/… | 77/108 | 1/108 | 不一致 | 遵循；gold 不一致 |
| 21 | c | Narrated sequences → `consecutive`. In plot summaries, news narratives and biographies, succ… | 24 gold sentences with consecutive (does the output also have it?) | 46/144 | 0/144 | 不一致 | 数量上遵循，位置多数不对 |
| 22 | c | Drop the light verb 进行 … and make the noun the predicate / 进行 + event noun anywhere → the no… | 10 sentences with 进行 | 40/60 | 25/60 | 否 | 多数遵循，对测试 gold 是错的 |
| 23 | c | 是否 V (an embedded yes/no question) → `(truth-value :polarity-of V)`, never `:polarity umr-un… | 5 sentences with 是否 | 29/30 | 0/30 | 否 | 遵循，与测试 gold 矛盾 |
| 24 | c | Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written; 首次 V → `(V :… | 8 sentences with 首次/第一次/第一 次 | 46/48 | 33/48 | 不一致 | 遵循；gold 写法不一 |
| 25 | c | X 是 指 Y → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指-01 node. | 3 sentences with 是 指 | 18/18 | 0/18 | 不一致 | 遵循；gold 2/3 一致 |
| 26 | d | Reported speech: write no `:quote` … Every content event of 称/声称/表示/表明/宣布/写道 is `(author :fu… | 50 sentences with a reporting verb (count = only author as conceiver) | 275/300 | 111/300 | 不一致 | 遵循；gold 约 3/4 一致 |
| 27 | d | 能/可以/可 + V … and 可能 + V → `(author :neutral-affirmative V)` … Write no possible-01 node, and… | 24 sentences with 能/可以/可能/可/能够 (count = no modal-verb node) | 115/144 | 122/144 | 否 | 遵循；与测试 gold 的多数写法不符 |
| 28 | d | A past event → `(document-creation-time :before X)`. Never write `(document-creation-time :a… | all temporal triples; count = number of DCT :after triples in 6 runs | 38 条 | 226 条 | 否 | 大体遵循；规则本身对将来事件是错的 |
| 29 | d | In all news text … do not chain sentences with `:after`. Anchor each sentence's main event a… | cross-sentence temporal triples in 6 runs | 12 条 | 384 条 | 是 | 遵循且正确 |
| 30 | d | In wiki and news descriptions of an object, a custom or a current fact … the gold anchors th… | 130 present-reference :overlap triples with notes (zh-0021/22/23/28); count = gold has present-reference :overlap for the same event | 0/130 | 0/0 | 否 | 遵循，与测试 gold 矛盾 |
| 31 | d | Coref: Link each later mention of the same person, group, place, game, show or episode to it… | gold coref links that can be token-aligned: 41 x 6 runs = 246 (count = found as link or in the same chain) | 98/246 | – | 不一致 | 遵循；gold 稀疏，只能核对一部分 |
| 32 | e | 关键词 → `(词 :mod (关键))` | 1 sentence | 5/6 | 0/6 | 否 | 遵循但对测试 gold 是错的 |
| 33 | e | 中国 政府 → `(government-organization :name (name :op1 "政府") :mod (country :name (name :op1 "中国"… | 7 sentences with 中国/以色列/匈牙利 政府 | 38/42 | 4/42 | 不一致 | 遵循；gold 不一致，笔记自相矛盾 |
| 34 | e | 导致 keeps its own predicate: X 导致 Y → `(导致-01 :ARG1 X :ARG2 Y)` | 7 sentences with 导致; 43 导致 nodes with notes (count = roles ARG1/ARG2 as the note says) | 18/43 | 0/38 | 否 | 部分遵循，遵循的部分是错的 |
| 35 | e | 二人 / 两人 → `(人 :quant 2)`, never `person`. | 6 sentences | 27/36 | 1/36 | 否 | 遵循但对测试 gold 是错的 |
| 36 | e | Twitter → `cultural-artifact` | 2 sentences | 12/12 | 0/12 | 否 | 遵循但对测试 gold 是错的 |
| 37 | e | 台湾, 中国 大陆, 加东 and 加西 → `country-region`, never country or a bare noun. | 12 sentences with 台湾 (+7 with 中国 大陆: 36/42, gold 1/7) | 39/72 | 1/72 | 不一致 | 部分遵循；gold 不一致 |
| 38 | e | 超过 N → `(超过-01 :ARG1 N)`, not 逾-01 | 4 sentences | 20/24 | 3/24 | 否 | 遵循；gold 写法不同 |
| 39 | e | 约/左右 N → `(左右 :op1 …)`. | 4 sentences with 约 or 左右 | 18/24 | 0/24 | 否 | 过度字面的遵循，错误 |
| 40 | e | 提供-02 (ARG2 receiver, ARG3 thing given) / 提供 庇护/帮助 (an event) → 提供-02 | 4 sentences with 提供 | 2/24 | 0/24 | 不一致 | 没有遵循 |
| 41 | e | Languages are named entities: 普通话, 粤语, 韩语, 中文 → `(language :name (name :op1 "普通话"))` … Never… | 2 sentences with 英语 | 1/12 | 0/12 | 否 | 没有遵循（触发词不在笔记的列举里） |
| 42 | e | 让-02 (ARG0 the causer or enabler, ARG1 the person, ARG2 the action) | 4 sentences with 让 | 18/24 | 1/24 | 否 | 遵循；gold 不这样写 |

### 逐条说明和例子

**1（a）遵循且正确。** 图内 `:modal-strength` 从对照的 199/1416 句降到 0。测试 gold 只有 zh-0036 一篇（15 句）在图内写了它，其余 14 篇都不写，所以这条对测试集是对的。

- 笔记：Never write `:modal-strength` inside a graph.
- 例：zh-0027 第 15 句
  - 带笔记：`(s15d / 代购-01 … :aspect habitual)`
  - 对照：`(s15d / 代购-00 :ARG0 s15m :ARG1 (s15y / 药物 :mod 海外) :aspect activity :modal-strength full-affirmative)`
  - gold：`(s15x / 进行-01 … :aspect performance) [no :modal-strength; but zh-0036 s9 gold: (s9x1 / 缓-01 :modal-strength neutral-affirmative …)]`

**2（a）遵循且正确（`:cause` 一项除外）。** `:poss` 在对照里出现 105 次，带笔记后为 0；`:domain`、`:subset-of`、`:mod-of` 也清零。但同一行把 `:cause` 也列为禁用，模型仍写了 21 次，测试 gold 有 17 次 `:cause`——这半条既没被完全遵循，对测试 gold 也是错的，并且和笔记自己的第 110 行（新闻里用 `:cause`）矛盾。

- 笔记：Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, … `:time`, … `:cause` (for 因此/reason).
- 例：zh-0029 第 15 句
  - 带笔记：`(s15w / 词 :mod (s15g / 关键) :part-of (s15z / 组 …))`
  - 对照：`(s15e / 效果 :poss (s15g / 关键词 :part-of (s15w / 文字 :quant 一组 …)))`
  - gold：`(s15x4 / 关键词 :ARG1-of (s15x5 / include-91 :ARG2 (s15x6 / 文字 …)))`

**3（a）遵循且正确。** 对照每个 run 约 30 句含这些概念（`after` 52 次、`more-than` 50 次、`multi-sentence` 48 次、`relative-position` 22 次、`have-rel-role-92` 19 次），带笔记后全部为 0。gold 有 2 处 `date-interval`、3 处 `amr-unknown`。

- 笔记：Never write these concepts: `cause-01`, …, `after`, `most`, `date-interval`, `more-than`, `relative-position`, `possible-01`, `amr-unknown`, `have-rel-role-92` … / Never write `multi-sentence`
- 例：zh-0029 第 2 句
  - 带笔记：`(s2n / 网友 :quant (s2gq / 过 :op1 100000))`
  - 对照：`(s2y / 网友 :quant (s2m / more-than :op1 100000))`
  - gold：`(s2x10 / 网友 :quant (s2x11 / 过 :op1 100000))`

**4（a）遵循且正确。** 裸词值（`:mod 英语`、`:quant 一组`）在对照里 6 个 run 共约 1930 处，带笔记后只剩 7 处（4 处是 `:quant 几`）。gold 只有 1 处。

- 笔记：Every concept is a node with its own variable … Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
- 例：zh-0024 第 8 句
  - 带笔记：`(s8t / 教师 :quant 1 :unit (s8u / 名) :mod (s8y / 英语))`
  - 对照：`(s8j / 教师 :mod 英语)`
  - gold：`(s8x4 / 教师 :mod (s8x5 / 英语) :quant 1 :unit (s8x6 / 名))`

**5（a）遵循；gold 自己有句内 coref。** 带笔记后自指 1 条、句内链接 8 条（对照 4 条、56 条）。但测试 gold 的 68 条 coref 里有 11 条是句内的，所以“不得句内链接”和测试 gold 并不完全一致。

- 笔记：Never relate a node to itself in `:coref` … the two variables must differ and come from different sentences.
- 例：zh-0024 第 9 句
  - 带笔记：`(s8m :same-entity s9m)`
  - 对照：`—`
  - gold：`(no coref triple at all for 马云 in s9)`

**6（b）遵循且正确。** 全部 668 个带名字的人物节点都是 `individual-person`（对照 665 个全是 `person`）。gold 是 92 个 `individual-person`、19 个 `person`。

- 笔记：A named person is ALWAYS `individual-person`, never `person`.
- 例：zh-0032 第 3 句
  - 带笔记：`(s3p / individual-person :name (s3n / name :op1 "岸田" :op2 "文雄") …)`
  - 对照：`(s3p / person :name (s3n / name :op1 "岸田" :op2 "文雄") …)`
  - gold：`(s3i2 / individual-person :name (s3n2 / name :op1 "岸田" :op2 "文雄") …)`

**7（b）遵循且正确。** 间隔号单独成 op：58/60（对照 22/60，对照常把名字合并成一个字符串）。gold 8/10。

- 笔记：The middle dot is its own op: 亚莉安娜 · 格兰德 → `"亚莉安娜" "·" "格兰德"`.
- 例：zh-0035 第 2 句
  - 带笔记：`:name (s2n / name :op1 "唐纳德" :op2 "·" :op3 "特朗普")`
  - 对照：`:name (s2n / name :op1 "唐纳德" :op2 "特朗普") / (name :op1 "J·D·万斯")`
  - gold：`:name (s2n / name :op1 "唐纳德" :op2 "·" :op3 "特朗普")`

**8（b）遵循；gold 只有一半这样写。** 这是行为变化最大的一条：对照几乎从不保留副词（20/552），带笔记后 486/552。但测试 gold 只在 43/92 句里把这些副词留成节点（已 4/11、曾 1/8、也 10/26），所以多写出来的节点约一半在 gold 里没有对应。`就`、`则` 遵循率较低（37/90、28/42）。

- 笔记：Write these as `:mod (word)` on the event: 也, 亦, 已/已经, 曾, 均, 都, 仍/仍然, 又, 还, 才, 就, 便, 却, 则 …
- 例：zh-0024 第 9 句
  - 带笔记：`(s9i / identity-91 … :mod (s9y / 曾) :aspect state)`
  - 对照：`(identity-91 …) [no 曾 node]`
  - gold：`(s9i2 / identity-91 :ARG1 … :ARG2 (s9x2 / 商人 …) :aspect state) [no 曾]`

**9（b）遵循且正确。** 量词写成 `:unit (名)`：246/300，对照 0/300（对照只写 `:quant`）。gold 36/50。

- 笔记：Quantities and classifiers: put `:quant` and `:unit` on the counted noun … 一名 男子 → `(名)`
- 例：zh-0029 第 2 句
  - 带笔记：`(s2w / 网友 :quant 1 :unit (s2m1 / 名) :place (s2c / city …))`
  - 对照：`(s2p / 网友 :quant 1 :mod (s2h / city …))`
  - gold：`(s2x15 / 网友 … :unit (s2x18 / 名) :quant 1)`

**10（b）遵循；gold 不一致。** 32/36 用了 have-degree-91。gold 6 处里只有 2 处这样写，其余是 `:degree (最)`、`:mod (最)`。

- 笔记：最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
- 例：zh-0029 第 10 句
  - 带笔记：`(s10n / 神经 :possessor (s10g / 社会) :ARG1-of (s10h / have-degree-91 :ARG2 (s10mm / 敏感) :ARG3 (s10z / 最)))`
  - 对照：`(s10n / 神经 :mod (s10s / 敏感 :degree intensifier) :part-of (s10g / 社会))`
  - gold：`(s10x12 / 神经 :possessor (s10x2 / 社会) :ARG0-of (s10x14 / 敏感-01 :aspect state :degree (s10x15 / 最)))`

**11（b）遵循且正确。** 132/162 写成 `(后 :op1 X)`，对照 6/162（对照直接把事件挂在 `:temporal` 下）。gold 19/27。

- 笔记：X 后 → `:temporal (后 :op1 X)`
- 例：zh-0024 第 20 句
  - 带笔记：`:temporal (s20h / 后 :op1 (s20e / 曝光-01 :ARG1 (s20n / 消息 :mod (s20g / 该)) :aspect performance) :mod (s20b2 / 不久))`
  - 对照：`(no 后 node in any control run)`
  - gold：`:temporal (s20t / 后 :op1 (s20e / 曝光-01 :ARG1 (s20m / 消息 :mod (s20d / 该)) :temporal (s20s / 不久) :aspect performance))`

**12（b）部分遵循。** 带笔记后 81% 的谓词词条被查过（对照 65%），`-00` 的比例从 15.9% 降到 5.2%（gold 3.8%）。但剩下的 284 个 `-00` 里有 155 个根本没查过就写了，“每个谓词都先查”没有做到。无法核对这些 `-00` 是否真的不在 PropBank 里（不能调用工具）。

- 笔记：Senses: call `propbank_lookup` for every predicate before you write it. Never guess `-00`.
- 例：zh-0029 第 15 句
  - 带笔记：`(s15k / 可想而知-00 …)`
  - 对照：`(s15k / 可想而知-00 …)`
  - gold：`(s15x / 可想而知-01 …)`

**13（b）过度应用，对测试 gold 是错的。** 笔记有三行把某类事件规定为 `process`（未完成/计划/预测的事件、指令和阶段名、豁免权）。模型把它推广到了所有“未实现、泛指、名词化”的事件：`process` 每个 run 114 次（对照 57 次，gold 全集 26 次）。在能和 gold 对齐的 438 个 `process` 里，gold 也是 `process` 的只有约 9%；gold 多数是 `state`、`performance`、`habitual`。

- 笔记：Aspect: an event that is only attempted, planned, believed or predicted … → `process`, not performance / names a command, stage … → `process`
- 例：zh-0036 第 9 句
  - 带笔记：`(s9h / 缓-01 … :aspect process) … (s9h2 / 缓-01 :ARG1 (s9g / 归属感) :polarity - :mod (s9q / 却) :aspect process)`
  - 对照：`—`
  - gold：`(s9x1 / 缓-01 :modal-strength neutral-affirmative :aspect state …) (s9x2 / 缓-01 :aspect state …)`

**14（b）部分遵循；gold 多数不这样写。** 方位词节点只在 92/294 处写出（对照 0），而且测试 gold 只有 8/49。笔记里还有一条相反的规则（第 227 行：事件、会议、媒介后的 上/中 不建节点），两条的边界模型拿不准。

- 笔记：在 X 上/中/下/内 → `:place (上/中/下/内 :op1 X)`
- 例：zh-0029 第 15 句
  - 带笔记：`:ARG2 (s15p / 中 :op1 (s15n / 网络))`
  - 对照：`:goal (s15n / 网络)`
  - gold：`:ARG2 (s15x9 / 网络)`

**15（b）按体裁条件正确地没有应用。** 笔记说只在故事和剧情梗概里拆 X者，新闻里保留。测试文档是新闻、百科、评论，模型 68/72 处保留整词（投资者、跨性别者、出席者），与 gold 一致。仅有的 4 处拆分（自杀者 3 次、zh-0035 s21 一次）对 gold 是错的。

- 笔记：Agent compounds in 者/人/员 are split … in stories and plot summaries. … In news, the gold kept common one-token nouns whole
- 例：zh-0027 第 13 句
  - 带笔记：`(s13zj / 者 :ARG0-of (s13zs / 自杀-01 :aspect performance) …)`
  - 对照：`(s13z / 自杀者 …)`
  - gold：`(s13x10 / 自杀者)`

**16（c）遵循；gold 不一致。** 137/144 用 but-91（对照 10/144，对照用 and-but/and-contrast/have-concession-91 共 105/144）。测试 gold 把同一个“但”一部分写成 but-91（13/24），一部分写成 contrast-91（9/24），笔记里 contrast-91 只留给“新闻里两方对照”，所以 gold 是 contrast-91 的 9 句全部不匹配。

- 笔记：X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)` / 但 opening a sentence → `(but-91 :ARG1 clause)`. Never use and-but, and-contrast or have-concession-91
- 例：zh-0036 第 9 句
  - 带笔记：`(s9b / but-91 :ARG1 (s9h / 缓-01 …) :ARG2 (s9h2 / 缓-01 …))`
  - 对照：`(and-but / and-contrast in 105/144)`
  - gold：`(s9x / contrast-91 :ARG1 (s9x1 / 缓-01 …) :ARG2 (s9x2 / 缓-01 …))`

**17（c）遵循且正确。** 18/18，对照 10/18（其余写成 `:condition`）。gold 3/3。

- 笔记：若/如果 X，Y → `(have-condition-91 :ARG1 Y :ARG2 X)` at the top.
- 例：zh-0021 第 2 句
  - 带笔记：`(s2k / have-condition-91 :ARG1 (s2r / 出现-01 :ARG0 (s2ri / 日食) …) :ARG2 (s2t / and …))`
  - 对照：`(s2c / have-condition-91 …) in 10/18, `:condition` in 8/18`
  - gold：`(s2h / have-condition-91 :ARG1 (s2x / 出现-01 :ARG1 (s2x2 / 日食) …) :ARG2 (s2a / and …))`

**18（c）笔记对测试 gold 是错的。** 笔记按体裁分：新闻 `:cause`，百科/传记 have-reason-91 或 `:reason`。模型在 72 处里 45 处写了 reason，只有 19 处 `:cause`（对照 32 处）；测试 gold 12 句里 8 句是 `:cause`，包括百科（zh-0021 s5）和评论（zh-0029）。带笔记后离 gold 更远。

- 笔记：In news, 因/因为/由于 X ，Y … → `(Y … :cause X)` … In wiki articles (not news), 因为/由于/因而 X → `(have-reason-91 :ARG1 Y :ARG2 X)` or `(Y :reason X)`, never `:cause`
- 例：zh-0029 第 3 句
  - 带笔记：`(s3v / 虚构-01 … :reason (s3l / 无聊) :mod (s3c / 才) …)`
  - 对照：`(s3f / 虚构-01 … :reason (s3w / 无聊) …)`
  - gold：`(s3x7 / 虚构-01 … :cause s3x6 … :mod (s3x11 / 才)) with (s3x6 / 无聊-01)`

**19（c）遵循但对测试 gold 是错的。** 29/42 写了 have-reason-91（对照 0），另有 9 处写了 `:reason (thing …)`。gold 7 句里 5 句用 `:cause`/have-cause-91/have-result-91，只有 1 句 have-reason-91。

- 笔记：X ，所以/因此 Y … → `(Y … :ARG1-of (have-reason-91 :ARG2 X))` / 故/因而/于是 → `have-reason-91`
- 例：zh-0022 第 10 句
  - 带笔记：`(s10r / have-reason-91 :ARG1 (s10k / 困难-01 :ARG0 (s10b / 保护-01 …)) :ARG2 (s10a / and :op1 (s10h / 猎取-01 …)))`
  - 对照：`(s10k / have-91 :ARG1 (s10b / 保护-01 …) :ARG2 (s10t / 困难 :mod 很大) :cause (s10z / and …))`
  - gold：`(no have-reason-91; gold attaches the cause with :cause)`

**20（c）遵循；gold 不一致。** 77/108 用 have-org-role-91（对照 1/108，对照 70/108 用 -92）。没遵循的 31 处多是“总统 就职 典礼”这类头衔不带人名的情况，本来就不该用。gold：-91 5/18、-92 3/18（“当选人”“负责人”用 -92），其余是普通修饰。

- 笔记：Organization roles and office titles: `have-org-role-91` written as `:ARG1-of` on the holder, the title as `:ARG3`.
- 例：zh-0032 第 3 句
  - 带笔记：`(s3p / individual-person … :ARG1-of (s3o2 / have-org-role-91 :ARG2 (s3c / country … "日本") :ARG3 (s3t0 / 首相)))`
  - 对照：`(s3p / person … :ARG0-of (s3h / have-org-role-92 :ARG2 (s3j / country …) :ARG3 (s3sx / 首相)))`
  - gold：`(s3i2 / individual-person … :ARG1-of (s3h / have-org-role-91 :ARG3 (s3x1 / 首相) :ARG2 (s3c1 / country … "日本")))`

**21（c）数量上遵循，位置多数不对。** consecutive 的句数（每 run 24.5）和 gold（24）几乎一样，对照只有 2.7。但落点不同：gold 有 consecutive 的 24 句里模型只在 46/144 处也用了；模型用的 147 处里约 2/3 gold 是 `and`、`:cause` 或 `:temporal`。

- 笔记：Narrated sequences → `consecutive`. In plot summaries, news narratives and biographies, successive actions joined by ， / 并 / 而 are consecutive.
- 例：zh-0033 第 2 句
  - 带笔记：`(s2c / consecutive :op1 (s2d / 担心-01 …) :op2 (s2f / 弃置-01 …))`
  - 对照：`—`
  - gold：`(s2x / 弃置-01 … :cause (s2x3 / 担心-01 …) :aspect performance)`

**22（c）多数遵循，对测试 gold 是错的。** 40/60 去掉了 进行（对照 25/60）。测试 gold 10 句里 8 句保留 `进行-01`。

- 笔记：Drop the light verb 进行 … and make the noun the predicate / 进行 + event noun anywhere → the noun's predicate … with no 进行-01 node.
- 例：zh-0024 第 17 句
  - 带笔记：`(s17k / 改革-01 :ARG1 (s17a / company … "蚂蚁" "集团") :mod (s17q / 全面) :quant 1 :unit (s17u / 系列) … :aspect process)`
  - 对照：`(进行-01 kept in 35/60)`
  - gold：`(s17x / 进行-01 :ARG0 (s17c2 / company …) :ARG1 (s17x3 / 改革-01 :mod (s17x4 / 全面) :aspect habitual …) :aspect habitual …)`

**23（c）遵循，与测试 gold 矛盾。** 29/30 写 truth-value（对照 0/30）。测试 gold 5 句都不用 truth-value，而是在动词上写 `:polarity amr-unknown`（或 umr-unknown）——正是笔记禁止的写法。

- 笔记：是否 V (an embedded yes/no question) → `(truth-value :polarity-of V)`, never `:polarity umr-unknown` on V.
- 例：zh-0024 第 3 句
  - 带笔记：`:ARG1 (s3t / truth-value :polarity-of (s3l / 离开-01 …))`
  - 对照：`:polarity umr-unknown on the verb (26/30)`
  - gold：`(s3x / 离开-01 … :aspect habitual :polarity amr-unknown)`

**24（c）遵循；gold 写法不一。** 46/48（对照 33/48）。gold 只有 1 句写 ordinal-entity（zh-0026 s19），其余是 `:ord (第一) :unit (次)` 或把 首次 当修饰语。结构等价，但节点对不上。

- 笔记：Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written; 首次 V → `(V :ord (ordinal-entity :value 1 :unit (次)))`, never `:temporal (首次)`.
- 例：zh-0023 第 11 句
  - 带笔记：`(s11t / 任务 :ord (s11d / ordinal-entity :value 1 :unit (s11k / 次)) …)`
  - 对照：`—`
  - gold：`(s11x15 / 去-01 … :ord (s11x16 / 第一) :unit (s11x17 / 次))`

**25（c）遵循；gold 2/3 一致。** 18/18（对照 0/18，对照都写 指-01）。gold 在 zh-0023 s1 保留了 `指-01`。

- 笔记：X 是 指 Y → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指-01 node.
- 例：zh-0023 第 1 句
  - 带笔记：`(s1i / identity-91 :ARG1 (s1h / 航天 :mod (s1m / 载人)) :ARG2 (s1t / 探索-01 …) :aspect state)`
  - 对照：`(s1z / 指-01 :ARG1 (s1h / 航天-00 …) :ARG2 (s1t / 探索-01 …))`
  - gold：`(s1x / 指-01 :ARG1 (s1x11 / 航天-01 :mod (s1x12 / 载人)) :ARG2 (s1x14 / 探索-01 …))`

**26（d）遵循；gold 约 3/4 一致。** 图内 `:quote` 为 0（对照 18 句）。以事件为 conceiver 的句子从 168/300 降到 11/300，这是文档层最大的改进。但 gold 在 14/50 句里让说话人当 conceiver（zh-0032 s3、zh-0033 s7、zh-0027 s4/s7/s13），笔记要求一律挂 author，这 14 句必错。

- 笔记：Reported speech: write no `:quote` … Every content event of 称/声称/表示/表明/宣布/写道 is `(author :full-affirmative …)`; never make the speaker or the reporting event a conceiver.
- 例：zh-0032 第 3 句
  - 带笔记：`(author :full-affirmative s3b) (author :full-affirmative s3e) … (author :neutral-affirmative s3r)`
  - 对照：`(author :full-affirmative s3s) (s3s :partial-affirmative s3e) (s3s :full-affirmative s3k) (s3k :neutral-affirmative s3r)`
  - gold：`(author :full-affirmative s3x) (author :full-affirmative s3x3) (s3i2 :full-negative s3x11) (author :full-affirmative s3i2)`

**27（d）遵循；与测试 gold 的多数写法不符。** 不写情态动词节点这一点对照本来就这样（122/144）。测试 gold 在 14/24 句里把 能/可能/会 写成谓词节点（`能-01`、`可能-01`、`会-02`）。强度方面，带笔记后 partial-* 从 59/144 降到 10/144，而 gold 有 11/24 句含 partial-*：“never partial-affirmative” 过头了。

- 笔记：能/可以/可 + V … and 可能 + V → `(author :neutral-affirmative V)` … Write no possible-01 node, and never full- or partial-affirmative.
- 例：zh-0024 第 5 句
  - 带笔记：`(s5u / truth-value :polarity-of (s5r / 恢复-02 …)) + (author :neutral-affirmative s5r)`
  - 对照：`(s5r / 恢复-02 … :polarity umr-unknown) + (author :neutral-affirmative s5r)`
  - gold：`(s5x7 / 能-01 :ARG1 (s5x8 / 恢复-01 …) :aspect state :polarity amr-unknown) + (author :neutral-negative s5x7)`

**28（d）大体遵循；规则本身对将来事件是错的。** DCT :after 从 226 条降到 38 条。剩下的 38 条写在 将/会 引出的将来事件上，但 gold 把这些事件挂在句内另一个事件上而不是 DCT；gold 自己的 5 处 DCT :after 模型只对上 2 处（×6 run 中 2/30）。

- 笔记：A past event → `(document-creation-time :before X)`. Never write `(document-creation-time :after X)`
- 例：zh-0032 第 1 句
  - 带笔记：`(document-creation-time :after s1p) (document-creation-time :after s1r)`
  - 对照：`—`
  - gold：`(past-reference :contained s1x) (s1x :after s1x8) (s1x8 :after s1x13)`

**29（d）遵循且正确。** 跨句时间链从 384 条降到 12 条。gold 15 篇里一共只有 4 条跨句时间关系。

- 笔记：In all news text … do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)`
- 例：zh-0026 第 14 句
  - 带笔记：`(document-creation-time :before s14j)`
  - 对照：`(control zh-0026: 14–47 cross-sentence links per run)`
  - gold：`(document-creation-time :before s14x)`

**30（d）遵循，与测试 gold 矛盾。** 模型在百科类文档（zh-0022 86 次、zh-0021 28 次、zh-0028 14 次）写了 130 次 `(present-reference :overlap X)`。测试 gold 一次也没有这种写法：对应事件是 `(document-creation-time :overlap X)`（26 处）或没有锚点（97 处）。

- 笔记：In wiki and news descriptions of an object, a custom or a current fact … the gold anchors the state as `(present-reference :overlap X)`, not `(document-creation-time :overlap X)`.
- 例：zh-0023 第 16 句
  - 带笔记：`(present-reference :overlap s16i)`
  - 对照：`(past-reference :contained s16j) (s16j :overlap s16i)`
  - gold：`(document-creation-time :overlap s16i)`

**31（d）遵循；gold 稀疏，只能核对一部分。** 每个 run 约 241 条 coref（gold 全集 68 条；zh-0021、zh-0030 的 gold 是 0 条）。能按词对齐的 gold 链接 246 条（41×6）里，模型给出同一链接或同链的有 98 条（40%）。模型多出来的链接大多是合理的同名实体重复提及，gold 没标，所以无法判断对错。

- 笔记：Coref: Link each later mention of the same person, group, place, game, show or episode to its previous mention in another sentence, as a chain
- 例：zh-0029 第 3 句
  - 带笔记：`(s2w :same-entity s3w) (s2b2 :same-entity s3wb) (s2h :same-entity s3h)`
  - 对照：`(s2p :same-entity s3p)`
  - gold：`(s2x15 :same-entity s3x4)`

**32（e）遵循但对测试 gold 是错的。** 测试集里唯一出现的一次 关键词，5/6 个 run 照笔记拆开，gold 不拆。

- 笔记：关键词 → `(词 :mod (关键))`
- 例：zh-0029 第 15 句
  - 带笔记：`(s15w / 词 :mod (s15g / 关键) :part-of …)`
  - 对照：`(s15g / 关键词 :part-of …)`
  - gold：`(s15x4 / 关键词 …)`

**33（e）遵循；gold 不一致，笔记自相矛盾。** 38/42 写成名为“政府”的 government-organization（对照 4/42）。gold 在 zh-0024 s12/s14/s17 是这种写法，但同一篇的 s4 是 `(政府 :place (country 中国))`，zh-0033 s10 干脆只留国家。笔记第 363 行又说 zh-t0002 里“英国 政府”是普通名词。

- 笔记：中国 政府 → `(government-organization :name (name :op1 "政府") :mod (country :name (name :op1 "中国")))`
- 例：zh-0024 第 4 句
  - 带笔记：`(s4g / government-organization :name (s4gn / name :op1 "政府") :mod (s4k / country :name (s4kn / name :op1 "中国")))`
  - 对照：`(s4g / 政府 :mod (s4c / country :name (s4n / name :op1 "中国")))`
  - gold：`(s4x2 / 政府 :place (s4c / country :name (s4n / name :op1 (s4x3 / 中国))))`

**34（e）部分遵循，遵循的部分是错的。** 笔记把 导致-01 的角色记成 ARG1 原因、ARG2 结果。对照 38/38 用 PropBank 的 ARG0/ARG1，带笔记后 18/43 改成了 ARG1/ARG2，而测试 gold 3/3 是 ARG0/ARG1。这是笔记把一个 gold 特例写成通则、把原本正确的行为改错的例子。

- 笔记：导致 keeps its own predicate: X 导致 Y → `(导致-01 :ARG1 X :ARG2 Y)`
- 例：zh-0031 第 9 句
  - 带笔记：`(s9b / 导致-01 :ARG1 (s9d / 结合-01 …) :ARG2 (s9e / 蔓延-01 :ARG1 (s9r / 火灾) …) :aspect state)`
  - 对照：`(导致-01 :ARG0 … :ARG1 …) in 38/38`
  - gold：`(s9x6 / 导致-01 :aspect state :ARG1 (s9x7 / 蔓延-01 …) :ARG0 (s9x8 / 火灾))`

**35（e）遵循但对测试 gold 是错的。** 27/36（对照 1/36）。gold 6 处都保留原词 `(二人)`/`(两人)`。

- 笔记：二人 / 两人 → `(人 :quant 2)`, never `person`.
- 例：zh-0027 第 2 句
  - 带笔记：`(s2e / 人 :quant 2)`
  - 对照：`(s2p / person :quant 2 :refer-number dual)`
  - gold：`(s2x22 / 二人)`

**36（e）遵循但对测试 gold 是错的。** 12/12。gold 是 `company`。

- 笔记：Twitter → `cultural-artifact`
- 例：zh-0027 第 7 句
  - 带笔记：`(s7tw / cultural-artifact :name (s7tn / name :op1 "Twitter"))`
  - 对照：`(s7w / Twitter)`
  - gold：`(s7c2 / company :name (s7n / name :op1 "twitter"))`

**37（e）部分遵循；gold 不一致。** 遵循情况取决于 run：p2r1、p1r2、p2r2 基本都写 country-region，p1r1、p3r1、p3r2 写成普通节点 `(台湾)`。gold：country-region 6/12、country 2、province 2。“中国 大陆”36/42 写 country-region，gold 只有 1/7。

- 笔记：台湾, 中国 大陆, 加东 and 加西 → `country-region`, never country or a bare noun.
- 例：zh-0026 第 25 句
  - 带笔记：`p2r1: (s25s / 学生 … :mod (s25t / country-region :name (s25n / name :op1 "台湾")) …); p1r1: (s25x / 学生 :mod (s25q / 青年) :mod (s25tw / 台湾) …)`
  - 对照：`(s25b / 学生 :mod (s25c / 青年) :mod (s25d / 台湾) …)`
  - gold：`(s25x2 / 学生 … :place (s25c / country-region :name (s25n / name :op1 "台湾")))`

**38（e）遵循；gold 写法不同。** 20/24（对照 16/24 用 more-than）。gold 把 超过 写成 `:mod (超过)`，只有 1/4 是 超过-01。

- 笔记：超过 N → `(超过-01 :ARG1 N)`, not 逾-01
- 例：zh-0031 第 3 句
  - 带笔记：`(s3j / 建筑物 :quant (s3k / 超过-01 :ARG1 13000) :unit (s3u / 栋))`
  - 对照：`(more-than :op1 …) in 16/24`
  - gold：`(s3x2 / 受损-01 :ARG1 (s3x9 / 建筑物 :quant 13000 :unit (s3x10 / 栋)) :aspect performance :mod (s3x11 / 超过))`

**39（e）过度字面的遵循，错误。** 笔记写的是“约/左右 N → `(左右 :op1 …)`”。句子里是“约”，模型却照抄了模板里的概念 `左右`（18/24）——违反了笔记自己的“不写句中没有的词”。gold 是 `:mod (约)`。

- 笔记：约/左右 N → `(左右 :op1 …)`.
- 例：zh-0021 第 7 句
  - 带笔记：`(s7e / distance-quantity :quant (s7l / 左右 :op1 130) :unit (s7u / 公里))`
  - 对照：`—`
  - gold：`(s7d / distance-quantity :mod (s7x11 / 约) :unit (s7x12 / 公里) :value 130)`

**40（e）没有遵循。** 22/24 仍是 提供-01（查词典得到的义项）。gold 3 处 -01、1 处 -02，所以不遵循反而更接近 gold。

- 笔记：提供-02 (ARG2 receiver, ARG3 thing given) / 提供 庇护/帮助 (an event) → 提供-02
- 例：zh-0035 第 17 句
  - 带笔记：`(s17t / 提供-01 :ARG0 (s17s / 州 :quant 24 :unit (s17u / 个)) :ARG1 (s17z / 支持 …) :affectee (s17a / and …))`
  - 对照：`(提供-01 …)`
  - gold：`(s17x / 提供-02 :ARG0 (s17x2 / 州 …) :ARG1 (s17x3 / 支持-01 …) :ARG2 (s17a / and …))`

**41（e）没有遵循（触发词不在笔记的列举里）。** 笔记列的是 普通话、粤语、韩语、中文；测试里是 英语，模型 11/12 仍写普通节点。gold 也是普通节点。说明模型不把列举式的词表推广到同类新词——这里碰巧是对的。

- 笔记：Languages are named entities: 普通话, 粤语, 韩语, 中文 → `(language :name (name :op1 "普通话"))` … Never write a bare 普通话 node.
- 例：zh-0024 第 8 句
  - 带笔记：`(s8t / 教师 :quant 1 :unit (s8u / 名) :mod (s8y / 英语))`
  - 对照：`(s8j / 教师 :mod 英语)`
  - gold：`(s8x4 / 教师 :mod (s8x5 / 英语) :quant 1 :unit (s8x6 / 名))`

**42（e）遵循；gold 不这样写。** 18/24 写 让-02（对照 1/24）。测试里 4 句有 3 句是祈使的“让 我们 …”，gold 不给 让 建节点。笔记的例子来自游戏规则说明，模型把它用到了另一种 让 上。

- 笔记：让-02 (ARG0 the causer or enabler, ARG1 the person, ARG2 the action)
- 例：zh-0034 第 3 句
  - 带笔记：`(s3b / 让-02 :ARG1 (s3c / person :refer-person 1st :refer-number plural) :ARG2 (s3d / 继续-01 :ARG1 (s3e / 勇敢-01 …) :aspect process) :aspect state)`
  - 对照：`(s3c / 继续-01 :ARG0 (s3w / person …) :ARG1 (s3b / 勇敢) … :mode imperative :aspect process)`
  - gold：`(s3x / 继续-01 :ARG0 (s3p1 / person :refer-number plural :refer-person 1st) :ARG1 (s3x2 / 勇敢-01 …) :mod (s3x3 / 重要-01 :mod (s3x4 / 最) …) :aspect state)`


### 不该用却照字面用了的笔记（过度应用）

- **`process`（第 13 条）。** “An event that is only attempted, planned, believed or predicted and not completed … → `process`, not performance” 加上 “an event that names a command, minigame, mode or stage … → `process`”。模型把它推广到名词化事件和泛指事件：zh-0027 s6 `(s6fa / 妨碍-01 :ARG1 (s6g / 管理-01 :ARG1 (s6yp / 药品) :aspect process) :aspect process)`（gold 是 `performance`）；zh-0024 s17 `(s17r / 重组-01 :aspect process)`；zh-0032 s1 `(s1p / 参与-01 … :aspect process)`（gold `state`）。
- **“约/左右 N → `(左右 :op1 …)`”（第 39 条）。** 句中是“约 130 公里”，输出 `:quant (s7l / 左右 :op1 130)`，写了句子里没有的词。
- **让-02（第 42 条）。** 笔记的例子是“指令 能 让 玩家 移动”，模型用到了祈使的“让 我们 继续 勇敢”上。
- **`present-reference`（第 30 条）。** 笔记说的是“硬币设计、设备特性、地方习俗”，模型把它用到了所有百科里的一般性陈述（zh-0022 一篇 86 次）。
- **`consecutive`（第 21 条）。** zh-0033 s2“担心 … ， 纷纷 弃置”是因果（gold `:cause`），模型写成 consecutive；zh-0027 s3 等也是。
- **副词保留（第 8 条）外溢到连词。** 笔记列的是副词，模型把 而且、并且 也写成 `:mod`（8/24，gold 0/4）：zh-0028 s2 `:mod (s2j / 而且) :mod (s2k / 还)`。
- **“最 X”（第 10 条）用到一个词的“最高”上。** zh-0023 s8 `(s8r / 记录 … :ARG1-of (s8d / have-degree-91 :ARG2 (s8h / 高) :ARG3 (s8z / 最)))`，gold 是 `:mod (s8x6 / 最高)`；这类单词 14/60 被拆，gold 0/10。
- **`:reason (thing :refer-person 3rd …)`（“因此 → `:reason (thing …)`”）。** 9/42，gold 0/7。
- **拆 X者（第 15 条）。** 只有 4 次，但都错：`(者 :ARG0-of (自杀-01))`，gold `(自杀者)`。

### 与测试 gold 矛盾的笔记

- “是否 V … → `(truth-value :polarity-of V)`, never `:polarity umr-unknown` on V.” gold 5/5 写在动词上（`:polarity amr-unknown`）。
- “the gold anchors the state as `(present-reference :overlap X)`, not `(document-creation-time :overlap X)`.” 测试 gold 正好相反。
- “X 导致 Y → `(导致-01 :ARG1 X :ARG2 Y)`”。测试 gold 3/3 是 `:ARG0`/`:ARG1`。
- “Never write any of these inside a graph: … `:cause` (for 因此/reason)” 和 “In wiki articles (not news) … never `:cause`”。测试 gold 有 17 处 `:cause`，百科里也有。
- “X ，所以/因此 Y … → have-reason-91 … Never have-cause-91 at the root for these”。gold 用 `:cause`、have-cause-91、have-result-91（have-result-91 在 gold 里 8 次，模型 0 次）。
- “Drop the light verb 进行 …”。gold 8/10 保留 `进行-01`。
- “关键词 → `(词 :mod (关键))`”、“二人 / 两人 → `(人 :quant 2)`”、“Twitter → `cultural-artifact`”、“超过 N → `(超过-01 :ARG1 N)`”。gold 分别是 `(关键词)`、`(二人)`、`company`、`:mod (超过)`。
- “write `have-location-91`, not have-place-91.” 测试 gold 用 have-place-91（zh-0022 s3 `(s3h / have-place-91 :ARG1 (s3x / 产地 …) …)`），模型每 run 写 3 次 have-location-91。
- “never full- or partial-affirmative”（情态动词）。gold 的 modal 三元组里 partial-affirmative 有 37 条，模型每 run 17 条。
- “Never write `(document-creation-time :after X)`”。gold 有 5 条。
- “发生-01 takes the event as :ARG1”。对照 21/28 写 `:ARG0`，带笔记后 23/27 写 `:ARG1`；测试 gold 两种各 2 次（zh-0029 s5 `(s5x7 / 发生-01 :ARG0 (s5x8 / 事 …))`）。

## 第二部分：带笔记之后还错在哪里

### 方法

1. 细读 44 句（15 篇文档各 2–4 句；p1r1 为主，p2r1 看是否稳定），逐句对照 gold 的图和篇章层三元组。
2. 为了给出比例，用对齐信息做了全量粗比较（`resid.py`）：gold 里对齐到词的每个节点，在输出里找对齐到同一个词的节点，比较概念、义项、aspect、入边角色、polarity、modal 三元组、DCT 关系。下面的数字是每个 run 的平均值（6 个 run，236 句，gold 每 run 约 3060 个对齐节点）。对齐本身有噪声（gold 把名字字符串也当节点对齐），所以只能看量级。各类互相重叠，不能相加。

稳定性：细读的 44 句里，p1r1 的差异大多数在 p2r1 里原样出现（如 zh-0024 s3、zh-0027 s6、zh-0031 s3、zh-0032 s1、zh-0036 s9）。在两个 run 之间变的主要是实体类型（月球：`moon`/普通节点；Facebook：`product`/`company`）、个别义项（视-01/视为-01）和 aspect 的具体取值。

### 量级

| 类别 | 带笔记（每 run） | 对照（每 run） |
|---|---|---|
| gold 有节点的词上输出没有节点 | 345 / 3061（11%） | 1042 / 3064（34%） |
| 同词不同概念（含实体类型） | 292（10%） | 279（9%） |
| 义项不同（双方都有义项号的谓词） | 66 / 704（9%） | 104 / 657（16%） |
| 事件/名词地位不同 | 143（gold 事件而输出名词 71，反过来 72） | 108 |
| aspect 不同（双方都有 aspect） | 211 / 614（34%） | 229 / 591（39%） |
| 入边角色不同 | 886 / 2449（36%）：核心↔核心 130，核心↔非核心 311，非核心之间 445 | 742 / 1767（42%） |
| polarity 有无不同 | 37 | 32 |
| modal：gold 有三元组的事件，输出缺 | 143 / 725（20%） | 141 / 683（21%） |
| modal：强度不同 | 87（12%） | 120（18%） |
| modal：conceiver 是否 author 不同 | 31（4%） | 93（14%） |
| DCT：gold 有锚点，输出缺 / 关系不同 | 70 / 178（39%），18（10%） | 107 / 172，19 |
| DCT：输出有、gold 没有 | 144 | 100 |
| 句内事件对：gold 407 对，输出有同一对 / 关系也相同 | 57（14%）/ 30（7%） | 89 / 41 |
| coref：可对齐的 gold 链接被找到 | 40%（98/246） | 未算 |

笔记解决得最干净的是“漏节点”（34% → 11%）、义项（16% → 9%）、conceiver（14% → 4%）和格式类错误（清零）。aspect、角色、时间关系基本没动，句内事件对的覆盖还下降了。

### 各类残余错误

**1. 事件和实体的识别、切分（约 11% 的 gold 节点没有对应；另有约 140 处事件/名词地位不同）。**
缺失的主要是 gold 保留成节点的虚词和轻动词：起、将、这、种、时、中、`进行-01`、`能-01`、`是-01`、`会-02`、`要-03`。事件/名词方面，gold 写成事件而输出写成名词的有 就职（6 run 共 61 次）、航天、会面、预报；反过来的有 访问、监测、代购、登月。
- zh-0033 s11「台湾 检控 官 已 展开 调查」：gold `(s11x / 调查-01 :ARG0 (s11x2 / 检控-官 …) :aspect process)`；输出 `(s11d / 展开-01 :ARG0 (s11g / 官 :topic (s11j / 检控) …) :ARG1 (s11c / 调查-01 :aspect performance) :mod (s11y / 已) :aspect performance)`。
- zh-0022 s8「日本 的 玳瑁 工艺 也 受到 了 中国 很大 的 影响」：gold `(s8x2 / 影响-01 :ARG0 (s8c / country … "中国") :ARG1 (s8x12 / 工艺 …) :mod (s8x14 / 很大) …)`；输出 `(s8e / 受到-01 :ARG0 (s8j / 工艺 …) :ARG1 (s8f / 影响-01 …) :mod (s8y2 / 也) …)`。
- zh-0026 s5：gold 以 `会面-01` 为根、`:ARG1-of (s5x2 / 视为-01 …)`；输出以 `视-01` 为根、`:ARG1 (s5h / 举行-01 … :ARG1 (s5m / 会面 …))`。
笔记有涉及（事件名词清单、去掉 进行、保留 予以/发动），但都是词表，测试里的词不在表上；而且 gold 自己时留时删（进行-01 保留 8/10，展开、受到 被删）。这类靠规则只能修掉一部分，取舍取决于具体句子和标注者。

**2. 概念和实体类型（约 10%，其中相当一部分是对齐噪声）。**
- zh-0029 s2 上海：gold `country-region`，输出 `city`；月球：gold `planet`，输出 `moon` 或普通节点；zh-0035 s25 Facebook：gold `company`，输出 p1r1 `product`。
- zh-0026 s17：gold `(s17x3 / 北屏风)`，输出 `(s17p / 屏风 :mod (s17b / 北))`；zh-0026 s14：gold `(s14x3 / 东大厅 …)`，输出 `(s14d / 大厅 :mod (s14dd / 东) …)`（输入里是两个词，gold 合并了）。
- zh-0030 s2：gold `(s2x3 / 字样 :name (s2x4 / name :op1 "京" :op2 "备" :op3 "1CP"))`，输出 `(s2x / 字样 :mod (s2k / 京1CP备))`。
笔记的实体类型清单被遵循，但测试里的实体基本不在清单上；类型选择需要世界知识，gold 也不稳定（台湾有三种类型）。

**3. 义项（9%）。**
常见的是 晒-04/晒-01、恢复-01/恢复-02（两个方向都有）、清楚-01/清楚-02、立定-02/立定-01、提供-02/提供-01；还有 gold 写 `-00` 而词典有条目的（横穿-00、试图-00、变-00），以及反过来的（可想而知-01 对 可想而知-00）。查词典的规则被部分遵循（第 12 条），剩下的差异多数来自 gold 的选择，规则修不了，只能靠逐词记录，而逐词记录在新文档上的命中率很低（见 e 类统计）。

**4. 核心角色（核心↔核心约 130 处/run；核心↔非核心 311 处）。**
- zh-0024 s20「现身 于 中国 浙江省 杭州市」：gold `:place (s20l / city … "杭州" …)`，输出 `:ARG1 (s20c / city … "杭州" …)`。
- zh-0031 s3：gold `(s3x2 / 受损-01 :ARG1 (s3x9 / 建筑物 …))`，输出 `(s3e / 受损-01 :ARG0 (s3j / 建筑物 …))`。
- zh-0031 s9：导致-01 写成 `:ARG1 … :ARG2 …`（笔记所致，见第 34 条）。
- zh-0028 s2：p2r1 把 它 写成 `:ARG2`，p1r1 写 `:ARG0`（gold `:ARG0`）——同一句两个 run 不同。
笔记只记了个别动词的角色，且有记错方向的；这类要靠义项框架本身，写规则帮助有限。

**5. 非核心角色和挂接（约 445 处/run，最大的一类）。**
最常见的混淆：`:mod`↔`:manner`（21 处/run）、`:temporal`↔`:mod`（20）、`:mod`→`:quant`（15）、`:mod`→`:topic`（14）、`:possessor` 多用（每 run 100 次，gold 69 次）、`:place` 少用（127 对 167）。
- zh-0022 s8：gold `(s8x12 / 工艺 :mod (s8x13 / 玳瑁) …)`，输出 `(s8j / 工艺 :topic s8d …)`（笔记“领域或种类的修饰名词用 `:topic`”被遵循，gold 用 `:mod`）。
- zh-0021 s4：gold `(s4x5 / 大洋洲 :place (s4x6 / 东部))`，输出 `(s4e / 东部 :part (s4o / continent … "大洋洲"))`（笔记“X 南部 的 Y → `(南部 :part …)`”）。
- zh-0033 s2：gold `:mod (s2x2 / 纷纷)`，输出 `:manner (s2m / 纷纷)`（笔记把 纷纷 列在“`:manner` or `:mod`”）。
- zh-0034 s6：gold `:manner (s6x4 / 随即)`，输出 `:temporal (s6f / 随即)`（笔记：随即 → `:temporal`）。
这些地方笔记有规定而且被遵循，是测试 gold 和练习 gold 的选择不同。规则能统一模型的写法，但无法对齐一个本身不统一的 gold。

**6. 抽象谓词的结构。**
- zh-0035 s4「主题 是 “ 恢复 信心 ”」：gold `(s4h1 / have-topic-91 … :ARG2 (s4x2 / 恢复-01 …) :ARG1 (s4c / ceremony …))`，输出 `(s4i / identity-91 :ARG1 (s4t / 主题 :possessor (s4d / 典礼 …)) :ARG2 (s4r / 恢复-01 …))`。
- zh-0028 s6：gold `(and :op1 (exist-91 …) :op2 (identity-91 :mod (分别) …))` 两个并列小句，输出把 identity-91 嵌在 接口 下（照笔记的“此 游戏 有 两个 结局 ， 分别 是 A 和 B”模板）。
- zh-0036 s9、zh-0029 s5：gold contrast-91，输出 but-91；zh-0032 s6 反过来（gold `and`，输出 contrast-91）。
- gold 里有而输出从不产生的：have-result-91（8）、have-example-91（4）、say-91（3）、have-topic-91。
笔记覆盖了 identity-91、exist-91/have-91、but-91/contrast-91，被遵循；剩下的是笔记没见过的抽象谓词和 gold 的两可选择。

**7. aspect（34% 不同，几乎没有改善）。**
主要方向（每 run）：gold state → 输出 performance 47、→ process 26；performance → state 24、→ process 17；activity → performance 17、→ process 11；habitual → process 11。gold 的 `activity` 模型几乎不写（召回 2%），`habitual` 召回 18%；模型的 `process` 只有 9% 与 gold 一致。
- zh-0024 s17：gold `(s17x3 / 改革-01 … :aspect habitual …)`，输出 `(s17k / 改革-01 … :aspect process)`。
- zh-0035 s13：gold `(s13x / 开始-01 :aspect state …)`，输出 `:aspect performance`。
- zh-0033 s11：gold `调查-01 … :aspect process`，输出 `performance`。
笔记在这里是有害的：对照的问题是多写 `activity`（每 run 约 100 次），笔记把它压掉了，却换成了多写 `process`。gold 自己也难以用规则概括（开始-01 标 state，置办-01 标 performance）。

**8. polarity 和情态强度（强度不同 12%，polarity 约 37 处/run）。**
- zh-0024 s3「不 清楚 其 是否 会 … 离开」：gold `(author :partial-negative s3x) (author :neutral-negative s3c)`，输出 `(author :full-negative s3q) (author :neutral-affirmative s3l)`。
- zh-0033 s2「担心 … 实为 炸弹」：gold `(author :full-affirmative s2i2)`，输出 `(author :neutral-affirmative s2i)`。
- zh-0030 s6「不 可能 … 马马虎虎」：gold 把 `可能-01`、`会-02` 建成节点并在其上写 `:polarity -`，输出把 polarity 写在 `马马虎虎-00`、`含糊-01` 上。
最多的混淆是 full-affirmative ↔ neutral-affirmative（两个方向各约 10 处/run）和 gold partial-affirmative → 输出 neutral-affirmative（10 处）。后者是笔记“never partial-affirmative”直接造成的。

**9. 时间关系（缺口最大）。**
- 锚点：gold 给了 DCT 关系的事件有 39% 在输出里没有 DCT 关系；反过来输出每 run 多出 144 个 gold 没有的 DCT 锚点。模型按笔记“每句主事件挂 DCT”去写，而 gold 常常只锚一个事件，其余用句内链。
- 句内事件对：gold 每个 run 等价 407 对，输出只写 187 对，其中和 gold 同一对的 57 对，关系也相同的 30 对。
- 方向：zh-0034 s6「吹熄 … 后 ， … 熄灭」gold `(s6x1 :after s6x)`（吹熄在前），输出 `(s6a :after s6h)`（按笔记自己的定义读是“吹熄晚于熄灭”，反了）；zh-0027 s6 输出 `(s6j :before s6y)`（拘留 → 逮捕）也和笔记定义相反。同样的“X 后 Y”在 zh-0024 s20 又写对了 `(s20x :before s20e)`。每 run 约 18 对是“同一对事件、次序颠倒”。
- zh-0027 s6 gold：`(s6x :overlap s6x1) (s6x1 :after s6x3) (s6x3 :after s6x5) (s6x5 :before s6x11) (s6x11 :after s6x8)`；输出：`(document-creation-time :before s6h) (s6h :before s6s) (document-creation-time :before s6j) (s6j :before s6y)`。
笔记有规则（方向定义、句内排序、date `:contained`），格式部分被遵循（DCT :after、跨句链都降下来了），但“句内每对相邻事件都要连”没有做到，方向仍然不稳。方向是可以用规则修的；该连哪些对，gold 没有可归纳的标准（zh-0030 整篇 0 条时间关系，zh-0026 110 条）。

**10. modal 依存。**
conceiver 的错误从 93 处降到 31 处/run。剩下的：
- 该有说话人而没有：zh-0032 s3 gold `(author :full-affirmative s3i2) (s3i2 :full-negative s3x11)`（岸田“不知道”），输出全部挂 author。
- 说话人对了、强度不对：zh-0033 s7 gold `(s7x2 :full-affirmative s7x3)`，输出 `(s7x :partial-affirmative s7c)`（笔记的“传闻 → 来源实体 + partial-affirmative”）。
- 事件当 conceiver 仍有 48 句次（6 run 合计），多是 `:unspecified`：zh-0024 s5 `(s5n :unspecified s5o)`（“需 观察”）。
- gold 给名词节点也写 modal（zh-0029 s3 `(author :full-affirmative s3x4)`，s3x4 是 网友），这是“输出缺 modal 三元组 20%”的一部分来源。
何时引入说话人，测试 gold 是 14/50，没有明显的体裁规律；笔记的一刀切规则命中了多数、必然错少数。

**11. coref。**
gold 链接的召回 40%。漏掉的主要是事件同指和指代性名词：zh-0029 s5 gold `(s4x3 :same-event s5x8)`（“此 事”指上一句的事件），p1r1 没有；zh-0035 s4 gold `(s1x16 :same-event s4c)`，输出 `(s1d :same-entity s4d)`（类型不同）。gold 里 same-event 占 37%（25/68），输出只占 13%。模型多出的链接（每 run 约 240 条对 gold 68 条）无法判对错。笔记要求“都连成链”，被遵循；需要理解文本才能补上的是事件同指。

**12. gold 自身的问题和不一致。**
- 非常规概念和写法：`(s3p / pronoun :refer-person "3rd" …)`（zh-0024 s3）、`(s1d2 / date-quantity …)`（zh-0021 s1）、名字写成节点 `:op1 (s9x / 马云)`（zh-0024）、`(s22x / 说 …)` 和 `(s9x1 / 强调 …)` 没有义项号、`(s9x9 / 蔓延-迅速)`、`:unit "名"`。
- 结构破损：zh-0034 s10 `(s10x1 / 排 … :ARG1-of (s10h / have-91) :ARG2 (s10a / and …) :quant 44) :op1 (s10x2 / 金) :quant 49)`，`:quant`、`:op1` 挂错了层。
- 篇章层缺失：zh-0030 全篇没有时间关系；zh-0024 s9 没有任何 temporal 和 modal 三元组；zh-0021、zh-0030 没有 coref。
- 同一现象多种写法：政府（三种）、台湾（三种类型）、但（but-91/contrast-91）、最（三种）、首次（三种）、情态动词（建节点或不建）、图内 `:modal-strength`（只有 zh-0036）。
这一类不是模型能改的，也限制了任何笔记在测试集上能达到的上限。

## 小结

1. 被遵循得最好的是格式禁令和“换一个标签”的惯例：图内 `:modal-strength`、`:poss`、裸值、`multi-sentence`、`more-than` 等全部清零，`individual-person` 668/668，但 → but-91 137/144，职务 → have-org-role-91，副词和量词保留。这些在对照里几乎为 0，行为变化完全来自笔记。
2. 带体裁条件的规则里，简单的能判断对（拆 X者 只限故事，68/72 正确地没用），复杂的不行（因为/由于 按新闻和百科分写法，结果离 gold 更远）。
3. 没被遵循的主要是三种：要逐个谓词执行的操作要求（`-00` 仍有 155 个没查就写）、和词典查询结果冲突的义项记录（提供-02 2/24）、触发词不在列举里的词表（英语 1/12）。
4. 模型会把模板推广到不该用的地方：`process` 精确率只有 9%，“约”被写成 `左右`，让-02 用到祈使句，`present-reference` 用到所有百科陈述。
5. 42 条里测试 gold 一致同意的只有 8 条，18 条是 gold 自身不一致，16 条与测试 gold 相反（是否、present-reference、导致 的角色、进行、关键词、二人、Twitter 等）。记录个案的 e 类 140 行里只有约 4 成在测试集有触发词，抽查的 11 条里 8 条对测试 gold 是错的。
6. 笔记修掉的是漏节点（34% → 11%）、义项（16% → 9%）、conceiver（14% → 4%）和格式；aspect（34%）、角色（36%）、时间关系（句内事件对只对上 7%）基本没动。
7. 残余错误里，可以靠规则再修的是时间关系的方向和 `process` 的滥用；需要理解具体文本的是事件取舍、挂接、说话人何时作 conceiver、事件同指；其余受限于 gold 本身不统一。
8. 没能核对的：`-00` 是否真的不在 PropBank（不能调用工具）；coref 里模型多出的链接的对错；量级表依赖词对齐，只能看量级；“gold 是否同意”用的是正则，个别句子可能判错。
