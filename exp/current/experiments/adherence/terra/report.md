# GPT-6.1 terra：笔记有没有被照做，照做之后还错在哪里

标注模型 GPT-6.1 terra，反思模型 GPT-6.2 astra。笔记：`experiments/full-gpt-terra/reflection2/diff-n527/r3-git/notes.md`（362 行，约 14.4 万字符，第 3 轮行编辑）。有笔记的输出：`runs/n-diff-n527-r3-git`，6 轮；对照：`runs/r0-spec-pb-search`，6 轮；15 篇中文测试文档，共 236 句，两种条件下 6 轮全部完整（每篇句数都对，只有 1 个句图 penman 解析不了：有笔记 p2r1 zh-0030 的一句）。分数仅作参照（scores.md 的 zh 部分）：对照 comp 39.6 → 有笔记 45.4；sent 42.1 → 47.7，modal 53.7 → 61.4，temporal 19.8 → 21.5，coref 5.9 → 8.8。

## 方法和局限

- 所有计数由本目录下的脚本得出（`common.py`、`lib2.py`、`b1.py`–`b15.py`、`diff.py`、`trig.py`；用 `run.sh <脚本>` 以 `python3 -I` 运行）。没有调用任何模型，没有改仓库和归档。
- "出现处"按测试句子的词（`Words:`）或输出图里的概念/角色定位；n/N 是"出现处 × 6 轮"里输出符合笔记写法的次数。gold 一栏是同一批出现处里 gold 这样标的比例。
- 需要把模型节点和 gold 节点对上的统计（aspect、义项、modal、temporal、角色）用"同一句内词形唯一的概念"对齐，能对上的约占 gold 节点的 55%（2629/4785，p1r1）；没对上的节点不进入这些比例。跨句的 temporal 链接和大部分 coref 因此只能给下限。
- 每条笔记往往一行里写好几件事；下面的"笔记行"是我选来检验的那一句，L 后面是 notes.md 的行号。
- 样本小的条目（19、23、24、25、33）在表里标了句数。第 6、13、29 条的触发判断带人工成分。

## Part 1　逐条遵循情况

### 笔记的构成（362 行）

按阅读估计，并用关键词脚本核对过量级（脚本给出 a 2、b 95、c 64、d 30、e 171；很多行同时属于两层）：

| 层 | 内容 | 约多少行 |
|---|---|---|
| (a) 格式/良构 | 紧凑格式、变量、文档三元组的 ID 检查 | 约 3 行（L1、L188，L37 的后半） |
| (b) 全语料惯例和标签偏好 | 人名类型、量词、小词、but-91、地名挂法、aspect 的一般原则 | 约 65 行 |
| (c) 抽象谓词/构式的结构模板 | identity-91、have-reason-91、have-degree-91、include/包括、等 | 约 95 行 |
| (d) 篇章默认（modal、temporal、coref） | author 优先、DCT 锚定、指代链 | 约 40 行 |
| (e) 记录下来的词汇个案 | 某个词的义项和论元、某个实体的类型、某个短语的模板 | 约 160 行 |

(e) 层的触发在测试集里出现多少：

- 笔记里点名的义项共 607 个（576 个词）；词形在测试文本里作为一个词出现的有 186 个义项（166 个词），31%。
- (e) 类行里出现的 2 字以上中文串共 1900 个，在测试文本里能找到的 505 个（27%），绝大多数是"表示、进行、包括、政府"这类通用词。
- 全部 362 行中，含有 3 字以上且在测试文本里出现的中文串的只有 28 行（8%）；其中真正是"同一个构式再次出现"的，我核对到的只有：中国政府（L38）、简称（L74）、据…报道（L95）、是否（L95）、括号里的外文人名（L64）、钟点（L170）、恢复（L238）、负责人（L8）。练习文档的题材（游戏说明、剧情梗概、牌坊、电视台、军乐指挥、时装节目）在测试集（日食、玳瑁、载人航天、马云、习马会、跨性别者、显示器、提货券、12306、山火、福岛、传呼机爆炸、残奥、就职典礼、买房评论）里没有重复。
- 所以 (e) 层约 160 行里，绝大部分在测试集上没有机会被"照做"；它们能起作用的只是其中顺带写出的通用做法。

下面选了 33 条：a 2 条、b 12 条、c 6 条、d 5 条、e 6 条（含 1 条汇总），外加 2 条专门看过度应用（13、18）。

### 总表

| 编号 | 层 | 笔记行（缩写） | 出现处 | 有笔记 n/N | 对照 n/N | 与 gold 一致？ | 结论 |
|---|---|---|---|---|---|---|---|
| 1 | a | L170/L30/L278: "both 22:33 and 22点33分 give `:time (h / h22m33)` inside date-entity, not a quot… | 7 个钟点表达式（zh-0026 s11/s19/s30 等）×6 轮 = 42 | 42/42 | 0/42 | 不一致/混合 | 遵循；形式与 gold 部分一致（gold 自身不统一） |
| 2 | a | L36/L82/L37: "Use reentrancy, not document triples, for same-sentence sharing" / "Reject same-… | 全部 coref 三元组（有笔记 1658，对照 2312，6 轮合计） | 1583/1658 | 2251/2312 | 否 | 未遵循（违例没有减少）；且 gold 自己有同句 coref |
| 3 | b | L26/L41/L188: "Do not drop classifiers … Put number and unit on the counted head" / "units … a… | 65 句里 85 处"数词/指示词+量词" ×6 = 510 | 377/510 | 21/510 | 是 | 遵循且正确 |
| 4 | b | L139/L88: "Put the classifier inside an ordinal: 第十一季 is `:ord (ordinal-entity :value 11 :unit… | 15 句含"第N+量词" ×6 = 90 | 83/90 | 2/90 | 不一致/混合 | 遵循；gold 约一半这样标 |
| 5 | b | L2/L337: "Named individuals often use individual-person …" / "use `individual-person :name …` … | 带 :name 的人物节点，约 111 个/轮 ×6 = 670 | 560/670 | 0/665 | 是 | 遵循且正确 |
| 6 | b | L337/L349: "Use `person` with person/number for standalone 他、她、我们, not `individual-person`" / … | 含 他/他们 的 14 句 ×6 = 84 | 32/84 | 12/84 | 不一致/混合 | 部分遵循（其余多为句内复用节点，笔记也允许） |
| 7 | b | L22/L328: "Do not lose sentence-initial 可是、但是、但. Chinese release graphs frequently use `but-91… | 23 句含"但" ×6 = 138 | 121/138 | 0/138 | 不一致/混合 | 遵循；gold 不一致（12 句 but-91，9 句 contrast-91） |
| 8 | c | L5/L6/L99/L348: "Test what 是 introduces. A title equated with a qualified class can root at id… | 72 句含 是/为 ×6 = 432 | 273/432 | 65/432 | 是 | 遵循且正确（少数 gold 用 是-01） |
| 9 | b | L7: "Older Chinese graphs spell this `have-rel-role-91` with the same ARG1/2/3 pattern; use th… | 职务/亲属关系节点，有笔记 37.7 个/轮 | 226/226 | 135/135 | 否 | 遵循，但标签与测试 gold 多数不符（gold 29 处 -91，8 处 -92） |
| 10 | b | L25: "Keep meaningful 此、该、那、分别、另、还、亦、更、共、已、便、幸好、却、则 and temporal 最终、随即、之后…" | 都/也/还/已/已经/仍然/曾/又/才/甚至/均 共 90 句次 ×6 = 540 | 399/540 | 7/540 | 不一致/混合 | 遵循；gold 约一半保留 |
| 11 | b | L19/L58/L133/L333: "Keep lexical 让-02、需要-02、控制-01, not just a modal strength on their compleme… | 能/能够/可以/可/应/应该/会/要 共 36 句次 ×6 = 216 | 12/216 | 0/216 | 不一致/混合 | 未遵循（没有从 须/可以不必 推广到其他情态词） |
| 12 | b | L29/L48: "Preserve time and place operators at sentence level … `进入后 → 后 :op1 进入-01`" / "`V时 →… | 23 句含"后" ×6 = 138（另：以来 4 句、时 16 句） | 127/138 | 0/138 | 是 | 遵循且正确 |
| 13 | b | L29: "下、中、上、附近、周围 often take the landmark as `:op1`"（L353 又说 "don't make 上 a modifier of every… | 上 16 句、下 8 句、内 5 句、中 23 句 ×6 = 312 | 129/312 | 0/312 | 否 | 遵循，但对测试 gold 是错的（过度应用） |
| 14 | b | L171/L4: "Ask whether a geographical word locates a common head: 美国歌手、曼彻斯特居民… favor :place" / … | 词形中心语下挂地名实体，约 76 处/轮 ×6 = 455 | 400/455 | 122/396 | 是 | 遵循且正确 |
| 15 | e | L38: "中国政府、地方政府 and 美国/旧金山铸币局 can have government-organization named 政府 or 铸币局, with geographi… | 13 句含"政府" ×6 = 78 | 43/78 | 0/78 | 不一致/混合 | 遵循；测试 gold 多数不这样标（3/13 具名，8/13 词形 政府） |
| 16 | b | L12/L13: "Do not turn 遇到 into 遇上, 杀掉 into 杀, 回到 into 回, 拍到 into 拍 or 举办 into 举行" / "Preserve t… | 带义项号的谓词，约 947 个/轮 | 5591/5685 | 5115/5302 | 是 | 部分遵循（替换减半，未消失） |
| 17 | c | L23/L102/L125: "因此 joining two overt clauses can be `have-reason-91` with result ARG1, reason … | 7 句含 因此/所以/故/于是 ×6 = 42（另 12 句含 因为/由于/因） | 23/42 | 4/42 | 否 | 遵循，但与测试 gold 不符（gold 用 :cause / have-cause-91 / have-result-91） |
| 18 | c | L28/L173/L27: "`have-degree-91` characterizes 销量 ARG1, with 高 ARG2 and … ARG3" / "最高掌权者 … char… | 11 句含"最X"（不含 最近/最后）×6 = 66 | 48/66 | 10/66 | 否 | 遵循，但对测试 gold 是过度应用（gold 2/11） |
| 19 | c | L30/L34: "explicit 若…将… calls for have-condition-91 (result ARG1, condition ARG2)" | 3 句含 如果/若（zh-0021 s2、zh-0030 s5、s9）×6 = 18 | 18/18 | 0/18 | 是 | 遵循且正确（样本小） |
| 20 | c | L10: "Use 包括-01 for a lexical inclusion assertion (whole ARG0, included items ARG1), `include-… | 10 句含"包括" ×6 = 60 | 53/60 | 38/60 | 是 | 遵循且正确 |
| 21 | c | L9/L42/L128/L248: "A、B等科技巨擎 is 巨擎 :example and(A,B)" / "can retain 等 as the last op" | 10 句含 等/等等 ×6 = 60 | 54/60 | 26/60 | 不一致/混合 | 遵循；:example 与 gold 大体一致，"等"作 op 多数与 gold 不符 |
| 22 | c | L95/L263: "For 调查是否P use 调查-01 ARG1 (truth-value :polarity-of P), not :mode interrogative on P… | 5 句含"是否"（zh-0024 s3/s5/s15、zh-0029 s17、zh-0033 s6）×6 = 30 | 30/30 | 0/30 | 否 | 遵循，但与这 5 句的 gold 都不符（gold 用 :polarity amr-unknown / :mode interrogative） |
| 23 | e | L95: "据X报告P can root at 报告-01 (X ARG0, P ARG1)" （L181: "In ‘BBC报道称…’ try 称-02 ARG0 (报道-01 …)"） | 1 句真正的"据 X 报道，P"（zh-0030 s1）×6 | 6/6 | 4/6 | 否 | 遵循（对照本来就多这样写）；gold 这句用 根据-01 |
| 24 | e | L74: "overt ‘简称X’: 简称-01 takes the named institution ARG1 and short form ARG2, aspect state" | 1 句（zh-0022 s1 "简称 玳"）×6 | 6/6 | 1/6 | 是 | 遵循且正确（样本 1 句） |
| 25 | e | L64: "A parenthetical original-language personal name can be a second named person joined by i… | 1 句（zh-0033 s4 "纳斯鲁拉（Hassan Nasrallah）"）×6 | 6/6 | 0/6 | 是 | 遵循且正确（样本 1 句；人物类型仍与 gold 不同） |
| 26 | d | L33/L82/L96/L167/L263: "start with author for both report and described predicates" / "test au… | 全部 modal 三元组（不含 root），约 1143 条/轮 | 6707/6857 | 4642/6022 | 不一致/混合 | 遵循；对 94% 的事件正确，对 gold 标了说话人的那部分是错的 |
| 27 | d | L148/L333: "do not mechanically duplicate these judgments on sentence nodes" / "puts partial-a… | 全部 1416 句（236×6） | 1410/1416 | 1258/1416 | 不一致/混合 | 遵循；对 14 篇正确，对 zh-0036 是错的（gold 不一致） |
| 28 | d | L116/L335/L362: "Keep a last-mention pointer … emit `(previous :same-entity current)` … do NOT… | coref 三元组的源节点，有笔记 268 个/轮 | 1564/1608 | 1042/1319 | 是 | 遵循；形式与 gold 一致，但不提高命中 |
| 29 | d | L36/L82/L96/L218: "Prioritize resolving anaphors over building an exhaustive repeated-name ind… | 全文 coref：gold 68 条；按 gold 链接算 68×2 轮（p1r1、p2r2） | 29/136 | 28/136 | 是 | 部分遵循（数量减 28%，仍是 gold 的 4 倍；命中没变） |
| 30 | d | L35/L50/L81/L185/L346: "For temporal parents test the main event itself against DCT" / "test (… | gold 中 DCT→事件 且事件可对齐的链接，约 171 条/轮 ×6 = 1024 | 340/1024 | 319/944 | 不一致/混合 | 基本未生效（与 gold 的 DCT 链接一致率 33% 对 34%） |
| 31 | b | L31/L49/L59: "Aspect describes the event as construed … Reserve habitual for genuine repetitio… | gold 带 :aspect 且可按唯一词形对齐的谓词，约 653 个/轮 ×6 = 3917 | 2419/3917 | 1938/3617 | 是 | 部分遵循（一致率 54%→62%，出现新的系统偏差 process） |
| 32 | e | 全部词汇条目里点名的义项（如 L14 "协助-02 …; 邀请-01 …; 提供-01 … differs from 提供-02"），共 607 个不同义项 | 其中 186 个义项（166 个词）的词形出现在测试文本里，510 句次 ×6 = 3060 | 1669/3060 | 1407/3060 | 是 | 大部分对照本来就对；笔记只带来约 +7 个百分点 |
| 33 | e | L238/L77: "A service that resumes is 恢复-01 (release: 服务-01 ARG1), distinct from an agent resto… | 7 句含"恢复" ×6 = 42（按与 gold 义项一致计） | 10/42 | 18/42 | 不一致/混合 | 笔记被应用得不稳定，结果比对照差（gold 也不一致） |
### 逐条说明和例子

**1（a）** 有笔记时 42/42 个 `:time` 都写成带变量的 `hNNmNN` 节点，对照组 42/42 都是带引号的 `"16:03"`。gold 在这 15 篇里自己不统一：`"h7m15"`（字符串）、`(h / h4m3)`（节点、不补零、不换算 24 小时制）、`"h4"` 都有。所以"节点而非字符串"这一半对上了一部分，补零和把"下午 4 时"换算成 16 则对不上 gold。

- 笔记：L170/L30/L278: "both 22:33 and 22点33分 give `:time (h / h22m33)` inside date-entity, not a quoted string"
- 例：zh-0026 s19
  - 有笔记：`:time (s19time / h16m03)`
  - 对照：`:time "16:03"`
  - gold：`:time (s19h / h4m3)`

**2（a）** "遵循"这里按"跨句的 coref 三元组占比"算。同句 coref 三元组有笔记 12.5 条/轮（75/1658=4.5%），对照 10.2 条/轮（61/2312=2.6%），没有减少；自链接两边都接近 0。反而有笔记时出现了指向不存在变量的文档三元组（6 轮共 29 处：temporal 12、modal 11、coref 6），对照为 0——笔记要求"verify each document ID"，但长 ID（如 s9merchant、s17truth）更容易写错。gold 自己有 11/68 条同句 coref，所以这条笔记对测试 gold 也不完全成立。

- 笔记：L36/L82/L37: "Use reentrancy, not document triples, for same-sentence sharing" / "Reject same-sentence triples, self-links" / "verify each document ID against its actual node"
- 例：zh-0026 s3
  - 有笔记：`(s3m :same-event s3m2)   [两个都是 会面-01，同一句]`
  - 对照：`（对照同样有同句三元组，10.2 条/轮）`
  - gold：`gold 例：zh-0023 s5 (s5i :same-entity s5w)，同句`

**3（b）** 行为变化最大的条目之一：量词写成 `:unit` 节点从 4% 升到 74%，gold 是 58/85（68%）。全语料 `:unit` 边数 53→142/轮，gold 144。没跟上的主要是"这 种/该 名/各 种"这类指示词+量词（模型有时写成整词 `各种`），gold 在这些地方也不统一。

- 笔记：L26/L41/L188: "Do not drop classifiers … Put number and unit on the counted head" / "units … are normally nodes `(u / 种)`"
- 例：zh-0028 s2
  - 有笔记：`(s2j / 接口 :quant 2 :unit (s2u / 种) …)`
  - 对照：`(s2j / 接口 :quant 2 :mod (s2a / and …))`
  - gold：`(s2x3 / 接口 … :quant 2 :unit (s2x4 / 种))`

**4（b）** 带 `:unit` 的 ordinal-entity：有笔记 24.0/轮（共 29.0 个 ordinal-entity），对照 1.2/轮（共 30.7），gold 13/18。按句子算 gold 只有 6/15 句这样标：其余的 gold 用整词（`第二天`、`首`）或像本例那样把 `:value` 挂错了位置（gold 的笔误）。zh-0035 s1 的"第 47 任""第 60 届""第二 次"三处 gold 都带 `:unit`，模型也都对。

- 笔记：L139/L88: "Put the classifier inside an ordinal: 第十一季 is `:ord (ordinal-entity :value 11 :unit 季)`"
- 例：zh-0024 s2
  - 有笔记：`(s2cf / 确认-01 … :ord (s2ord / ordinal-entity :value 1 :unit (s2u / 次)))`
  - 对照：`(s2c2 / 确认-01 … :ord (s2o / ordinal-entity :value 1))`
  - gold：`(s2x13 / 确认-01 :ord (s2o / ordinal-entity) :value (s2x15 / 1) …)`

**5（b）** 对照组从不用 `individual-person`（0/665），有笔记时 84%，gold 92/111（83%）。剩下的 `person :name` 集中在讲话人/神职类（笔记 L64 "`person :name` is common for named clergy and public speakers"），例如 zh-0033 的 纳斯鲁拉、zh-0034 的 埃斯坦盖 六轮都是 `person`；gold 里 纳斯鲁拉 是 `individual-person`，埃斯坦盖 是 `person`。也就是说两条笔记互相竞争，模型按"讲话人"那条走，一对一错。

- 笔记：L2/L337: "Named individuals often use individual-person …" / "use `individual-person :name …` for a named singer, immigrant …"
- 例：zh-0024 s9
  - 有笔记：`(s9p / individual-person :name (s9n / name :op1 "马云"))`
  - 对照：`(s9p / person :name (s9n / name :op1 "马云"))`
  - gold：`(s9i3 / individual-person :name (s9n / name :op1 (s9x / 马云)))`

**6（b）** 有笔记时带 `:refer-person` 的节点 36.3/轮（对照 19.0，gold 18），多出来的主要是 `thing :refer-person 3rd`（19.0/轮，对照 4.2）——笔记 L359/L321 的 "`thing` (3rd singular)" 被用到了 这/它/其 上，gold 里只有少数这样标（gold 更常用词形节点 `其`、`它`、`这`，例如 zh-0034 s4 `:ARG0 (s4x4 / 这)`，模型写 `(s4t / thing :refer-person 3rd :refer-number singular :mod (s4z / 这))`）。他/他们 没写成代词节点的 52 处基本是直接复用了前面的具名节点或漏掉。

- 笔记：L337/L349: "Use `person` with person/number for standalone 他、她、我们, not `individual-person`" / "standalone 他们 → `person :refer-person 3rd :refer-number plural`"
- 例：zh-0024 s3
  - 有笔记：`(s3p / person :refer-person 3rd :refer-number singular)`
  - 对照：`(s3p / person :refer-person 3rd :refer-number singular)`
  - gold：`(s3p / pronoun :refer-person "3rd" :refer-number singular)`

**7（b）** `but-91` 不在规范里，对照组一次都不用（它用 `and-contrast` 83/138）；有笔记后 88% 的"但"句用 `but-91`。gold 在这 15 篇里 23 句中 12 句是 `but-91`、9 句是 `contrast-91`（如 zh-0034 s2、zh-0029 s17），另 2 句直接丢掉了"但"（zh-0024 s3）。全语料 `contrast-91`：gold 13，有笔记 1.7/轮。所以这条笔记把一种标法换成了另一种，对一半、错一半，错的那一半任何规则都没法从文本判断。过度应用见 Part 1 末尾（"而"→but-91）。

- 笔记：L22/L328: "Do not lose sentence-initial 可是、但是、但. Chinese release graphs frequently use `but-91` with just the expressed clause (often ARG1, also attested ARG2)"
- 例：zh-0027 s1
  - 有笔记：`(s1b / but-91 :ARG1 (s1s / 自杀-01 …) :ARG2 (s1j / 结束-01 … :polarity - …))`
  - 对照：`(s1a / and-contrast :op1 (s1s / 自杀-01 …) :op2 (s1e / 结束-01 … :polarity - …))`
  - gold：`(s1b / but-91 :ARG1 (s1x / 自杀-01 …) :ARG2 (s1x2 / 结束-01 … :polarity -))`

**8（c）** 全语料 `identity-91`：gold 86，有笔记 82.7/轮，对照 12.8/轮；对照组把"是"写成 `have-role-91`（14.0/轮）或 `have-mod-91`（20.5/轮），gold 这两个几乎不用（2 和 3）。gold 有 3 句用词形 `是-01`（zh-0034 s4 `(s4x2 / 是-01 … :ARG0 (s4x4 / 这))`），模型在那里仍写 `identity-91`。

- 笔记：L5/L6/L99/L348: "Test what 是 introduces. A title equated with a qualified class can root at identity-91" / "try identity-91 alone: ARG1 named X, ARG2 counted Y"
- 例：zh-0024 s9
  - 有笔记：`(s9id / identity-91 :ARG1 (s9p / individual-person …) :ARG2 (s9merchant / 商人 …) :temporal (s9once / 曾) :aspect state)`
  - 对照：`(s9i / include-91 :ARG1 (s9p / person …) :ARG2 (s9s / 商人 …) :ARG3 1 :aspect state)`
  - gold：`(s9i2 / identity-91 :ARG1 (s9i3 / individual-person …) :ARG2 (s9x2 / 商人 …) :aspect state)`

**9（b）** 反思模型在练习集里看到了 -91 的写法，但笔记明确让标注模型用规范的 -92；标注模型两种条件下都只写 -92。测试 gold 是 `have-org-role-91` 25 次、`have-rel-role-91` 4 次、`have-org-role-92` 8 次。这是一条"按规范对、按 gold 错"的笔记，每次出现丢一个概念匹配。结构上有笔记后节点更多（32.2 对 20.2/轮，gold 33），即更常把"X 机构 Y 职"展开成关系节点，这一点与 gold 相符。

- 笔记：L7: "Older Chinese graphs spell this `have-rel-role-91` with the same ARG1/2/3 pattern; use the specification's current label" （L117/L308 同样写 have-org-role-92）
- 例：zh-0033 s4
  - 有笔记：`(s4o / have-org-role-92 :ARG1 (s4p / person …纳斯鲁拉) :ARG2 (s4h / armed-organization …"真主" "党") :ARG3 (s4l / 领袖) :aspect state)`
  - 对照：`(s4h / have-org-role-92 :ARG1 (s4p / person …) :ARG2 (s4z / armed-organization …) :ARG3 (s4l / 领袖) :aspect state)`
  - gold：`(s4h2 / have-org-role-91 :ARG3 (s4x20 / 领袖) :ARG2 (s4p / political-organization … "真主" "党"))`

**10（b）** 对照组几乎从不为这些副词建节点（7/540），有笔记后 74%。gold 是 44/90（49%）：都 6/12、也 10/26、已 5/11、已经 2/7、曾 5/8、又 1/4。所以大约一半是"对的新节点"，一半是 gold 没有的多余节点。"将""并"两边和 gold（将 6/18）都不建节点；"就"模型 6/90，gold 6/15。

- 笔记：L25: "Keep meaningful 此、该、那、分别、另、还、亦、更、共、已、便、幸好、却、则 and temporal 最终、随即、之后…"
- 例：zh-0028 s2
  - 有笔记：`(s2p / 配备-01 … :mod (s2m / 还) :aspect state)`
  - 对照：`(s2p / 配备-01 :ARG2 (s2t / thing …) :ARG1 (s2j / 接口 …) :aspect performance)`
  - gold：`(s2x1 / 配备-01 … :mod (s2x2 / 还) …)`

**11（b）** 笔记里的情态动词条目都绑在练习集的具体句子上（须、可以不必、宜提供）。测试集没有"须"；出现的 能 0/48、能够 0/12、可以 0/12、可 0/12、会 0/78、应 0/6，只有 应该 8/12、要 4/36、需 6/18（对照 0）。gold 是 能 4/8、可以 1/2、可 1/2、会 3/13、需 3/3、应该 0/2——gold 自己也不统一，但"需"是明确漏掉的（zh-0023 s1 gold `需-01`，p1r1 写成 `需要-01`，p2r2 才是 `需-01`）。

- 笔记：L19/L58/L133/L333: "Keep lexical 让-02、需要-02、控制-01, not just a modal strength on their complement" / "`可以-01` over `必-01`" / "overt 须 usually heads a state: `须-01 …`" / "stative 可-02"
- 例：zh-0022 s6
  - 有笔记：`（p1r1 句图里没有 能 节点）`
  - 对照：`（无 能 节点）`
  - gold：`(s6x25 / 能)、(s6x26 / 能) 两个节点`

**12（b）** 对照组从不保留"后"（0/138），有笔记 92%，gold 16/23。以来：24/24，gold 2/4。"时"：44/96，gold 5/16——这里笔记自相矛盾（L48 要 `时 :op1 V`，L351/L291 要 "try `main :temporal V` before inserting 时"），模型两种都写，gold 多数不建"时"节点。

- 笔记：L29/L48: "Preserve time and place operators at sentence level … `进入后 → 后 :op1 进入-01`" / "`V时 → 时 :op1 V`"
- 例：zh-0024 s3
  - 有笔记：`:temporal (s3after / 后 :op1 (s3e / 结束-01 :ARG1 (s3v / 访问-01 …) …))`
  - 对照：`:temporal (s3e / 结束-01 :ARG1 (s3v / 访问-01 …) …)`
  - gold：`:temporal (s3x6 / 后 :op1 (s3x2 / 结束-01 :ARG1 (s3x3 / 访问 …) …))`

**13（b）** 方位词写成 `X :op1 地标`：上 25/96（gold 0/16）、下 30/48（gold 1/8）、内 30/30（gold 1/5）、中 44/138（gold 6/23）。合计 gold 只有 8/52 句这样标。zh-0032 s2 "在 国际 原子能 机构 框架 下"：有笔记 `(s2x3 / 下 :op1 (s2k / 框架 …))`，gold 只有 `(s2x10 / 框架 :mod (s2i / international-organization …))`。这是从练习文档（游戏说明、牌坊）学来的局部写法，被原样搬到新闻里。

- 笔记：L29: "下、中、上、附近、周围 often take the landmark as `:op1`"（L353 又说 "don't make 上 a modifier of every landmark"）
- 例：zh-0029 s2
  - 有笔记：`:place (s2sh / 上 :op1 (s2wb / 微博))`
  - 对照：`:place (s2m / 微博)`
  - gold：`(s2x34 / 微博)   [gold 不建"上"]`

**14（b）** 地名修饰普通名词时用 `:place`：有笔记 88%，对照 31%（对照多用 `:mod` 30.0/轮、`:possessor` 11.5/轮），gold 68/86（79%）。全语料 `:place` 边 77→157/轮，gold 167；`:possessor` 118→79，gold 69。反例：zh-0029 s2 "上海 网友" gold 是 `:mod (s2c / country-region …)`，模型写 `:place (s2c / city …)`。

- 笔记：L171/L4: "Ask whether a geographical word locates a common head: 美国歌手、曼彻斯特居民… favor :place" / "A country modifying 当局、电视台、政府、警察 or 人 often attaches to the lexical head"
- 例：zh-0024 s9
  - 有笔记：`(s9merchant / 商人 :place (s9cn / country :name (s9nc / name :op1 "中国")) …)`
  - 对照：`(s9s / 商人 :mod (s9c / country :name (s9n2 / name :op1 "中国")) …)`
  - gold：`(s9x2 / 商人 … :place (s9c / country :name (s9n2 / name :op1 (s9x4 / 中国))) …)`

**15（e）** 一条词汇级笔记在测试集正好有触发。有笔记 43/78 写成 `government-organization :name "政府"`，对照 0/78。gold 13 句里只有 3 句这样标，8 句是词形 `政府 :place country`。同一篇 zh-0024 里 gold 前后也不一致：s12/s14/s17 是 `government-organization :name "政府" :place country`（与笔记完全一样），s4 是 `政府 :place country`，s5/s10/s15 是光杆 `政府`。

- 笔记：L38: "中国政府、地方政府 and 美国/旧金山铸币局 can have government-organization named 政府 or 铸币局, with geographical qualifier outside the name"
- 例：zh-0024 s1
  - 有笔记：`(s1g / government-organization :name (s1ng / name :op1 "政府") :place (s1cn / country :name …))`
  - 对照：`(s1g / 政府 :mod (s1c / country :name …))`
  - gold：`zh-0024 s4 同一短语：(s4x2 / 政府 :place (s4c / country :name (s4n / name :op1 (中国 …))))`

**16（b）** "遵循"按"谓词词形出现在原句里"算。词形不在原句中的谓词：有笔记 15.7 个/轮（1.7%），对照 31.2 个/轮（3.5%），gold 5 个。剩下的替换是同一类：问道→问-01、回道/回→回答-01、需→需要-01、达→达到-01、邀→邀请-01、买→购买-01。笔记只列了练习集里的那几对词，模型没有把它当成一般原则彻底执行。

- 笔记：L12/L13: "Do not turn 遇到 into 遇上, 杀掉 into 杀, 回到 into 回, 拍到 into 拍 or 举办 into 举行" / "Preserve the lexical perspective rather than substituting a near-synonym"
- 例：zh-0026 s21
  - 有笔记：`(s21q / 问-01 …) … (s21reply / 回答-01 :ARG0 s21ma …) … (s21reply2 / 回答-01 …)`
  - 对照：`(s21q / 问-01 …) … (s21reply / 说-01 …) … (s21reply2 / 说-01 …)`
  - gold：`(s21x4 / 问道-01 …) … (s21x6 / 回道-01 …) … (s21x8 / 回-02 …)`

**17（c）** 全语料：`have-reason-91` gold 1，有笔记 10.8/轮，对照 2.3/轮；`:cause` gold 21，有笔记 3.5，对照 6.2；`have-cause-91` gold 4、`have-result-91` gold 8（有笔记 0.2）。在"因为/由于/因"的 12 句里，有笔记 26/72 用 `have-reason-91`（gold 0/12，gold 是 `:cause` 8/12）。zh-0022 s9 "正是 由于…导致…" gold `(s9h / have-cause-91 :ARG1 (需求-01 …) :ARG2 (减少-01 …))`，模型保留 `导致-01`。笔记把因果关系推向了 gold 在这批文档里最少用的那个标签。

- 笔记：L23/L102/L125: "因此 joining two overt clauses can be `have-reason-91` with result ARG1, reason ARG2" / "因为/由于P所以Q … often gives have-cause-91"
- 例：zh-0022 s6
  - 有笔记：`(s6reason / have-reason-91 :ARG1 (s6h / have-91 …肉…物质…) :ARG2 (s6a2 / and :op1 (have-mod-91 …剧毒…) :op2 (致命-01 …)) :aspect state)`
  - 对照：`(s6h / have-reason-91 :ARG1 (s6p / have-91 …) :ARG2 (s6c / and …) :aspect state)`
  - gold：`(s6h / have-result-91 :ARG1 (s6a2 / and :op1 (剧毒-00 …) :op2 (致命-01 …)) :ARG2 (s6h3 / have-91 …))`

**18（c）** 全语料 `have-degree-91`：gold 4，有笔记 13.7/轮，对照 4.8/轮。本例是 gold 也用 have-degree-91 的少数句子，但 p1r1 把练习集里的 "高 ARG2" 原样搬过来，造出一个原文没有的"高"（"最直言不讳"里没有"高"）。其余句子 gold 保留整词：zh-0023 s8 `(s8x4 / 记录 :mod (s8x6 / 最高) …)`、zh-0028 s1 "最佳"、zh-0035 s5 "最高 气温"（模型 `(s5deg / have-degree-91 :ARG1 (s5x / 气温 …) :ARG2 (s5high / 高) :ARG3 (s5max / 最) :aspect state)`）。

- 笔记：L28/L173/L27: "`have-degree-91` characterizes 销量 ARG1, with 高 ARG2 and … ARG3" / "最高掌权者 … characterized by `have-degree-91` with 高 ARG2 and 最 ARG3"
- 例：zh-0024 s9
  - 有笔记：`(s9out / 直言不讳-00 :ARG1-of (s9degree / have-degree-91 :ARG2 (s9high / 高) :ARG3 (s9most / 最) :aspect state) :aspect state)`
  - 对照：`(s9d / have-degree-91 :ARG2 (s9z / 直言不讳) :ARG5 s9s :aspect state)`
  - gold：`(s9x2 / 商人 :ARG1-of (s9h / have-degree-91 :ARG2 (s9x3 / 直言不讳) :ARG3 (s9x5 / 最)) …)`

**19（c）** 只有 3 句，但 18/18 对 0/18，gold 3/3，ARG1/ARG2 方向也对。全语料 gold 有 11 个 `have-condition-91`，有笔记 4.8/轮：没有"如果/若"字样的条件句（"一…就…""只要"）仍然漏掉。文档层面笔记 L202 "have-condition-91 scopes Q as unspecified" 也被照做（p1r1 `(have-condition :unspecified 出现-01)` 的写法），而 gold 是 `(author :full-affirmative s2x)`。

- 笔记：L30/L34: "explicit 若…将… calls for have-condition-91 (result ARG1, condition ARG2)"
- 例：zh-0021 s2
  - 有笔记：`(s2h / have-condition-91 :ARG1 (s2o / 出现-01 :ARG1 (s2e / 日食) :aspect habitual) :ARG2 (s2a / and …) :aspect state)`
  - 对照：`(s2c / 出现-01 :ARG1 (s2e2 / 日食) :condition (s2q / and …) :aspect habitual)`
  - gold：`(s2h / have-condition-91 :ARG1 (s2x / 出现-01 :ARG1 (s2x2 / 日食) :aspect performance) :ARG2 (s2a / and …))`

**20（c）** 对照组已有 63% 这样写，其余用 `:example`（21/60）；有笔记 88%，gold 9/10。本例同时显示一个没被笔记覆盖的差异：gold 把"帕利塞兹 火灾"当普通词 `火灾`，模型给了 `natural-disaster :name`。

- 笔记：L10: "Use 包括-01 for a lexical inclusion assertion (whole ARG0, included items ARG1), `include-91` for subset membership"
- 例：zh-0031 s2
  - 有笔记：`(s2b / 包括-01 :ARG0 (s2h / 火灾 :mod (这些 …)) :ARG1 (s2e / and :op1 (natural-disaster …) …) :aspect state)`
  - 对照：`(s2b / 包括-01 :ARG0 (s2h / 火灾) :ARG1 (s2a2 / and :op1 (incident …) …) :aspect state)`
  - gold：`(s2x / 包括-01 :ARG0 (s2x2 / 火灾) :ARG1 (s2a / and :op1 (火灾 …) …) :aspect state)`

**21（c）** `:example`：有笔记 54/60，对照 26/60，gold 6/10（gold 另有 3 句用 `have-example-91`，模型 0）。把"等"留作最后一个 op：有笔记 45/60，对照 5/60，gold 只有 2/10。zh-0032 s2 "中国 等 利益 相关 国家"：p1r1 `:example (and :op1 (country …) :op2 (s2d / 等))`，gold 这里用的是 `(s2h1 / have-example-91 :ARG2 (s2c9 / country :name … "中国"))`。

- 笔记：L9/L42/L128/L248: "A、B等科技巨擎 is 巨擎 :example and(A,B)" / "can retain 等 as the last op"
- 例：zh-0028 s3
  - 有笔记：`(s3d / 设备 :example (s3a / and :op1 (s3p / product :name …) :op2 (s3x / product :name …) :op3 (s3b / 蓝光机) :op4 (s3e / 等等)))`
  - 对照：`(s3e / 设备 :example (s3x / and :op1 (product …) :op2 (product …) :op3 (s3b / 蓝光机)))`
  - gold：`(s3x11 / 设备 :example (s3x12 / and :op1 (s3x15 / PS3) :op2 (s3x16 / Xboa1660) :op3 (s3x13 / 蓝光机) :op4 (s3x14 / 等等)))`

**22（c）** 字面触发、100% 执行。gold 在这 15 篇里只在 zh-0026 s21 用过一次 `truth-value`（"是 2016 年？"），5 个"是否"句全是 `:polarity amr-unknown/umr-unknown` 或 `:mode interrogative`。本例里还把 `truth-value` 放进了 `:ARG0`（gold 是 `:ARG1`）。gold 自己也不一致（amr-unknown 与 umr-unknown 混用）。

- 笔记：L95/L263: "For 调查是否P use 调查-01 ARG1 (truth-value :polarity-of P), not :mode interrogative on P" / "Keep the uncertainty of 调查是否P in truth-value"
- 例：zh-0024 s3
  - 有笔记：`(s3c / 清楚-01 :ARG0 (s3tv / truth-value :polarity-of (s3l / 离开-01 …)) :polarity - :aspect state)`
  - 对照：`(s3c / 清楚-02 :polarity - :ARG1 (s3l / 离开-01 … :modal-strength neutral-affirmative …) :aspect state)`
  - gold：`(s3c / 清楚-01 :ARG1 (s3x / 离开-01 … :polarity amr-unknown) :aspect state :polarity -)`

**23（e）** 样本只有 1 句。有笔记 6/6 以 `报道-01` 为根，对照 4/6；gold 以 `根据-01` 为根。同句还能看到另外两条笔记的效果：对照的 `:quote s1r` 被去掉了（L181 "Simple indirect … can omit :quote"，gold 也没有），对照的 `(s1n :full-affirmative s1c)` 变成 `(author :full-affirmative s1f)`（gold 是 `author :neutral-affirmative`）。"据 报"（zh-0024 s4）有笔记写 `报-01 :ARG1 婉拒-01`，gold 没有这个节点。

- 笔记：L95: "据X报告P can root at 报告-01 (X ARG0, P ARG1)" （L181: "In ‘BBC报道称…’ try 称-02 ARG0 (报道-01 …)"）
- 例：zh-0030 s1
  - 有笔记：`(s1r / 报道-01 :ARG0 (s1n / newspaper :name … "北京" "晚报") :ARG1 (s1f / 故障-01 … :frequency (s1p / 频) …) :aspect performance)`
  - 对照：`(s1r / 报道-01 :ARG0 (s1n / newspaper …) :ARG1 (s1c / 出-04 … :quote s1r) :aspect performance)`
  - gold：`(s1x / 根据-01 :ARG1 (s1x2 / 报道-01 :ARG0 (s1x3 / newspaper …) :aspect performance) :ARG0 (s1x5 / 出-04 :ARG1 (s1x6 / 故障-01) …))`

**24（e）** 词汇级笔记、触发恰好出现的少数例子之一：6/6 对 1/6，结构与 gold 相同。同一句的"又 名 A、B、C…" gold 用 `have-name-91`，没有笔记覆盖，模型写成 `称-01`/`又名`，没对上。

- 笔记：L74: "overt ‘简称X’: 简称-01 takes the named institution ARG1 and short form ARG2, aspect state"
- 例：zh-0022 s1
  - 有笔记：`(s1c2 / 简称-01 :ARG1 (s1t / 玳瑁 :name …) :ARG2 (s1x11 / 玳) :aspect state)`
  - 对照：`（6 轮中 5 轮没有 简称-01）`
  - gold：`(s1x16 / 简称-01 :ARG1 (s1a / animal :name (s1n / name :op1 "玳瑁") …) :ARG2 (s1x17 / 玳) …)`

**25（e）** 6/6 对 0/6，结构与 gold 一致。但同一套做法被搬到了物种学名上：zh-0022 s1 "玳瑁（学名：Eretmochelys imbricata）" p1r1 写成 `(s1t / 玳瑁 :name (s1n / name :op1 "Eretmochelys" :op2 "imbricata"))`，gold 是 `animal :name "玳瑁"`。

- 笔记：L64: "A parenthetical original-language personal name can be a second named person joined by identity-91, not more words of the translated name"
- 例：zh-0033 s4
  - 有笔记：`(s4i / identity-91 :ARG1 (s4p / person :name (s4n2 / name :op1 "纳斯鲁拉")) :ARG2 (s4p2 / person :name (s4n3 / name :op1 "Hassan" :op2 "Nasrallah")) :aspect state)`
  - 对照：`(s4p / person :name (s4n2 / name :op1 "纳斯鲁拉") :name (s4n3 / name :op1 "Hassan" :op2 "Nasrallah"))`
  - gold：`(s4i4 / identity-91 :ARG1 (s4i6 / individual-person :name (s4n / name :op1 "纳斯鲁拉")) :ARG2 (s4i7 / individual-person :name (s4n5 / name :op1 "Hassan" :op2 "Nasrallah")) :ARG3 (s4x20 / 领袖))`

**26（d）** "遵循"按"父节点是 author 的 modal 三元组占比"算：有笔记 97.8%，对照 77.1%，gold 93.9%（870/926）。按唯一词形对齐后，与 gold 的"父节点类型+强度"完全一致的比例从 64% 升到 75%，父节点不同的从 73 条/轮降到 28 条/轮。代价是 gold 标了非 author 认知者的事件（对齐上的 40 个/轮，集中在 zh-0027、0029、0030、0032、0033、0034），有笔记时 89%（36.0/40.3）被改挂到 author，对照只有 18%。本例"怒斥"的内容 gold 全挂在说话人下，对照组本来是对的，笔记把它改错了。

- 笔记：L33/L82/L96/L167/L263: "start with author for both report and described predicates" / "test author before generating ANY source→content triple" / "Attribution alone doesn't shift modal parent"
- 例：zh-0033 s4
  - 有笔记：`(author :full-affirmative s4c) (author :full-affirmative s4b) (author :full-affirmative s4r2)   [超越、不顾、如同]`
  - 对照：`(s4p :full-affirmative s4c) (s4p :full-affirmative s4b) (s4p :full-affirmative s4r)`
  - gold：`(s4i4 :full-affirmative s4x2) (s4i4 :full-negative s4x6) (s4i4 :full-affirmative s4x4)`

**27（d）** "遵循"按"句图里不带 `:modal-strength` 的句子占比"算。句图上的 `:modal-strength`：对照 38.2 个/轮，有笔记 1.7 个/轮。gold 14 篇为 0，但 zh-0036 一篇就有 56 个（15 句全带）。所以这条笔记在 14 篇上去掉了多余属性，在 zh-0036 上每轮丢掉约 35 个可对齐的属性；这是 gold 的版本差异，文本里看不出来。

- 笔记：L148/L333: "do not mechanically duplicate these judgments on sentence nodes" / "puts partial-affirmative … in document triples without repeating them as sentence attributes"
- 例：zh-0036 s1
  - 有笔记：`（句图里没有 :modal-strength）`
  - 对照：`（zh-0036 对照 35/90 句带 :modal-strength）`
  - gold：`… :modal-strength full-affirmative …（s1 的 毕业-01、成-01）；:modal-strength neutral-negative（该-01、正常-01）`

**28（d）** "遵循"按"只有一条出边的源节点占比"算：有笔记 97%（最大出度 3），对照 79%（最大出度 23，星形），gold 92%。方向（先行→后续）两边本来就对。链式写法是 gold 的写法，但 AnCast 的 coref 按簇算，链和星等价，所以这条笔记改了形式、不改对错。

- 笔记：L116/L335/L362: "Keep a last-mention pointer … emit `(previous :same-entity current)` … do NOT emit `(first :same-entity current)` each time"
- 例：zh-0026 s1
  - 有笔记：`(s1y :same-entity s2y) (s2y :same-entity s5y) (s5y :same-entity s6y) (s6y :same-entity s7y) (s7y :same-entity s8y)`
  - 对照：`(s1y :same-entity s2y) (s1y :same-entity s5y) (s1y :same-entity s6m) (s1y :same-entity s7m) (s1y :same-entity s8y) …（同一源 21 条）`
  - gold：`gold 全语料 63 个源节点中 58 个只有一条出边，最大出度 2`

**29（d）** n/N 是"gold 的 coref 链接两端在模型里落在同一簇"的数目（两端都能按唯一词形对齐的只有 31/68，所以这是下限）。coref 三元组：对照 385/轮 → 有笔记 276/轮，gold 68。本例里国名、政府的重复链接被删掉了（符合笔记），但留下的人名链 gold 也没有标——gold 在这批文档里几乎不标重复专名，主要标代词和事件回指。恢复的 gold 链接 p1r1 16/68、p2r2 13/68，对照 16/68、12/68，没有差别。新增的 same-event（70.5→81.5/轮，gold 25）多数是猜的。

- 笔记：L36/L82/L96/L218: "Prioritize resolving anaphors over building an exhaustive repeated-name index" / "Do not fill in all company, publication, university and model-name pairs"
- 例：zh-0024 s12
  - 有笔记：`((s10p :same-entity s12p) (s11campaign :same-event s12crack))`
  - 对照：`((s10p :same-entity s12p) (s10cn :same-entity s12c) (s10g :same-entity s12g))`
  - gold：`((s12i3 :same-entity s12i2))   [同句]`

**30（d）** 有笔记时 temporal 三元组从 1089 增到 1230 条/轮（gold 717），增加的几乎全是事件间 `:overlap`（364→687/轮，gold 149）；DCT 为源的三元组占比反而从 30% 降到 23%（gold 33%）。在 gold 有 DCT 链接的事件上，模型给出同一关系的比例 33%（对照 34%），59% 的事件根本没有 DCT 链接，而是像本例那样经由日期节点或前一个事件间接锚定——这正是 L346 让它做的，gold 却把 `创造-01` 直接挂在 DCT 下。几条时间笔记互相拉扯（"直接对 DCT" 对 "用上一个事件作父节点" 对 "日期 :overlap 事件"），净效果是更多 overlap。

- 笔记：L35/L50/L81/L185/L346: "For temporal parents test the main event itself against DCT" / "test (DCT :before event) directly for the report AND each dated historical fact" / "anchor each reported clock as `(DCT :before clock) (clock :overlap occurrence)`"
- 例：zh-0023 s8
  - 有笔记：`((document-creation-time :before s8d) (s8d :overlap s8c) (s8c :overlap s8degree) (s8c :overlap s8reach) (s8reach :overlap s8fly))`
  - 对照：`((document-creation-time :before s8d) (s8d :contained s8c) (s8d :contained s8d2) (s8d2 :overlap s8f))`
  - gold：`((document-creation-time :before s8x) (s8x :overlap s8x7))   [s8x = 创造-01]`

**31（b）** 与 gold 的 aspect 一致率：有笔记 62%，对照 54%。对照组的主要错误是滥用 activity（gold performance→activity 38.0/轮、state→activity 24.0）和不存在的值 `perfective`（17.2/轮）；有笔记后这两类基本消失（11.0、8.0、0）。新出现的是滥用 process：gold state→process 30.5/轮、performance→process 16.7、habitual→process 15.0——笔记里反复出现 "can be process"（L31、L111、L161、L302），模型把它当成了未完成/计划事件的默认值（如 zh-0032 s1 `参与-01` gold state、`进口-01` gold habitual，模型都写 process）。state↔performance 的混淆（29.3+19.8/轮）没有改善。

- 笔记：L31/L49/L59: "Aspect describes the event as construed … Reserve habitual for genuine repetition" / "Durable equipment specifications and usable features … often have aspect state"
- 例：zh-0022 s9
  - 有笔记：`(s9reduce / 减少-01 … :aspect process)；(s9protect / 保护-01 … :aspect process)`
  - 对照：`(s9j / 减少-01 … :aspect process)；(s9b / 保护-01 … :aspect activity)`
  - gold：`(s9x7 / 减少-01 :ARG1 (数量 …) … :aspect state)；保护-01 :aspect habitual`

**32（e）** n/N 是"该词在句中被写成笔记点名的义项"。对照组有 PropBank 查询工具，本来就有 46% 这样写（其余多数是 gold 也没把这个词当谓词的情况）；有笔记 55%。按"与 gold 的义项相同"算：有笔记 1472/1950（75%），对照 1344/1950（69%）。增量主要来自"保留谓词而不是丢掉"（举行-01 25→53/60，进行 4→15/60，继续-01 17→30/30），不是来自义项号本身。全部谓词的义项一致率（对齐上的）两边差不多：86.4% 对 83.5%。

- 笔记：全部词汇条目里点名的义项（如 L14 "协助-02 …; 邀请-01 …; 提供-01 … differs from 提供-02"），共 607 个不同义项
- 例：zh-0031 s2
  - 有笔记：`(s2b / 包括-01 …)、(s2o / 超过-01 …)`
  - 对照：`(s2b / 包括-01 …)、(s2c2 / 超过-01 …)`
  - gold：`(s2x / 包括-01 …)、(s2x9 / 超过-02 …)`

**33（e）** 一条词汇笔记起反作用的例子。对照组一律 `恢复-02`，与 gold 在 zh-0032 的 3 句一致（18/42）。有笔记后 zh-0032 的 3 句各有一半的轮次改成 `恢复-01`（"恢复进口"既像"服务恢复"又有施事），而 gold 标 `恢复-01` 的 4 句（"恢复 信心"，zh-0024 s5/s13/s15、zh-0035 s4）模型仍写 `恢复-02`（按笔记的说法这是"施事恢复某物"，gold 却是 -01）。10/42 对 18/42。

- 笔记：L238/L77: "A service that resumes is 恢复-01 (release: 服务-01 ARG1), distinct from an agent restoring something by 恢复-02"
- 例：zh-0032 s1
  - 有笔记：`p1r1: 恢复-01；6 轮中 3 轮 恢复-01、3 轮 恢复-02`
  - 对照：`恢复-02（6/6）`
  - gold：`(恢复-02 …)   [中国 逐步 恢复 日本 水产 进口]`

### 过度应用和与测试 gold 相矛盾的笔记

(i) 被照字面执行、但不该用在那里的：

- **"而"也写成 but-91**。L22 说的是句首的 可是/但是/但，L225/L43 才谈"而"。含"而"的 12 句里有笔记 12/72 用 `but-91`、14/72 用 `and-but`，gold 只有 2/12 是 `but-91`。
- **方位词一律 `X :op1 地标`**（第 13 条）：L29 "下、中、上、附近、周围 often take the landmark as `:op1`"。上/下/内/中 合计 129/312，gold 8/52。
- **"最X"一律拆成 have-degree-91，并补一个"高"**（第 18 条）：L28 "characterized by `have-degree-91` with 高 ARG2 and 最 ARG3"。zh-0024 s9 "最 直言不讳"被写成 `have-degree-91 :ARG2 (s9high / 高) :ARG3 (s9most / 最)`，"高"是从练习集的"销量第六高""最高掌权者"带过来的。
- **truth-value**（第 22 条）：L95 写的是"调查是否P"，模型用到所有"是否"上（不清楚…是否、是否真如…），30/30。
- **`thing :refer-person 3rd :refer-number singular`**：L359 "In ‘其销量’ the nonhuman pronoun can be `thing` (3rd singular)"、L341 "share a singular `thing` between the two identities"。有笔记 19.0 个/轮（对照 4.2），被用到所有"这/它/其"上；gold 多用词形节点。
- **括号里的外文名 → 第二个具名节点**（第 25 条）用到了物种学名上（zh-0022 s1）。
- **author 优先**（第 26 条）用到了直接引语和"怒斥/表示"的内容上：gold 标了说话人的 40 个事件/轮中 36 个被改挂 author。
- **have-condition → unspecified**（L202 "In 若P则Q, have-condition-91 scopes Q as unspecified"）：zh-0021 s2 写出 `(have-condition :unspecified …)` 一类的三元组（0.7 条/轮，源节点写的是字面的 `have-condition` 而不是变量），gold 是 `(author :full-affirmative s2x)`。
- **process**（第 31 条）：多处 "can be process" 被当成计划/未然事件的默认 aspect。

(ii) 与测试 gold 相矛盾的笔记（引原文）：

- L7 "Older Chinese graphs spell this `have-rel-role-91` …; use the specification's current label" —— 测试 gold 29 处 -91、8 处 -92（第 9 条）。
- L23 "因此 joining two overt clauses can be `have-reason-91` with result ARG1, reason ARG2" —— 测试 gold 的因果几乎全是 `:cause`（21）、`have-cause-91`（4）、`have-result-91`（8），`have-reason-91` 只有 1 个（第 17 条）。
- L95 "use 调查-01 ARG1 (truth-value :polarity-of P), not :mode interrogative on P" —— 5 个"是否"句的 gold 全是 `:polarity amr-unknown/umr-unknown` 或 `:mode interrogative`（第 22 条）。
- L148 "do not mechanically duplicate these judgments on sentence nodes" —— zh-0036 的 gold 15 句全部在句图上带 `:modal-strength`（56 个）（第 27 条）。
- L33/L263 "Attribution alone doesn't shift modal parent, even for 情报称发现P" —— zh-0027/0029/0030/0032/0033/0034 的 gold 有 56 条以说话人为父节点的 modal 三元组；另外 gold 对"据…报道"的内容降强度（zh-0030 s1 `(author :neutral-affirmative s1x5)`），笔记让它保持 full-affirmative。
- L36/L82 "Reject same-sentence triples" —— gold 68 条 coref 里 11 条是同句的。
- L38 "中国政府 … can have government-organization named 政府" —— 测试 gold 13 句里 8 句是词形 `政府`（第 15 条）。
- L22 的 but-91 对 23 句里的 9 句不成立（gold 用 contrast-91）。

这些矛盾多数不是笔记"写错了"，而是练习集的 gold 和测试集的 gold 在这些点上标法不同，或者测试 gold 自己前后不一。

## Part 2　有笔记之后还错在哪里

### 做法

1. 全部 236 句、p1r1 和 p2r2 两轮，用 `diff.py agg` 把输出和 gold 逐句对齐后自动分类（对齐方法见开头）。两轮的各类数目相差都在 10% 以内，说明这些差异是稳定的。
2. 抽 33 句、覆盖全部 15 篇，逐句读差异（`sample_diff.txt`；句子：zh-0021 s2/s7，0022 s1/s9，0023 s3/s8，0024 s1/s3/s9，0026 s1/s8/s20，0027 s1/s2/s8，0028 s2/s3，0029 s2/s17，0030 s1/s3，0031 s1/s6，0032 s1/s2，0033 s1/s4，0034 s2/s4，0035 s2/s10，0036 s1/s3）。这 33 句里 p1r1 的 578 处差异有 432 处（75%）在 p2r2 里一模一样地出现。

### 各类差异的大致份额（p1r1，全部 236 句）

| 类别 | 计数 | 占全部差异 | 对照组同一指标 |
|---|---|---|---|
| A 概念没对上（事件/实体没识别、切分不同、实体类型不同、抽象谓词不同） | gold 4785 个节点中 1098 个在模型里找不到同词形节点（其中 525 个是抽象谓词或实体类型）；模型多出 1038 个 | 约 40% | 1677 个找不到 |
| B 义项 | 对齐上的 2629 个节点中 182 个义项不同 | 约 7% | 182 |
| C 核心角色标签 | 两端都对齐的 1794 条 gold 边中 86 条 ARG 号不同 | 约 3% | 87/1288 |
| D 外围角色标签 | 同上，196 条 | 约 7% | 154/1288 |
| E 挂接位置 | 同上，292 条在模型里这两个节点之间没有边 | 约 11% | 186/1288 |
| F aspect | 677 个中 214 个不同、44 个缺 | 约 9% | 219+49/625 |
| G modal（强度、父节点、缺） | 733 个中强度不同 90、父节点不同 55、缺 50；另 zh-0036 句图上的 :modal-strength 35 个缺 | 约 7% | 51、133、57/675 |
| H temporal | 534 条可对齐的 gold 链接中：关系相同 152（28%），同一对节点关系不同 117（22%），挂到别的锚点 236（44%），缺 29 | 约 14% | 126 相同/481 |
| I coref | gold 68 条，恢复 16 条；模型另写了约 270 条 gold 没有的 | 约 2%（按 gold 链接计） | 16/68 |

（"占全部差异"是把各行的差异数加起来约 2740 处后的比例；A 类一个节点没对上会连带它的边不进入 C–E，所以 A 偏大、C–E 偏小。）

### A　事件/实体识别、切分和类型（约 40%）

三种来源，差不多各占三分之一。

1. **切分粒度和词形写法不同**。gold 常把多词短语连成一个概念，或者相反拆得更细；模型两边都会错。
   - zh-0026 s20 "重演 “ 世纪 之 握 ” … “ 好久 不见 ”"：gold 概念 `世纪-之-握`、`好久-不见`、`两人`；有笔记输出 `世纪之握`、`好久` + `见`、`人 :quant 2`。
   - zh-0027 s1 "跨性别者""第二天""去年"：gold 拆成 `跨性别` + `have-role`、`天` + `ordinal-entity` + `二`、`年` + `去`；模型保留整词 `跨性别者`、`第二天`、`去年`。
   - zh-0033 s1 "至少 37 死 ， 近 3 , 000 人 受伤"：gold `(s1x7 / 死-01 :ARG0 (s1x11 / 人 :quant 37) … :mod (s1x10 / 至少))`；有笔记 `(s1s / 死-01 :ARG0 (s1r / 人 :quant (s1q / at-least :op1 37)) …)`。
   - 笔记有没有管：L12/L17 说"Some compounds are lexical units; do not mechanically split all of them"，等于没给出判据。这类靠规则修不了，gold 自己逐篇不同。
2. **实体类型**。全语料 `country` gold 138、模型 107.5；`organization` gold 14、模型 4.7；`government-organization` gold 13、模型 29；`species` gold 0、模型 8.5（gold 用 `animal` 8）。
   - zh-0031 s6 "国家 气象局"：gold `(s6a / agency :name (s6n / name :op1 "国家" :op2 "气象局"))`；有笔记 `(s6o / government-organization :name …)`（两轮相同，对照也一样）。
   - zh-0033 s4 "真主 党"：gold `political-organization`；模型 `armed-organization`。
   - zh-0029 s2 "上海"：gold `country-region`；模型 `city`。zh-0031 s2 四场火灾：gold 普通词 `火灾`；模型 `natural-disaster :name`。
   - 笔记有管但不够：L4/L38/L83/L307 都是练习集里具体实体的类型；测试集的实体是新的。一部分可以写成规则（"X局 → agency"之类），但 gold 的类型选择本身不稳定。
3. **抽象谓词的选择**（第 7、9、17、18、22 条已述）。有笔记后 gold 的抽象谓词仍对不上的：`contrast-91`（gold 13，模型 1.7）、`have-org-role-91`（25，0）、`have-result-91`（8，0.2）、`have-condition-91`（11，4.8）、`have-example-91`（4，0）、`say-91`（3，0）、`consecutive`（24，15.8；对照 3.8）。反方向多出来的：`have-reason-91`（1，10.8）、`have-degree-91`（4，13.7）、`truth-value`（1，5.3）、`thing`（16，23.3）。
   - 这一类是笔记最直接造成的：笔记把练习集 gold 的偏好当成了规则。可以用规则改（把 have-reason-91 换回 :cause 之类），但改完只是换成另一份 gold 的偏好。

另有 gold 自身的问题混在这一类里：zh-0024 整篇把名字写成节点 `(s1n / name :op1 (s1x2 / 马云))`，模型的 `:op1 "马云"` 永远对不上；zh-0028 s3 gold 把 Xbox360 写成 `Xboa1660`。

### B　义项（约 7%）

- 多数是 gold 标 `-00`（没查到框架）而模型给了 `-01`：`横穿-00`、`暂停-00`、`继续-00`、`试图-00`、`服毒-00`、`筛检-00`、`集合-00`、`饯行-00`，每轮各 1 次，两种条件下都一样。模型有查询工具，查得到就给号；gold 标注者没查到或没查。这不是模型的错，规则也修不了。
- 真正的义项选择：`恢复-01/-02`（第 33 条，5.3 次/轮）、`要求-01/-02`（2.0）、`晒-04`→`晒-01`（2.0）、`进行-01`→`进行-04`（1.0，L31/L138 反复提 进行-04）、`接近-03`→`接近-01`。
- 笔记有管（L12–L14、L45），但都是针对练习集的词。对齐上的谓词义项一致率 86.4%，对照 83.5%，差别不大。

### C　核心角色（约 3%）

- zh-0031 s6 "可能 发生 强烈 火灾"：gold `(s6x2 / 发生-01 :ARG1 (s6x3 / 火灾 …))`；有笔记和对照都是 `:ARG0 (s6h / 火灾 …)`。笔记 L62 提过"It uses ARG1 for the earthquake in presentational 发生地震"但说明是"local release variants"，模型没有搬过来。
- zh-0028 s2 "它 还 配备 了 … 接口"：gold `配备-01 :ARG0 (s2t / thing …) :ARG1 (s2x3 / 接口 …)`；模型 `:ARG1 (s2j / 接口 …) :ARG2 (s2t / thing …)`。
- zh-0032 s2 "确保 中国 等 … 国家 有效 参与"：gold `参与-01 :ARG1 国家`；模型 `:ARG0`。
- 这类 gold 常常偏离 PropBank 框架（模型按查到的框架写）。笔记 L14/L47/L62 知道这一点，但只能逐词记，测试集的词没记到。规则修不了，需要逐词的 gold 先例。

### D　外围角色标签（约 7%）

稳定的几组互换，两轮都一样：

- `:mod` ↔ `:manner`：zh-0032 s1、s2 "逐步 恢复" gold `:mod (逐步)`，模型 `:manner`（zh-0035 s2 "正式 宣誓" 在 p1r1 里也是这样，p2r2 没有）。
- `:frequency` ↔ `:mod`：zh-0024 s3、zh-0026 s8 "再次" gold `:frequency (s3x4 / 再次)`，模型 `:mod (s3again / 再次)`。
- `:temporal` ↔ `:duration`：zh-0024 s1 "客居 一年 多" gold `:temporal temporal-quantity`，模型 `:duration`（模型更合规范）。
- `:mod` ↔ `:place`/`:possessor`：zh-0027 s1 "中山 一 酒店" gold `酒店 :mod city`，模型 `:place`；zh-0032 s2 "机构 框架" gold `:mod`，模型 `:possessor`。
- `:cause`/`:cause-of` ↔ 核心论元：zh-0033 s1 gold `爆炸-01 … :cause-of (s1x12 / 造成-01 …)`，模型 `造成-01 :ARG0 (s1b / 爆炸-01 …)`；zh-0035 s10 gold `打破-01 :cause 高龄`，模型用 `凭借-01`。
- 笔记有管但方向不定：L25 列了副词要保留，没说用什么角色；L171 把地名推向 `:place`（对了大部分，见第 14 条，但这里的 酒店 反而错了）。副词的 `:mod`/`:manner`/`:frequency` 可以写成按词的规则，但 gold 对同一个词也不统一。

### E　挂接位置和作用域（约 11%）

- zh-0024 s1：gold `访问-01 :purpose 讨论-01`；模型把"返回、访问、讨论"并列。
- zh-0033 s1：gold 把"近"挂在 `受伤-01` 上（`:mod (s1x5 / 近)`），模型放进数量 `(s1q2 / 近 :op1 3000)`；gold 把"连续"作为 `爆炸-01 :mod (连续 :op1 temporal-quantity)`，模型 `:duration (temporal-quantity … :mod (连续))`。
- zh-0035 s2：gold `标志-01 :ARG0 宣誓-01`、`开始-01 :ARG1 政府`、`政府 :duration temporal-quantity`；模型多出一个 `任期` 节点，gold 的这三条边在模型里都没有。
- zh-0034 s2：gold 的结构本身不对（`have-org-role-92 :ARG1 (s2x2 / 说-01 …)`，把"说"挂成了任职者），模型不可能对上。
- 笔记里大量条目是讲作用域的（L43、L68、L93、L180、L254），但都是"在这种句子里试试这种括号法"，换了句子就不适用。这类需要理解具体句子，规则修不了；其中一部分是 gold 的错。

### F　aspect（约 9%）

第 31 条已给出混淆表。稳定的例子：zh-0032 s1 `参与-01` gold state / 模型 process，`进口-01` gold habitual / 模型 process；zh-0024 s1 `客居-01` gold performance / 模型 activity，`影响-01` gold habitual / 模型 state；zh-0031 s1 `影响-01` gold performance / 模型 activity；zh-0021 s2 `出现-01`、`观测-01` gold performance / 模型 habitual（"如果…则会出现日食"，模型的 habitual 更讲得通）。笔记管了很多（L31、L49、L59、L111、L130、L161、L184、L228、L271、L289、L302、L309），效果是把一种系统偏差（activity）换成另一种较小的（process），一致率 54%→62%。state/performance 的分歧一半像是 gold 的随意性，规则修不动。

### G　极性和 modal（约 7%）

- 强度：gold full-affirmative → 模型 neutral-affirmative 14.2 次/轮；partial-affirmative → neutral-affirmative 13.0；neutral-affirmative → full-affirmative 10.8；neutral-negative → full-negative 4.3。
  - zh-0031 s6 "可能 发生"：gold `(author :partial-affirmative s6x2)`，模型 `(author :neutral-affirmative s6f)`；同时 gold 保留 `:mod (s6x5 / 可能)`，模型丢了"可能"。"可能"gold 多标 partial，模型一律 neutral——这一条可以写成规则，笔记没有写（L82 只说 "an explicit 可能 can change strength without changing parent"）。
  - zh-0024 s3 "不 清楚 其 是否 会 … 离开"：gold `(author :partial-negative s3x) (author :neutral-negative s3c)`；模型 `(author :full-negative s3c) (author :neutral-affirmative s3l)`。
  - zh-0030 s1 "据 北京 晚报 报道"：gold `(author :neutral-affirmative s1x2) (author :neutral-affirmative s1x5)`；模型全部 full-affirmative。
- 父节点：第 26 条。有笔记后父节点错从 133 降到 55（p1r1），剩下的几乎全是"gold 挂说话人、模型挂 author"。
- zh-0036 的句图 `:modal-strength`（第 27 条）。
- gold 问题：zh-0034 s4 对同一个节点给了两个强度（`(author :full-affirmative s4x1)` 和 `(author :neutral-affirmative s4x1)`）；zh-0024 s9 的 gold 文档层只有 `(root :modal author)`，没有任何事件。

### H　temporal（约 14%，按 AnCast 的 temporal 分只有 21.5）

- 模型每轮写 1230 条，gold 717 条；多出来的是事件间 `:overlap`（687 对 149）。gold 的主力是 `:after`（185）和 `:before`（82）加 DCT 锚定（239）。
- 锚点不同（44%）：gold 把事件直接挂 DCT 或挂在一个时间词上，模型挂在日期节点或前一个事件上。
  - zh-0029 s2：gold `(document-creation-time :depends-on 近日)`，然后 `(近日 :contained 发放-01)`、`(近日 :contained 赞-01)`、`(近日 :contained 引起-01)`、`(近日 :contained 围观-01)`；模型 `(document-creation-time :before 近日)`，再把四个事件串成先后链。
  - zh-0032 s1：gold `(past-reference :contained 达成-01)`、`(达成-01 :after 参与-01)`；模型 `(document-creation-time :before …)`、`(document-creation-time :after …)`。有笔记后 `past-reference`/`present-reference` 几乎不用了（L279 "Avoid substituting present-/past-reference for all of them"；对照 46.8 条/轮，有笔记 0.7，gold 12）。
  - zh-0033 s1：gold `((s1x :after s1x12) (s1x12 :overlap s1x7))`，没有 DCT；模型 `((document-creation-time :before s1c) (s1c :overlap s1b) (s1b :after s1s) (s1b :after s1w))`。
- 关系不同（22%）：`:depends-on` gold 28 条（其中 22 条是 DCT→时间词），模型 47 条/轮但几乎都在事件之间（L67/L233 的用法）；`:contained` gold 46，模型 22。
- gold 问题：zh-0030 整篇没有 temporal 标注（0 条），模型在这篇写的 55 条/轮全部算错。
- 笔记有管（约 25 行），但互相矛盾，且内容是"某类文档里某两个事件的关系"。这是最需要读懂具体文本的一类；规则能修的只有形式层面（比如"不要用 past-reference"），而 gold 自己还在用。

### I　coref（约 2%）

第 28、29 条。gold 68 条里 37 条的端点在模型里找不到唯一对应节点（端点是 `individual-person`、`thing`、`implicit-argument` 这类一词多见的节点），能核对的 31 条里对了 16 条。模型另写的约 270 条里大部分是重复专名的链，gold 不标。同句 coref gold 有 11 条，笔记禁止。事件回指（same-event）gold 25 条，模型 81.5 条/轮。这类要读文本；笔记让它"少标专名、多标回指"的方向是对的，但数量上远没有降到 gold 的水平。

### J　gold 自身的错误和不一致（散在以上各类）

- 整篇缺一层：zh-0030 无 temporal；zh-0024 s9 文档层为空。
- 只有一篇有的属性：zh-0036 的句图 `:modal-strength`、`say-91`、`infer`。
- 标签版本混用：`have-org-role-91`/`-92`，`amr-unknown`/`umr-unknown`，`pronoun`/`person`，`date-quantity`（zh-0021 s1）与 `date-entity`。
- 结构笔误：zh-0024 s2 `:ord (ordinal-entity) :value (1)`；zh-0034 s2 `have-org-role-92 :ARG1 说-01`；zh-0028 s3 `Xboa1660`；zh-0021 s1 "4 月 9 日" 被标成 `:day 8`（模型写 `:day 9`）。
- 同一构式多种标法：但（but-91/contrast-91/丢掉）、政府（三种）、最X（整词/have-degree-91）、小词保留与否各约一半。

## 小结（不超过 12 行）

1. 被照做的是**能在任何句子上机械触发的全语料惯例**：量词 `:unit`（4%→74%）、`individual-person`（0→84%）、but-91（0→88%）、identity-91（15%→63%）、小词建节点（1%→74%）、`后 :op1`（0→92%）、地名用 `:place`（31%→88%）、钟点格式（0→100%）、author 优先（77%→98%）、链式 coref、去掉句图上的 `:modal-strength`。这些几乎每条都让输出向练习集 gold 的写法靠拢。
2. 其中与测试 gold 一致的约一半（量词、individual-person、identity-91、后、:place、包括-01、have-condition-91）；另一半 gold 自己不统一（但、小词、序数量词、政府、等）或直接相反（have-org-role-92 对 -91、have-reason-91 对 :cause、truth-value、最→have-degree-91、方位词 :op1、zh-0036 的 :modal-strength）。
3. **没被照做**的是需要从个例推广的原则：保留情态动词（12/216）、不换近义词（只减半）、不写同句 coref（没减少）、ID 核对（反而出现 29 处悬空 ID）；时间笔记约 25 行，净效果只是多写 overlap，与 gold 的 DCT 链接一致率没变（33% 对 34%）。
4. **词汇个案（约 160 行）在测试集上基本没有触发**：点名的 607 个义项只有 31% 的词出现，真正同构式再现的不到 10 处；出现的那几处照做率很高（简称 6/6、括号外文名 6/6、中国政府 43/78），但对错各半，"恢复"一条还比对照差（10/42 对 18/42）。
5. 过度应用是实在的代价：have-degree-91 多出 3 倍并凭空补"高"，gold 标了说话人的事件 89% 被改挂 author，process 成了新的默认 aspect，`thing`+人称属性被用到所有"这/它"上。
6. 有笔记后剩下的差异：约 40% 是概念没对上（切分、实体类型、抽象谓词标签），temporal 14%，挂接 11%，aspect 9%，角色标签 10%，modal 7%，义项 7%，coref 2%。75% 的差异在第二轮里原样重现。
7. 能靠再写规则修的：抽象谓词标签的选择、"可能"的强度、少数实体类型后缀、副词的角色——但这些恰恰是 gold 自己不统一的地方，修了只是换一份偏好。
8. 靠规则修不了、需要读懂具体句子的：作用域和挂接、事件间的时间关系和锚点、谁是认知者、事件回指。
9. 没能核对的：跨句 temporal 和 37/68 条 coref（节点对不上）；占 gold 45% 的未对齐节点上的角色/aspect/modal；p2r1 zh-0030 一句解析失败未计入；第 23、24、25、19 条各只有 1–3 句；层的行数是估计；没有重算任何分数，也没有看 `.raw.txt` 和工具调用记录。
