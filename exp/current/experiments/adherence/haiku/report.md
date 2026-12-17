# Claude Haiku 5.5 是否照笔记标注，以及有了笔记还错在哪里

- 标注模型：Claude Haiku 5.5（反思模型：Claude Opus 5.5），实验 `full-haiku`
- 笔记：`experiments/full-haiku/reflection2/diff-n527/r3-git/notes.md`（273 行，其中 156 条顶层条目，57 469 字符）
- 有笔记的输出：`runs/n-diff-n527-r3-git/`，对照：`runs/r0-spec-pb-search/`；各 6 轮 × 15 篇中文测试文档（zh-0021 … zh-0036，236 句，共 1416 句次）
- 只读分析，没有调用模型，没有改动仓库。脚本都在本文件夹：`lib.py`、`fmt_lib.py`、`fmt.py`（格式统计）、`checks.py`（逐条检查的框架）、`strata.py`（分层和词汇条目触发率）、`resid.py`（与金标的自动差异统计）、`sample.py`（第二部分的抽样打印）、`build_items.py`（生成 `items.json` 和下表）。

## 怎么数的

- “触发处”是 15 篇金标里含有触发词或触发结构的句子数；N = 句子数 × 6 轮。
- “照做”是在模型**原始回答**（`.raw.txt`）的该句图里用正则找笔记要求的形式，所以没有变量或解析失败的句子也计入。这是句子级的判断（该句里出现了要求的形式），不是节点级对齐；一句里有两个触发词时只算一次。
- “与金标一致？”是同一个正则在金标该句图上的命中数。True = 金标绝大多数这样写；False = 金标绝大多数不这样写；mixed = 金标自己两种写法都有。
- 文档级条目（30–36）用解析后的 `.umr` 统计，数字是每轮 15 篇的合计，6 轮取平均。
- 小计数（少于 10 句的条目：15、19、25、27、40、41、43）只能说明方向。

## 第一部分：逐条遵循情况（44 条）

### 笔记的构成（按行估计，读后人工归类，见 `strata.py`）

| 层 | 内容 | 行数 | 本表选了 |
|---|---|---|---|
| (a) | 格式、良构性 | 25 | 7 |
| (b) | 全语料的约定、标签偏好 | 85 | 10 |
| (c) | 抽象谓词和构式的结构模板 | 78 | 12 |
| (d) | 篇章层默认值（模态、时间、共指） | 21 | 7 |
| (e) | 记下来的词汇个案（义项、实体类型、某个词的模板） | 64 | 8 |

(e) 层的触发率：64 行里有 18 行（28%）至少有一个个案的触发词串出现在测试文档里；按个案算是 219 个里的 23 个（约 10%）。这是按“→”左边的中文词串做字符串匹配的粗略数，带 X/Y 占位符的条目会多算（如“宣布 X 为 Y”只要求同句里有 宣布 和 为）。也就是说，这一层九成的内容在测试文档里没有机会起作用。

### 汇总表

| # | 类 | 笔记条目（缩写） | 触发处 | 有笔记 | 对照 | 与金标一致？ | 结论 |
|---|---|---|---|---|---|---|---|
| 1 | a | EVERY node needs its own variable, leaves included … Type `(s<N><letters> / ` every time you open a parenth… | 236 sentences x 6 runs | 1311/1416 | 1413/1416 | True | not followed (worse than control) |
| 2 | a | Never write `:modal-strength` inside a graph. … Modality goes only in the document-level :modal triples. (l… | 236 x 6 | 1415/1416 | 651/1416 | mixed | followed and right (gold of 2 docs deviates) |
| 3 | a | Never write … `?` marks on roles (`:ARG?`, `:ARG1-of?`, `:name?`), placeholders or `...`; never prose notes… | 236 x 6 | 1369/1416 | 1407/1416 | True | not followed (worse than control) |
| 4 | a | A concept is ONE token with no space inside: never `(x / 加沙 地带)` … (lines 29, 239, 273) | 236 x 6 | 1360/1416 | 1388/1416 | True | not followed (worse than control) |
| 5 | a | Use the Chinese words exactly as written for every concept. Never translate them into English. (lines 16-20) | 236 x 6 (counted: English lexical concepts not in spec / zh gold) | 20（6 轮合计） | 246（6 轮合计） | True | followed and right |
| 6 | a | Look up every predicate in PropBank … Invented -00 forms are wrong when PropBank has the word (lines 91, 229) | all predicates | 5994/6079 | 5061/5678 | True | followed and right |
| 7 | a | Document-level triples point only at variables defined in a graph … copy each variable from the finished gr… | all document-level triples | 12677/12980 | 9863/10073 | True | no change |
| 8 | b | Named persons and characters are ALWAYS individual-person, never person. (line 12) | 58 sentences x 6 | 313/348 | 0/348 | True | followed and right |
| 9 | b | A pronoun 他 / 她 for a human → (person :refer-person 3rd :refer-number singular) (lines 13, 212) — but line … | 11 sentences x 6 | 20/66 | 11/66 | mixed | partly followed; notes contradict each other; gold inconsistent |
| 10 | b | Classifiers are never dropped: 一款 游戏 → (游戏 :quant 1 :unit (款)) … (lines 79-81, 180) | 60 sentences x 6 | 233/360 | 2/360 | True | followed and right |
| 11 | b | 却 / 则 / 还 / 亦 / 也 / 便 / 都 → :mod nodes. (line 122) | 也 26, 都 12, 还 10, 则 7, 却 4 sentences x 6 | 242/354 | 8/354 | mixed | followed; gold only half agrees |
| 12 | b | Modal and auxiliary words stay as :mod nodes on their event: 只能, 无法, 要, 将 … Never drop them (line 163); 曾 →… | 将 18, 会 13, 曾 8, 要 6, 无法 3 sentences x 6 | 194/288 | 0/288 | False | followed but mostly wrong for the test gold |
| 13 | b | 该 N / 此 N → (N :mod (该)) / (N :mod (此)) … Never a thing pronoun for these. (line 187) | 20 sentences x 6 | 105/120 | 23/120 | True | followed and right |
| 14 | b | Time and frame words become a concept with `:op1`: 后, 时, 前, 以前, 以来 … (lines 114-118) | 后 23, 时 16, 前 11, 以来 4, 内 5 sentences x 6 | 218/354 | 2/354 | mixed | followed; right for 后, mixed for 时/前/内 |
| 15 | b | Degree words: 很 / 非常 / 极其 → `:degree intensifier` on the predicate. Never write a degree word as a concept.… | 6 sentences x 6 | 27/36 | 25/36 | False | followed (also without notes) but wrong for the test gold |
| 16 | b | Negation: 不 / 没 / 未 → `:polarity -` on the event, plus (author :full-negative e). (line 136) | 35 sentences x 6 | 161/210 | 107/210 | True | followed and right (modal strength partly differs) |
| 17 | b | A dot · written as a separate token is its own op (line 48); one `:opN` per token (line 46) | 10 sentences x 6 | 53/60 | 0/60 | True | followed and right (one over-application) |
| 18 | c | 但 / 但是 / 可是 / 不过 / 然而 → `but-91` … Never write contrast-91 (lines 11, 121) | 23 sentences x 6 | 123/138 | 1/138 | mixed | followed; contradicts the gold in 9 of 23 sentences |
| 19 | c | When a sentence opens with 但 / 可是 / 但是 and has one main clause … (s5b / but-91 :ARG1 main-clause) with that… | 4 sentences x 6 | 15/24 | 0/24 | False | followed but wrong for the test gold |
| 20 | c | 是 / 为 / 即 between two nouns → identity-91 (lines 130-133) | 56 sentences with 是 x 6 | 253/336 | 150/336 | True | followed and right |
| 21 | c | 有 with a whole or object as subject → have-91 … A place or body-part subject → exist-91 (lines 134, 220); 有… | 26 sentences x 6 | 56/156 | 62/156 | mixed | partly followed; gold inconsistent |
| 22 | c | Office titles always go through have-org-role-91, with the title node as ARG3 … never have-org-role-92 (lin… | 22 sentences x 6 | 50/132 | 0/132 | mixed | partly followed; right for 4 docs, contradicts the gold of 3 docs |
| 23 | c | X 等 人 / any list ending in 等 followed by a head noun → (head :ARG2-of (include-91 :ARG1 (and … :opN (等)))) … | 10 sentences x 6 | 36/60 | 12/60 | mixed | partly followed; the two notes compete |
| 24 | c | 由于 / 因为 … 所以 → (have-cause-91 :ARG1 result :ARG2 cause); CLAUSES ， 因此 RESULT → (have-reason-91 …) as the RO… | 14 sentences x 6 | 51/84 | 8/84 | mixed | followed; gold uses the -91 form in only 5 of 14 |
| 25 | c | Condition: 若 X → (have-condition-91 :ARG1 main :ARG2 X) (line 126) | 3 sentences with 如果 x 6 | 18/18 | 11/18 | True | followed and right (small count) |
| 26 | c | 最 + adjective → (X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最))) (line 108) | 11 sentences x 6 | 16/66 | 1/66 | mixed | mostly not followed; gold inconsistent |
| 27 | c | 继续 + verb → (继续-01 :ARG0 x :ARG1 V) as the head … Never :mod (继续) (line 235) | 5 sentences x 6 | 30/30 | 13/30 | mixed | followed; gold agrees in 2 of 5 |
| 28 | c | Reported speech … In NEWS reports the gold puts `:quote <reporting-event variable>` on every event inside t… | 41 sentences with a reporting verb x 6 | 70/246 | 45/246 | False | partly followed; wrong for 14 of the 15 test documents |
| 29 | c | Agent nouns are 者 or 人 / 员 plus a predicate: 受害者 → (者 :ARG1-of (受害-01)) … (lines 39-41); but 工作者, 幸存者, 遇难者,… | 12 sentences x 6 | 8/72 | 0/72 | False | not followed; the gold disagrees with the note anyway |
| 30 | d | Write (root :modal author) once. Then write (author :full-affirmative e) for EVERY event, embedded ones too… | events (nodes with :aspect), per run | 695/745 | 539/770 | True | followed and right |
| 31 | d | neutral-affirmative: 可 / 可以 / 能 / 可能, and the content of 怀疑 (lines 149, 267) | 22 sentences x 6 | 92/132 | 55/132 | False | followed but agrees with the gold in 6 of 22 sentences |
| 32 | d | NEVER write a triple that links two different sentences … give the main event of EVERY sentence its own (do… | temporal triples, per run | 866/866 | 508/566 | True | followed and right |
| 33 | d | With a date: (document-creation-time :before date-entity), then (date-entity :overlap e) (line 152) | sentences with a date, per run | 63.8/轮 | 32.8/轮 | False | followed but wrong for the test gold |
| 34 | d | Descriptions of what is true now … → (document-creation-time :overlap e) … Never use root, past-reference o… | temporal triples, per run | 857/866 | 421/566 | True | followed and right |
| 35 | d | Chain every other event of the sentence: (main :overlap e), (main :after earlier), (main :before later) (li… | event pairs inside a sentence, per run | 633/866 | 291/566 | False | followed in form, but :overlap is used as the default |
| 36 | d | Add a :coref triple for every pronoun, every 此 / 该 / 其 noun, and every repeated mention of a central entity… | coref triples, per run | 196.8/轮 | 201.8/轮 | False | followed (also without notes); far more than the test gold |
| 37 | e | 台湾, 中国 大陆, 加东, 加西 → country-region (line 186) | 台湾 12 sentences x 6 | 15/72 | 2/72 | mixed | mostly not followed; gold inconsistent |
| 38 | e | 地球 / 火星 / 月球 → planet (line 258) | 地球 6, 月球 9 sentences x 6 | 46/90 | 5/90 | mixed | partly followed; gold inconsistent |
| 39 | e | 中国 政府 → (government-organization :name (name :op1 "政府") :mod (country "中国")) (line 166) | 13 sentences with 政府 x 6 | 57/78 | 3/78 | False | followed but wrong for most of the test gold |
| 40 | e | 约 100 → :quant (约 :op1 100) (line 83) | 3 sentences x 6 | 18/18 | 0/18 | False | followed but wrong for the test gold |
| 41 | e | 首次 / 首起 → :ord (ordinal-entity :value 1) (line 112) | 7 sentences x 6 | 31/42 | 21/42 | False | followed but wrong for the test gold |
| 42 | e | 包括 → 包括-01 (:ARG0 whole, :ARG1 part) (lines 101, 217) | 10 sentences x 6 | 50/60 | 37/60 | True | followed and right |
| 43 | e | Plans and applications: 计划-01 takes :aspect endeavor, not performance (line 243) | 3 sentences x 6 | 1/18 | 0/18 | False | not followed; the test gold disagrees with the note |
| 44 | e | 同时 / 之后 / 随即 / 最终 … used alone as adverbs → :temporal with THAT word (line 118); 其中 (among them) → :mod (其中… | 同时 6, 其中 4 sentences x 6 | 42/60 | 0/60 | mixed | followed; right for 同时, wrong for 其中 |

**1.** 有笔记时 105/1416 句含无变量节点（共 144 个：111 个抽象概念如 `(and`、`(temporal-quantity`、`(identity-91`、`(have-org-role-91`，13 个谓词作根如 `(出席-01`，20 个叶子如 `(两次)`、`(主任)`、`(副)`）；对照只有 3 句。其中 13 句整句解析失败。唯一改善的是对照里的常量式叶子（`:mod 唯一`、`:mod 不同`，803 处）降到 58 处——即“叶子要写成节点”被学到了，但“节点要带变量”反而变差。任务说明里点名的 `:mod (跨性别)` 这类无变量叶子在这套笔记下很少（20 个叶子），主要坏在抽象节点和整篇塌缩（p1r1 的 zh-0026 全篇 36 句单行、根节点无变量）。笔记自身的模板全部是无变量写法（`(and :op1 …)`、`:mod (恐怖)`），并且反复引用错误形式，这很可能是诱因。

- 例：zh-0026 s23（p1r1）：中国 大陆 方面 出席 者 分别 是 习近平 、 全国 政协 主席 王沪宁 、 中共 中央 办公厅 主任 蔡奇 、 中共 中央 台办 主任 宋涛 、 中共 中央 台办 副 主任 潘贤掌 。
  - 有笔记：`(出席-01 :ARG0 (s23x / 人 :quant 5 :mod (s23m / 中国 大陆 方面)) :ARG1 (s23r / 会面 :mod (s23z / 这)) :aspect performance) `
  - 对照：`(s23a / and :op1 (s23o / 出席-01 :ARG0 (s23p / person :name (s23n / name :op1 "习近平")) :ARG1 (s23m / 会面-01 :aspect performance) :aspect state) :op2 (s23q / 出席-01 :ARG0 (s23r…`
  - 金标：`(s23i3 / identity-91 :ARG1 (s23x / 出席-者 :place (s23c3 / country-region :name (s23n6 / name :op1 "中国" :op2 "大陆"))) :ARG2 (s23a / and :op1 (s23i4 / individual-person :name …`

**2.** 对照在 765/1416 句的图里写 `:modal-strength`，有笔记只剩 1 句。测试金标 221/236 句不写；zh-0036 等 15 句金标图内带 `:modal-strength`（金标自身不一致）。

- 例：zh-0036 s7（p1r1）：更 重要 的 是 ， 在 现行 制度 语境 中 ， 没有 住房 就 等于 是 没有 立锥之地 。
  - 有笔记：`…更) :ARG1-of (s7x / 重要-01)) :ARG2 (s7y / 等于-01 :ARG1 (s7h / 有-03 :polarity - :ARG1 (s7nz / 住房)) :ARG2 (s7d / 有-03 :polarity - :ARG1 (s7ll / 立锥之地))) :place (s7ctx / 语境 :mod (s7xz / 现行) :mod (s…`
  - 对照：`…person) :ARG2 (s7hs / 住房) :aspect state :modal-strength full-negative) :ARG1 (s7b / have-91 :ARG1 s7pp :ARG2 (s7lz / 立锥之地) :aspect state :modal-strength full-negative) :topic (s7m / have-mod…`
  - 金标：`(s7x / identity-91 :modal-strength full-affirmative :aspect state :ARG1 (s7x11 / thing :mod (s7x1 / 重要 :degree (s7x13 / 更))) :ARG2 (s7x2 / 等于-01 :modal-strength full-affirmative :aspect stat…`

**3.** 含 `?` 的句子 28 句（对照 8 句），图里夹带 `Note:` 说明 19 句（对照 1 句），`...` 3 句（对照 2 句）。笔记越强调，这些形式越多：例如 p1r2 zh-0026 s11 在图后写 “Note: this graph has bare leaves and some forms outside the specification…”，正是笔记里描述的自我检讨口吻。

- 例：zh-0027 s13（p1r1）：禁令 引发 了 跨 女群体 的 恐慌 ， 有 活动 人士 在受 媒体 访问 时 表示 禁令 出台 后 的 几个月 自杀者 “ 明显 比 往年 同样 的 时间段 多 ”
  - 有笔记：`… (s13jy / 禁令) :ARG1 (s13kh / 恐慌 :ARG1-of? ) :ARG2 (s13ww / 群体 :mod (s13nv / 跨女))) `
  - 对照：`…引发-01 :ARG0 (s13jy / 禁令) :ARG1 (s13kh / 恐慌 :experiencer (s13q / group :mod (s13nw / 跨女))) :aspect performance :modal-strength full-affirmative) (s13a / 表示-01 :ARG0 (s13ax / person :mod (s13h…`
  - 金标：`…引发-01 :ARG0 (s13x2 / 禁令) :ARG1 (s13x3 / 恐慌 :mod (s13x14 / 女群体 :mod (s13x4 / 跨))) :aspect performance) :op2 (s13x6 / 表示-01 :ARG0 (s13x7 / 人士 :mod (s13x5 / 活动)) :ARG1 (s13x11 / 多-01 :temporal …`

**4.** 带空格概念的句子 56 句（对照 28 句），解析后整句丢失 55 句（对照 39 句），集中在 zh-0026（专名多：`(s12p / 人民 大会堂)`、`(s23m / 中国 大陆 方面)`）和 zh-0029（`(s17zh / 这 种)`）。对照的失败方式是把多个词并成一个无空格词（`(s3u / 本影)`、`三大瀑布`），笔记要求“每个词一个节点”后，模型改成按词写，但写不出结构时就把两个词放进一个括号。

- 例：zh-0029 s17（p2r1）：但 这 种 情况 究竟 是 什么样 的 面积 和 规模 ， 是否 真 如 “ 提货姐 ” 所 晒 的 那样 “ 给力 ” 呢 ？ 就 谁 也 说 不 清楚 了 。
  - 有笔记：`…ntity-91 :ARG1 (s17t / 情况 :mod (s17zh / 这 种)) :ARG2 (s17and / and :op1 (s17mj / 面积) :op2 (s17gm / 规模)) :topic (s17x / umr-choice :op1 (s17g / 给力-00 :degree (s17gi / intensifier)) :op2 (s17ng…`
  - 对照：`… :op1 (s17i / identity-91 :ARG1 (s17c / 情况 :mod (s17c1 / 这种)) :ARG2 (s17s / and :op1 (s17ar / 面积) :op2 (s17g / 规模) :mod (s17u / umr-unknown)) :mode interrogative :aspect state) :op2 (s17neg …`
  - 金标：`…-of (s17c / contrast-91) :ARG1 (s17x2 / 情况 :ARG0-of (s17x5 / 如-01 :aspect state :ARG1 (s17t / thing :ARG0-of (s17x9 / 给力-00 :aspect state :polarity umr-unknown :mode interrogative) :ARG1-of …`

**5.** 未在规范或金标里出现的英文词概念：对照 246 个（media 30、hour 19、dollar 18、police 15、many 12、kilometer 10 …），有笔记 20 个（AI 9、DJ 6、media 2）。单位也改成中文（`:unit (s7u / 公里)`）。

- 例：zh-0034 s7（p1r1）：闭幕 礼 进入 一小时 的 派对 表演 ， 24 名 电子 音乐 制作人 参与 ， 由 76 岁 的 殿堂级 艺术家 Jean-Michel André 打头阵 ， Kavinsky 、 Kungs 等 DJ 悉数登场
  - 有笔记：`…表演-01 :mod (s7pa / 派对) :duration (s7d / temporal-quantity :quant (s7o / 一) :unit (s7u / 小时)) :aspect performance) :aspect performance) :op2 (s7p / 参与-01 :ARG0 (s7w / 制作人 :quant 24 :unit (s7n…`
  - 对照：`…01 :mod (s7pty / 派对) :duration (s7dur / temporal-quantity :quant 1 :unit (s7h / hour)) :aspect performance :modal-strength full-affirmative) :aspect performance :modal-strength full-affirmat…`
  - 金标：`…表演-01 :mod (s7x3 / 派对) :duration (s7t / temporal-quantity :quant 1 :unit (s7x6 / 小时)))) :op2 (s7x7 / 参与-01 :ARG1 s7x4 :ARG0 (s7x8 / 制作人 :mod (s7x9 / 音乐 :mod (s7x10 / 电子)) :quant 24 :unit (s7…`

**6.** `-00` 谓词从 617/5678（10.9%）降到 85/6079（1.4%）；金标约 3%。但“查每个谓词”并没有增加查询：每篇查询的词条数 44.3 对 46.2，准则检索从 9.6 次降到 1.8 次。也就是说 -01 是按笔记的默认值写的，不是查出来的。

- 例：zh-0021 s9（p1r1）：此后 本 影 继续 向 东北 斜贯 墨西哥 、 美国 和 加拿大 东南部 ， 进入 北大西洋 ， 逐渐 转向 东北 移动 ， 在 日落 时分 结束 于 爱尔兰 西南 约 810 公里 的 洋面 。
  - 有笔记：`…secutive :op1 (s9j / 继续-01 :ARG1 (s9s / 斜贯-01 :ARG1 (s9b / 影 :mod (s9bn / 本)) :direction (s9ne / 东北) :ARG2 (s9and / and :op1 (s9mx / country :name (s9mxn / name :op1 "墨西哥")) :op2 (s9us / cou…`
  - 对照：`(s9c / consecutive :op1 (s9k / 斜贯-00 :ARG0 (s9u / 本影 :part-of (s9mo / moon)) :ARG1 (s9cs / and :op1 (s9mx / country :name (s9n / name :op1 "墨西哥")) :op2 (s9us / country :name (s9n2 / name :op…`
  - 金标：`… 继续-00 :ARG0 (s9x2 / 本-影) :ARG1 (s9x4 / 斜贯-00 :ARG1 (s9a2 / and :op1 (s9c / country :name (s9n2 / name :op1 "墨西哥")) :op2 (s9c2 / country :name (s9n / name :op1 "美国")) :op3 (s9c3 / country :n…`

**7.** 被丢弃的未定义变量三元组：303/12980（2.3%）对 210/10073（2.1%）。笔记没有改变这一点。

- 例：zh-0021 s11（p1r1）
  - 有笔记：`(s11inc :overlap s11ab)  (author :neutral-affirmative s11ab)  — s11ab is not defined`
  - 对照：`zh-0026 p1r1: (s1d :overlap s1j) — s1j is not defined`
  - 金标：`-`

**8.** 对照全部写 `person :name`（310/348）。金标 57/58 句用 individual-person；例外是 zh-0034（金标 `person :name … Jean-Michel André`），那里照笔记写反而错。

- 例：zh-0023 s6（p1r1）：中国 则 是 第三个 尝试 追赶 美 苏 的 国家 ， 但 载人 计划 在 1973 年 被 中途 取消 ， 直到 三十 年 后 的 2003 年 ， 中国 的 航天员 杨利伟 乘坐 神舟五号 ， 成功 围绕 地球 十四 圈 并 安全 返回 地球 ， 标志 着 中国 成为 第三个 有 能力 独立 完成 载人 航天 的 
  - 有笔记：`…mance) :op2 (s6lb / 乘坐-01 :ARG0 (s6yl / individual-person :name (s6yn / name :op1 "杨利伟")) :ARG1 (s6sz / ship :name (s6szn / name :op1 "神舟五号")) :temporal (s6dt / 直到 :op1 (s6d / date-entity :y…`
  - 对照：`…v / and :op1 (s6f / 乘坐-01 :ARG0 (s6yl / person :name (s6yln / name :op1 "杨利伟") :mod (s6cn / nationality :name (s6cnn / name :op1 "中国")) :mod (s6hh / 航天员)) :ARG1 (s6sz / spaceship :name (s6sz…`
  - 金标：`…/ and :op1 (s6x14 / 乘坐-01 :ARG0 (s6i3 / individual-person :name (s6n11 / name :op1 "杨利伟") :ARG1-of (s6i4 / individual-person :name (s6n12 / name :op1 "have-org-role-91") :ARG2 (s6c9 / countr…`

**9.** 有笔记：person 20、individual-person 7、thing 5，其余 34 次没有代词节点（直接重入先行词变量或漏掉）。金标 11 句里 person 4、individual-person 2、`pronoun` 1、其余不写。笔记第 13/212 行与第 138 行互相矛盾，输出也跟着分裂。

- 例：zh-0026 s2（p1r1）：习近平 2012年 起 任 中共 中央 总书记 （ 中国 大陆 领导人 ）， 这 是 他 任内 继 2015年 两岸 领导人 会面 之后 的 第二 次 与 马英九 会面 。
  - 有笔记：`…1 (s2th / thing :refer-number singular :refer-person 3rd) :ARG2 (s2m / 会见-01 :ARG0 (s2he / individual-person :refer-person 3rd :refer-number singular) :ARG1 (s2my / individual-person :name (…`
  - 对照：`(s2s / 是-01 :ARG1 (s2m / 会面-01 :ARG0 (s2a / and :op1 (s2p / person :name (s2n / name :op1 "习近平") :ARG0-of (s2r / 任-01 :ARG1 (s2t / 总书记) :temporal (s2y / date-entity :year 2012) :aspect state`
  - 金标：`(s2a2 / and :op1 (s2x9 / 任-01 :ARG0 (s2i4 / individual-person :name (s2n2 / name :op1 "习近平")) :ARG1 (s2x11 / 总书记 :ARG1-of (s2i5 / identity-91 :ARG2 (s2x12 / 领导人 :place (s2c / country-region …`

**10.** 金标 41/60 句有量词 `:unit`。对照几乎从不写。数字用阿拉伯数字还是汉字，笔记第 180 行要求按原文，金标两种都有。

- 例：zh-0022 s9（p1r1）：正是 由于 人类 对 玳瑁 的 过度 需求 ， 导致 玳瑁 在 世界 范围 内 的 数量 持续 减少 ， 已有 灭绝 的 危险 ， 目前 两种 玳瑁 亚种 的 保护 现状 均 已 由 世界自然保护联盟 （ IUCN ） 评为 极危 状态 。
  - 有笔记：`…h / 保护) :possessor (s9sub / 亚种 :quant 2 :unit (s9su / 种) :part-of s9t)) :ARG2 (s9st / 状态 :mod (s9jw / 极危)) :temporal (s9mq / 目前) :mod (s9jn / 均) :mod (s9yy / 已) :aspect performance)) `
  - 对照：`… (s9st / 状态 :mod 保护 :possessor (s9sub / 亚种 :quant 2 :mod s9t)) :ARG2 (s9jw / 状态 :mod 极危) :temporal (s9cur / 目前) :aspect performance)) `
  - 金标：`…9x23 / 亚种 :part s9a2 :quant (s9x24 / 两) :unit (s9x25 / 种)) :aspect habitual)) :ARG2 (s9x17 / 状态 :mod (s9x18 / 极危)) :temporal (s9x16 / 目前) :mod (s9x19 / 已) :quant (s9x20 / 均) :aspect performa…`

**11.** 也 116/156、都 45/72、还 55/60、则 9/42、却 17/24；对照合计 8/354。金标：也 10/26、都 6/12、还 4/10、则 2/7、却 1/4，其余不标。笔记把训练文档的做法推广成了硬规则，测试金标只有四成这样标。

- 例：zh-0021 s10（p1r1）：其中 ， 世界 三 大 瀑布 之 一 尼亚加拉 瀑布 也 被 本 影 完全 覆盖 。
  - 有笔记：`… 大))) :aspect state)) :mod (s10qz / 其中) :mod (s10ye / 也) :mod (s10wc / 完全) :aspect performance) `
  - 对照：`(s10k / 覆盖-01 :ARG0 (s10u / 本影) :ARG1 (s10n / waterfall :name (s10nn / name :op1 "尼亚加拉" :op2 "瀑布") :part-of (s10sg / 三大瀑布 :mod (s10wr / 世界))) :aspect performance :modal-strength full-affirma…`
  - 金标：`(s10x / 覆盖-01 :ARG0 (s10x2 / 本-影) :ARG1 (s10r / river :name (s10n / name :op1 "尼亚加拉" :op2 "瀑布") :ARG1-of (s10i2 / include-91 :ARG2 (s10x4 / 瀑布 :mod (s10a / and :op1 (s10x5 / 世界) :op2 (s10x6 …`

**12.** 将 65/108、会 51/78、曾 39/48、要 23/36、无法 16/18；对照 0。金标：将 6/18、会 1/13、要 0/6、无法 1/3 作 :mod；曾 1/8 作 :mod，4/8 作 `:temporal (曾)`。另外第 196 行说“会 and 可 are NOT nodes”（节目回顾），模型不分文体一律写 `:mod (会)`。

- 例：zh-0023 s9（p1r1）：发射 和 修理 哈勃 太空 望远镜 的 两次 航天 飞机 任务 也 曾 达到 600 公里 左右 的 飞行 高度 。
  - 有笔记：`…u / 公里) :mod (s9zz / 左右))) :mod (s9ce / 曾) :mod (s9ye / 也) :aspect performance) `
  - 对照：`(s9d / 达到-01 :ARG0 (s9m / 任务 :quant 2 :mod (s9sh / 航天飞机) :purpose (s9and / and :op1 (s9f / 发射-01 :ARG1 (s9t / 望远镜 :name (s9tn / name :op1 "哈勃" :op2 "太空" :op3 "望远镜"))) :op2 (s9x / 修理-01 :ARG1…`
  - 金标：`…) :mod (s9x12 / 左右)) :temporal (s9x13 / 曾) :aspect performance :mod (s9x7 / 也))`

**13.** 对照 59 次直接丢掉、38 次写成带 refer 的 thing。金标 15/20。

- 例：zh-0021 s3（p1r1）：月球 本影 接触 地表 而 使 该 区域 完全 得 不 到 阳光 ， 就 会 形成 日全食 ， 同时 在 本影 两侧 数千 公里 的 半影 范围 内 遮挡 部分 阳光 ， 形成 日偏食 。
  - 有笔记：`…polarity - :ARG0 (s3r / 区域 :mod (s3rd / 该)) :ARG1 (s3y / 阳光) :mod (s3w / 完全) :aspect state) :aspect performance) :mod (s3jiu / 就) :mod (s3hui / 会) :aspect performance) :op2 (s3q / 遮挡-01 :ARG…`
  - 对照：`…3a / and :op1 (s3f / 形成-01 :ARG1 (s3j / 接触-01 :ARG0 (s3u / 本影 :part-of (s3mo / moon)) :ARG1 (s3ea / 地表) :aspect performance :modal-strength full-affirmative) :ARG2 (s3t / 日全食-00 :aspect perf…`
  - 金标：`…/ 得到-01 :ARG0 (s3x13 / 区域 :mod (s3x14 / 该)) :ARG1 (s3x8 / 阳光) :aspect performance :polarity -) :aspect performance)) :op2 (s3h2 / have-condition-91 :ARG1 (s3x15 / 形成-01 :ARG2 (s3x16 / 日偏食) :…`

**14.** 后 104/138（金标 16/23）、时 59/96（金标 5/16）、前 17/66（金标 5/11）、以来 21/24（金标 2/4，另有 date-interval）、内 17/30（金标 1/5）。对照合计 2/354，另有 6 次写成英文 `after`。

- 例：zh-0024 s17（p1r1）：在 中国 政府 下达 重组 令 后 ， 蚂蚁 集团 一直 进行 一 系列 全面 改革 。
  - 有笔记：`… :aspect performance) :temporal (s17h / 后 :op1 (s17xl2 / 下达-01 :ARG0 (s17gv / government-organization :name (s17gvn / name :op1 "政府") :mod (s17cn2 / country :name (s17cnn2 / name :op1 "中国"))…`
  - 对照：`…(s17q / 系列 :quant 1) :mod (s17qm / 全面)) :temporal (s17x / 下达-01 :ARG0 (s17gv / government-organization :mod (s17cn / country :name (s17cnn / name :op1 "中国"))) :ARG1 (s17zh / 重组令) :aspect per…`
  - 金标：`…)) :aspect habitual :temporal (s17x11 / 后 :op1 (s17x12 / 下达-01 :ARG0 (s17g / government-organization :name (s17n / name :op1 "政府") :place (s17c / country :name (s17n2 / name :op1 "中国"))) :AR…`

**15.** 这是规范里就有的写法，对照也这么写。测试金标 0/6：写 `:mod (非常)`、`:degree (很)`、`:mod (很大)`。

- 例：zh-0022 s2（p1r1）：此 物种 分布 非常 广泛 ， 其中 太平洋 玳瑁 分布 于 印太 海域 ， 大西洋 玳瑁 分布 于 大西洋 中 。
  - 有笔记：`…2c / 此)) :manner (s2b / 广泛-01 :ARG1 s2w :degree intensifier :aspect state) :aspect state) :op2 (s2e / 分布-01 :ARG0 (s2p / 玳瑁 :mod (s2pp / 太平洋)) :ARG1 (s2h / 海域 :mod (s2i / 印太)) :mod (s2q / 其中…`
  - 对照：`…2sp / species :mod 此) :manner (s2w / 广泛 :degree intensifier) :aspect state) :op2 (s2d2 / 分布-01 :ARG0 (s2pa / species :name (s2pn / name :op1 "太平洋玳瑁")) :ARG1 (s2yin / sea :mod 印太) :aspect sta…`
  - 金标：`…6 / 此)) :manner (s2x3 / 广泛 :mod (s2x4 / 非常)) :aspect state :example (s2a / and :op1 (s2x17 / 玳瑁 :mod (s2o / ocean :name (s2n / name :op1 "太平洋")) :ARG0-of (s2x7 / 分布-01 :ARG1 (s2x12 / 海域 :mod…`

**16.** `:polarity -`：185/210 对 145/210（金标 33/35）。否定模态三元组：161/210 对 107/210；金标 30/35 句有否定模态，其中 24 句是 full-negative，其余是 neutral-/partial-negative（不 可能、不 会 … 吧）。

- 例：zh-0036 s11（p1r1）：咋 不 和 美国 比 福利 ？
  - 有笔记：`(s11b / 比-01 :polarity - :cause (s11w / umr-unknown) :ARG1 (s11f / 福利) :companion (s11c / country :name (s11n / name :op1 "美国"))) `
  - 对照：`(s11b / 比-01 :ARG0 (s11p / person) :ARG1 (s11w / 福利) :ARG2 (s11c / country :name (s11n / name :op1 "美国")) :polarity - :aspect performance :modal-strength full-affirmative :mode interrogative…`
  - 金标：`…rogative :modal-strength full-negative :polarity - :ARG1 (s11x4 / country :name (s11x5 / name :op1 "美国")))`

**17.** 对照把 `·` 丢掉。金标 8/10。反例：zh-0035 s24 原文是三个词 `萨姆 · 阿尔特曼`，p1r1 却写成一个 op `"萨姆·阿尔特曼"`——套用了同一行的后半句“A dot inside one token stays inside one op”。

- 例：zh-0035 s2（p1r1）：美国 总统 当选人 唐纳德 · 特朗普 与 美国 副 总统 当选人 J · D · 万斯 在 这天 正式 宣誓 就职 ， 标志着 二人 领导 的 共和党 政府 4年 任期 的 开始
  - 有笔记：`…rson :name (s2tn / name :op1 "唐纳德" :op2 "·" :op3 "特朗普") :ARG1-of (s2h / have-org-role-91 :ARG2 (s2us / country :name (s2usn / name :op1 "美国")) :ARG3 (s2z / 总统))) :op2 (s2v / individual-perso…`
  - 对照：`…son :name (s2pn / name :op1 "唐纳德" :op2 "特朗普")) :op2 (s2p2 / person :name (s2pn2 / name :op1 "J" :op2 "D" :op3 "万斯"))) :ARG1 (s2jz / 就职-01 :ARG0 s2a) :temporal (s2t / day :mod (s2dz / 这)) :as…`
  - 金标：`…erson :name (s2n / name :op1 "唐纳德" :op2 "·" :op3 "特朗普") :ARG1-of (s2h / have-org-role-92 :ARG3 (s2x1 / 当选人 :mod (s2x18 / 总统)) :ARG2 (s2c / country :name (s2n1 / name :op1 "美国")))) :op2 (s2i2…`

**18.** 对照写 and-contrast 32、contrast-91 32、and-but 9。金标 but-91 12 句、contrast-91 9 句（zh-0029、zh-0036 全用 contrast-91）、不标 2 句。笔记的“Never write contrast-91”与这两篇金标直接冲突。

- 例：zh-0036 s5（p1r1）：专家们 总是 劝 年轻人 要 有 购房 理性 ， 但 现实 却 告诉 人们 ， 房价 水涨船高 ， 开发商 总是 比 专家 更 靠谱 。
  - 有笔记：`(s5b / but-91 :ARG1 (s5a / 劝-01 :ARG0 (s5e / 专家们) :ARG1 (s5y / 年轻人) :ARG2 (s5v / 有-03 :ARG0 s5y :ARG1 (s5r / 理性 :mod (s5…`
  - 对照：`(s5o / and-but :op1 (s5q / 劝-01 :ARG0 (s5e / person :refer-number plural :mod (s5ex / 专家)) :ARG1 (s5y / 年轻人) :ARG2 (s5h …`
  - 金标：`(s5x / contrast-91 :ARG1 (s5x2 / 劝-01 :aspect habitual :mod (s5x3 / 总是) :ARG0 (s5x8 / 专家 :refer-number plural) :ARG1 (s5…`

**19.** 金标 0/4：zh-0024 s3 根本不标 但；zh-0029 s5 写 `contrast-91 :ARG2 …`（只有 ARG2）；zh-0029 s17 把 contrast-91 挂在 :ARG1-of 上。这是一条从单篇训练文档（doc 18）来的做法。

- 例：zh-0024 s3（p1r1）：但 不 清楚 其 是否 会 在 访问 结束 后 再次 离开 中国 。
  - 有笔记：`(s3b / but-91 :ARG1 (s3q / 清楚-01 :polarity - :ARG1 (s3l / 离开-01 :ARG0 (s3x / person :refer-person 3rd :refer-number singular) :ARG1 (s3cn / country :n…`
  - 对照：`(s3c / 清楚-02 :polarity - :ARG1 (s3l / 离开-01 :ARG0 (s3m / person :refer-person 3rd :refer-number singular) :ARG1 (s3cn / country :name (s3cnn / name :o…`
  - 金标：`(s3c / 清楚-01 :ARG1 (s3x / 离开-01 :ARG0 (s3p / pronoun :refer-person "3rd" :refer-number singular) :ARG1 (s3c2 / country :name (s3n / name :op1 "中国")) :…`

**20.** 对照另写 have-mod-91 28、是-01 22、have-role-91 12。金标 40/56 句有 identity-91（其余的 是 是强调/判断副词用法，或金标写 是-01）。

- 例：zh-0021 s1（p1r1）：2024 年 4 月 8 日 日食 是 一次 日全食 ， 发生 于 2024 年 4 月 8 日 （ 基里巴斯 部分 区域 和 托克劳 看到 的 日偏食 在 4 月 9 日 ） 。
  - 有笔记：`(s1a / and :op1 (s1i / identity-91 :ARG1 (s1e / 日食 :temporal (s1d / date-entity :year 2024 :month 4 :day 8)) :ARG2 (s1f / 日全食) :aspect state) :op2 (s1o / 发生-01 :ARG1 s1e :temporal s1d :aspec…`
  - 对照：`(s1a / and :op1 (s1i / identity-91 :ARG1 (s1e / 日食-00 :temporal (s1d / date-entity :year 2024 :month 4 :day 8) :aspect performance :modal-strength full-affirmative) :ARG2 (s1q / 日全食-00 :aspe…`
  - 金标：`(s1a2 / and :op1 (s1i3 / identity-91 :ARG1 (s1x / 日食 :ARG0-of (s1x4 / 发生-01 :temporal (s1d2 / date-quantity :day 8 :month 4 :year (s1x5 / 2024)) :aspect performance) :temporal (s1t2 / tempor…`

**21.** have-91/exist-91：56/156（对照 62/156）；另写 有-03 22 次、有-06 12 次（对照写 有-01 14 次）。金标：have-91 5、exist-91 4、有-01 4、有-03 1、不标 12。三条笔记给了四种写法，模型的选择与金标的选择基本不相关（如 zh-0023 s2 有 能力：输出 有-06 + identity-91，金标 有-01 + :purpose）。

- 例：zh-0023 s2（p1r1）：目前 为止 只有 苏联 及其 继承 国 俄罗斯 、 美国 、 中华人民共和国 三个 国家 有 能力 独立 完成 载人 航天 。
  - 有笔记：`(s2r / 有-06 :ARG0 (s2g / 国家 :quant 3 :unit (s2ut / 个) :ARG1-of (s2id / identity-91 :ARG2 (…`
  - 对照：`(s2h / have-91 :mod (s2o / only) :temporal (s2t / 目前为止) :ARG1 (s2a / and :op1 (s2sr / and …`
  - 金标：`(s2x / 有-01 :ARG0 (s2x2 / 国家 :quant (s2x3 / 三 :example (s2a2 / and :op1 (s2c / country :na…`

**22.** 对照 29 次写 have-org-role-92，其余不写。有笔记 50/132 写 -91（-92 只剩 1 次），79 次仍是 `:mod` 或干脆省略（zh-0026 的长名单被简化掉）。金标 -91 15 句（zh-0023/26/32/33），-92 7 句（zh-0027/34/35）。

- 例：zh-0035 s2（p1r1）：美国 总统 当选人 唐纳德 · 特朗普 与 美国 副 总统 当选人 J · D · 万斯 在 这天 正式 宣誓 就职 ， 标志着 二人 领导 的 共和党 政府 4年 任期 的 开始
  - 有笔记：`…德" :op2 "·" :op3 "特朗普") :ARG1-of (s2h / have-org-role-91 :ARG2 (s2us / country :name (s2usn / name :op1 "美国")) :ARG3 (s2z / 总统))) :op2 (s2v / individual-person :name (s2vn / name :op1 "J" :o…`
  - 对照：`…son :name (s2pn / name :op1 "唐纳德" :op2 "特朗普")) :op2 (s2p2 / person :name (s2pn2 / name :op1 "J" :op2 "D" :op3 "万斯"))) :ARG1 (s2jz / 就职-01 :ARG0 s2a) :temporal (s2t / day :mod (s2dz / 这)) :as…`
  - 金标：`…德" :op2 "·" :op3 "特朗普") :ARG1-of (s2h / have-org-role-92 :ARG3 (s2x1 / 当选人 :mod (s2x18 / 总统)) :ARG2 (s2c / country :name (s2n1 / name :op1 "美国")))) :op2 (s2i2 / individual-person :name (s2n2…`

**23.** 输出 :example 19、include-91 16、只留 `(等)` 节点 11、丢掉 14。金标 :example 6、include-91 1、不标 3。两条笔记靠“人/语言”与“宽泛类别词”来分工，模型分不清：金标用 :example 的地方有一半被写成 include-91。

- 例：zh-0023 s7（p1r1）：目前 除 俄 美 中 三国 外 ， 还有 欧洲 空间局 、 日本 、 印度 、 伊朗 、 马来西亚 等 国家 和 机构 也 在 计划 实施 载人 航天 。
  - 有笔记：`…e (s7mln / name :op1 "马来西亚")) :op6 (s7d / 等)) :ARG1 (s7i / 实施-01 :ARG0 s7l :ARG1 (s7hh / 航天 :mod (s7m / 载人)) :aspect process) :mod (s7ye / 也) :aspect endeavor) `
  - 对照：`(s7r / and :op1 (s7e / exist-91 :ARG1 (s7lo / 国家 :mod (s7ex / 除外)) :ARG2 (s7and / and :op1 (s7esa / organization :name (s7esan / name :op1 "欧洲空间局")) :op2 (s7jp / country :name (s7jpn / name …`
  - 金标：`(s7x / 计划-01 :ARG0 (s7h / have-example-91 :op1 (s7x4 / 国 :quant (s7x5 / 三) :example (s7c6 / country :name (s7n7 / name :op1 "俄" :op2 "美" :op3 "中"))) :op2 (s7a3 / and :op1 (s7o / organization…`

**24.** 输出另有 :reason 11、:cause 6。金标：:cause 5、have-cause-91 4、:reason 3、have-reason-91 1、have-result-91 1。因果在金标里多数是事件上的角色，笔记把它提升成根节点，改变了整句的结构（见 zh-0029 s6）。

- 例：zh-0029 s6（p1r1）：某些 人 甚至 因 年货 的 价格 与 年终奖 的 数字 不 匹配 而 正 郁闷 的 时候 ， 其 受 关注 度 就 可想而知 了 。
  - 有笔记：`(s6r / have-reason-91 :ARG1 (s6f / 关注-01 :ARG1 (s6pt / thing :refer-person 3rd :refer-number singular) :mod (s6z / 可想而知) :aspect state) :ARG2 (s6m / 匹配-01 :polarity - :AR…`
  - 对照：`(s6h / have-mod-91 :ARG1 (s6a / 关注度 :possessor (s6t / thing)) :ARG2 (s6k / 可想而知) :temporal (s6c / 郁闷-01 :ARG0 (s6p / person :mod (s6p1 / 某些)) :cause (s6m / 匹配-00 :ARG1 (s…`
  - 金标：`(s6x / 可想而知-01 :aspect state :mod (s6x2 / 就) :temporal (s6x3 / 郁闷-01 :aspect activity :mod (s6x4 / 甚至) :ARG0 (s6x5 / 人 :mod (s6x6 / 某些)) :cause (s6x7 / 匹配-01 :polarity - …`

**25.** 对照 7 次写 `:condition`。金标 3/3。只有 3 句。

- 例：zh-0021 s2（p1r1）：新月 当天 （ 即 朔日 ）， 地球 上 观测 到 月球 和 太阳 的 角 距离 极小 ， 此时 月球 如果 恰好 在 月球 交点 附近 ， 穿过 太阳 和 地球 之间 ， 与 地球 、 太阳 接近 一直线 ， 则 会 出现 日食 。
  - 有笔记：`(s2h / have-condition-91 :ARG1 (s2o / 出现-01 :ARG1 (s2e / 日食) :mod (s2hui / 会) :aspect performance) :ARG2 (s2a …`
  - 对照：`(s2c / have-condition-91 :ARG1 (s2ap / 出现-01 :ARG1 (s2e / 日食-00) :temporal (s2nd / 当天 :mod (s2nm / 新月)) :aspec…`
  - 金标：`(s2h / have-condition-91 :ARG1 (s2x / 出现-01 :ARG1 (s2x2 / 日食) :aspect performance) :ARG2 (s2a / and :op1 (s2x3…`

**26.** 输出多数保留整词 `:mod (最大)`、`:mod (最先)`、`(最高)`。金标 have-degree-91 只有 2/11，其余也是 `:mod (最大)`、`:mod (最先)`、`:degree (最)`。不照做反而更接近金标。

- 例：zh-0021 s8（p1r1）：然后 本影 向 东 偏 北 移动 ， 覆盖 墨西哥 海岸 外 雷维利亚希赫多 群岛 中 的 索科罗 岛 和 圣贝内迪克托 岛 ， 及 玛丽亚 群岛 西北 部 之后 ， 从 墨西哥 登 上 北美 大陆 ， 在 杜兰戈 州 塔萨 自治区 西北 部 达到 最大 食分 。
  - 有笔记：`…:ARG0 s8b :ARG1 (s8sf / 食分 :mod (s8mz / 最大)) :place (s8dr / 部 :mod (s8nx / 西北) :part-of (s8tz / city :name (s8tzn / name :op1 "塔萨" :op2 "自治区") :part-of (s8dz / state :name (s8dzn / name :op1…`
  - 对照：`…h / 达到-01 :ARG0 (s8fr / 食分 :mod (s8zj / 最大)) :place (s8dd / territory :name (s8n6 / name :op1 "杜兰戈州")) :aspect performance :modal-strength full-affirmative)) `
  - 金标：`…RG0 s8x0 :ARG1 (s8x9 / 食分 :mod (s8x18 / 最大)) :place (s8x19 / 杜兰戈州塔萨自治区 :direction (s8x20 / 西北)) :aspect performance))`

**27.** 金标：继续-00 作头 1、继续-01 作头 1、`:mod (继续)` 2、不标 1。

- 例：zh-0021 s9（p1r1）：此后 本 影 继续 向 东北 斜贯 墨西哥 、 美国 和 加拿大 东南部 ， 进入 北大西洋 ， 逐渐 转向 东北 移动 ， 在 日落 时分 结束 于 爱尔兰 西南 约 810 公里 的 洋面 。
  - 有笔记：`(s9c / consecutive :op1 (s9j / 继续-01 :ARG1 (s9s / 斜贯-01 :ARG1 (s9b / 影 :mod (s9bn / 本)) :direction (s9ne / 东北) :ARG2 (s9and / and :op1 (s9mx / country :name (s9mxn / name :op1 "墨西哥")) :op2 (…`
  - 对照：`(s9c / consecutive :op1 (s9k / 斜贯-00 :ARG0 (s9u / 本影 :part-of (s9mo / moon)) :ARG1 (s9cs / and :op1 (s9mx / country :name (s9n / name :op1 "墨西哥")) :op2 (s9us / country :name (s9n2 / name :op…`
  - 金标：`(s9a / and :op1 (s9x / 继续-00 :ARG0 (s9x2 / 本-影) :ARG1 (s9x4 / 斜贯-00 :ARG1 (s9a2 / and :op1 (s9c / country :name (s9n2 / name :op1 "墨西哥")) :op2 (s9c2 / country :name (s9n / name :op1 "美国")) :…`

**28.** 金标只有 zh-0024 的 4 句有 :quote（且写法是 `:quote (s7s / s7x)`）。有笔记时 zh-0024 24 句次、zh-0033 20、zh-0030 11、zh-0027 8、zh-0031 8、zh-0032 7 句次带 :quote，除 zh-0024 外金标都没有。`:quote (implicit-predicate)` 也被照搬（zh-0024 s4 据 报）。

- 例：zh-0024 s4（p1r1）：中国 政府 最近 表示 将 支持 民营 企业 ， 据 报 马云 曾 婉拒 回国 邀请 。
  - 有笔记：`…g / 回国-01 :ARG0 s4p)) :mod (s4zeng / 曾) :quote (s4ip / implicit-predicate) :aspect performance)) `
  - 对照：`…rmance) :op2 (s4bl / 报-01 :ARG1 (s4wv / 婉拒-01 :ARG0 (s4m / person :name (s4mn / name :op1 "马云")) :ARG1 (s4yq / 邀请-01 :ARG2 (s4hg / 回国-01 :ARG0 s4m :aspect performance) :aspect performance) :…`
  - 金标：`…/ 最近) :aspect performance) :op2 (s4x8 / 婉拒-01 :ARG0 (s4i2 / individual-person :name (s4n2 / name :op1 "马云")) :ARG1 (s4x9 / 邀请 :ARG0 s4x2 :ARG1 s4i2 :ARG2 (s4x10 / 回国-01 :aspect habitual) :as…`

**29.** 测试里的 投资者、自杀者、出席者、获胜者、支持者 金标都是整词（只有 zh-0027 s2 一处 `者 :ARG0-of 获取-01`）。模型也保留整词。笔记自己列了两组相反的例子。

- 例：zh-0024 s5（p1r1）：这 被 视为 政府 安抚 投资者 的 举动 ， 但 马云 回国 是否 能 恢复 企业家 们 对 中国 经济 的 信心 还 需 观察 。
  - 有笔记：`…s5gvn / name :op1 "政府")) :ARG1 (s5inv / 投资者) :aspect performance)) :aspect state) :ARG2 (s5nd / 需要-02 :ARG2 (s5ob / 观察-01 :ARG1 (s5r / 恢复-02 :ARG0 (s5ma / individual-person :name (s5mn / nam…`
  - 对照：`…government-organization) :ARG1 (s5inv / 投资者) :aspect performance) :aspect state) :op2 (s5ob / 观察-00 :ARG1 (s5r / 恢复-02 :ARG0 (s5rt / 回国-01 :ARG0 (s5m / person :name (s5mn / name :op1 "马云")) …`
  - 金标：`…/ 安抚-01 :ARG0 (s5x4 / 政府) :ARG1 (s5x5 / 投资者) :aspect habitual)) :aspect state) :ARG2 (s5x6 / 观察-01 :ARG1 (s5x7 / 能-01 :ARG1 (s5x8 / 恢复-01 :ARG0 (s5x9 / 回国-01 :ARG0 (s5i2 / individual-person …`

**30.** 有作者模态三元组的事件：93%（对照 70%）；金标 789/856（92%）。连词根节点上的模态三元组 0.8/轮（对照 5.2）。

- 例：zh-0033 s1（p1r1）：黎巴嫩 全国 大量 传呼机 及 对讲机 连续 两日 爆炸 ， 造成 至少 37 死 ， 近 3 , 000 人 受伤
  - 有笔记：`(root :modal author) (author :full-affirmative s1c) (author :full-affirmative s1e) (author :full-affirmative s1dead) (author :full-affirmative s1inj)`
  - 对照：`(root :modal author) (author :full-affirmative s1c) (author :full-affirmative s1x) (author :full-affirmative s1d) (author :full-affirmative s1i)`
  - 金标：`(root :modal author) (author :full-affirmative s1x) (author :full-affirmative s1x12)`

**31.** 金标：6 句没有任何非 full 的模态，5 句用 partial-affirmative，neutral-affirmative 只在 3 句出现，另有 neutral-negative。能/可 表能力或许可时金标不降强度（zh-0022 s7 可 作为 原材料：输出 neutral-affirmative，金标全是 full-affirmative）。

- 例：zh-0022 s7（p1r1）：玳瑁 的 甲壳 上 有 … 花纹 ， 是 一种 名贵 的 宝石 ， 可 作为 首饰 、 雕塑 等 饰品 的 原材料 …
  - 有笔记：`(author :neutral-affirmative s7zz)`
  - 对照：`-`
  - 金标：`only (author :full-affirmative …) for this sentence`

**32.** 跨句时间三元组：0.3/轮（对照 57.3/轮）；金标 15 篇一共只有 4 个。有时间三元组的事件 674/745（对照 458/770），与金标 674/856 持平。

- 例：zh-0024 s1（p1r1）
  - 有笔记：`(document-creation-time :before s1r) (s1ke :after s1r) (s1r :after s1v)`
  - 对照：`(s1rc :before s1wv) (s1rc :after s1sp) … 57 cross-sentence triples per run, e.g. p1r1 zh-0024`
  - 金标：`(document-creation-time :before s1x) (s1x :before s1x3) (s1x :after s1x8)`

**33.** 每轮写 37 个 `(document-creation-time :before <date>)` 和 64 个 `(<date> :overlap e)`。测试金标两种都是 0：日期几乎不进时间三元组（只有 5 个 `date :contained e` 和 4 个 `document-creation-time :depends-on date`），事件直接挂 document-creation-time。这约占输出时间三元组的 12%，全部无法匹配。

- 例：zh-0031 s1（p1r1）：自 2025 年 1 月 7 日起 ， 一系列 持续 的 野火 影响 了 美国 加利福尼亚州 洛杉矶 都会区 及 周边 地区
  - 有笔记：`(document-creation-time :before s1d) (s1d :overlap s1i)`
  - 对照：`(document-creation-time :before s1d)`
  - 金标：`(s1x3 :overlap s1x)`

**34.** present-/past-/future-reference/root 作时间锚点：8.8/轮（对照 88 + 42.7 + 9.2 + 4.7）。金标 present-reference 3、past-reference 9。剩下的 present-reference 全在 zh-0036（评论文体），那里金标用 document-creation-time :overlap。

- 例：zh-0022 s1（p1r1）
  - 有笔记：`(document-creation-time :overlap s1i) (document-creation-time :overlap s1y)`
  - 对照：`(document-creation-time :overlap present-reference) (present-reference :overlap s1h)`
  - 金标：`(document-creation-time :overlap …)`

**35.** 输出的关系分布：overlap 633、before 207（几乎全是 document-creation-time :before）、after 25。金标：overlap 228、before 214、after 190、contained 57、depends-on 28。在两端都能对上的金标事件对里，只有 23% 输出了同一关系（对照 9%），14% 关系不同（before/after → overlap 占一半），63% 这对事件没有连。

- 例：zh-0033 s5（p1r1）：国内 广播 纳斯鲁拉 演讲 的 同时 ， 以色列 也 派出 战机 ， 飞越 黎巴嫩 首都 贝鲁特 并 空袭 黎巴嫩 南部
  - 有笔记：`派出-01 :overlap 广播-01; 派出-01 :overlap 演讲-01; 派出-01 :overlap 飞越-01; 派出-01 :overlap 空袭-01`
  - 对照：`-`
  - 金标：`派出-01 :overlap 广播-01; 飞越-01 :before 派出-01; 广播-01 :overlap 演讲-01; 空袭-01 :before 飞越-01`

**36.** 输出约 197 个/轮，对照 202，金标 15 篇共 68 个（zh-0021、zh-0030 为 0，zh-0029 20 个）。按“哪两句之间有链接”粗算：精确率 0.17、召回率 0.44（对照 0.16 / 0.40）。金标 same-event 占 37%，输出只占 10%。

- 例：zh-0021 s10（p1r1）：其中 ， 世界 三 大 瀑布 之 一 尼亚加拉 瀑布 也 被 本 影 完全 覆盖 。
  - 有笔记：`(s9b :same-entity s10b)`
  - 对照：`-`
  - 金标：`no coref triple in the whole document`

**37.** 输出 39 次写普通节点 `(台湾)`，17 次别的。金标 country-region 6、province 2、country 2、普通节点 1。中国 大陆：19/42 对 6/42，金标 country-region 只有 1/7。

- 例：zh-0026 s4（p2r1）：同时 ， 位列 正 国级 党 和 国家 领导人 的 3 位 中共 中央 政治局 常委 亲自 出面 会见 台湾 客人 ， 是 中华人民共和国 历史 以来 第一 次 。
  - 有笔记：`… person :ARG0-of (s4hk / 客 :mod (s4ht / 台湾))) :aspect performance) (s4y / 是-01 :ARG1 (s4yh / 历史 :ARG1-of (s4yx / have-degree-91 :ARG2 (s4yf / 第一 :ord (s4yo / ordinal-entity :value 1 :unit (s…`
  - 对照：`…tw / territory :name (s4tn / name :op1 "台湾")) :ARG1-of (s4gg / 客人-00)) :manner (s4m / 亲自) :aspect performance) :ord (s4oo / ordinal-entity :value 1) :mod (s4ph / 历史 :mod (s4cn / country :nam…`
  - 金标：`…(s4p / province :name (s4n / name :op1 "台湾"))) :aspect performance) :aspect performance :manner (s4x14 / 亲自)) :op2 (s4i2 / identity-91 :ARG1 s4x :ARG2 (s4c / country :name (s4n3 / name :op1 …`

**38.** 地球 29/36（金标 planet 1/6，其余普通节点）；月球 planet 17/54、moon 17、普通节点 19（金标 planet 4/9、普通节点 4、celestial-body 1）。

- 例：zh-0023 s10（p1r1）：迄今为止 ， 载人 航天 飞行 目标 在 地球 轨道 之外 的 任务 只 限于 月球 ， 尽管 月球 本身 也 是 地球 的 卫星 。
  - 有笔记：`…10mo / planet :name (s10mn / name :op1 "月球")) :mod (s10z / 只) :temporal (s10j / 迄今为止) :aspect state) :ARG2 (s10id / identity-91 :ARG1 s10mo :ARG2 (s10wx / 卫星 :possessor s10e) :mod (s10ben / …`
  - 对照：`…s10mo / moon :name (s10mon / name :op1 "月球")) :mod (s10oo / only) :temporal (s10tt / 迄今为止) :aspect state :modal-strength full-affirmative) :concession (s10id / identity-91 :ARG1 s10mo :ARG2 …`
  - 金标：`…天 :mod (s10x18 / 载人))))) :ARG2 (s10x7 / 月球) :aspect state :mod (s10x13 / 只)) :op2 (s10i2 / identity-91 :ARG1 (s10x9 / 月球 :mod (s10x11 / 本身)) :ARG2 (s10x12 / 卫星 :possessor-of (s10x10 / 地球)) :…`

**39.** 金标 government-organization 3/13，普通节点 `(政府 :place (country …))` 8/13。

- 例：zh-0024 s4（p1r1）：中国 政府 最近 表示 将 支持 民营 企业 ， 据 报 马云 曾 婉拒 回国 邀请 。
  - 有笔记：`…t-organization :name (s4gn / name :op1 "政府") :mod (s4cy / country :name (s4cyn / name :op1 "中国"))) :ARG1 (s4sup / 支持-01 :ARG0 s4g :ARG1 (s4mi / 企业 :mod (s4mn / 民营)) :mod (s4will / 将) :aspect…`
  - 对照：`… / and :op1 (s4bt / 表示-01 :ARG0 (s4gv / government-organization :mod (s4cn / country :name (s4cnn / name :op1 "中国"))) :ARG1 (s4sp / 支持-01 :ARG0 s4gv :ARG1 (s4pe / 企业 :mod (s4mq / 民营)) :aspec…`
  - 金标：`…a / and :op1 (s4x / 表示-01 :ARG0 (s4x2 / 政府 :place (s4c / country :name (s4n / name :op1 (s4x3 / 中国)))) :ARG1 (s4x4 / 支持-01 :ARG1 (s4x5 / 企业 :mod (s4x6 / 民营)) :aspect process) :temporal (s4x7…`

**40.** 金标 0/3：`:mod (约)` 或 `:quant (约)`，数字留在量词节点上。同一行的“逾 N → 逾-01”还被套到 超过 上（p1r1、p2r1 的 zh-0024 s11 把 超过 180 亿元 写成 `逾-01`，原文没有 逾）。

- 例：zh-0021 s7（p1r1）：本次 日食 开始 时 ， 月球 本影 在 库克 群岛 波凯莱凯莱岛 西北 约 130 公里 处 的 太平洋 最先 接触 地表 ， 当地 在 日出 时 最先 看到 日全食 。
  - 有笔记：`… (s7d / distance-quantity :quant (s7q / 约 :op1 130) :unit (s7u / 公里)))) :mod (s7zt / 最先) :temporal (s7sh / 时 :op1 (s7kq / 开始-01 :ARG1 (s7h / 日食 :mod (s7bn2 / 本次)) :aspect performance)) :aspe…`
  - 对照：`(s7c / consecutive :op1 (s7k / 接触-01 :ARG0 (s7u / 本影 :part-of (s7mo / moon)) :ARG1 (s7sf / 地表) :place (s7oc / ocean :name (s7n / name :op1 "太平洋")) :temporal (s7st / 开始-01 :ARG1 (s7ec / 日食-00…`
  - 金标：`… (s7d / distance-quantity :mod (s7x11 / 约) :unit (s7x12 / 公里) :value 130))) :aspect performance :mod (s7x14 / 最先)) :op2 (s7x4 / 看到-01 :ARG0 (s7x15 / 当地) :ARG1 (s7x5 / 日全食) :temporal (s7t / 日…`

**41.** 金标 0/7：`:ord (首) :unit (次)`、`:mod (首次)`，其余不标。

- 例：zh-0023 s3（p1r1）：历史 上 首次 载人 航天 任务 是 1961 年 4 月 12 日 苏联 发射 的 东方 1 号 ， 苏联 宇航员 尤里 · 加加林 在 环绕 地球 轨道 一周 后 安全 返回 地球 。
  - 有笔记：`…tity-91 :ARG1 (s3t / 任务 :mod (s3h / 历史) :ord (s3o / ordinal-entity :value 1) :topic (s3c / 航天 :mod (s3m / 载人))) :ARG2 (s3f / 发射-01 :ARG0 (s3su / country :name (s3sn / name :op1 "苏联")) :ARG1 …`
  - 对照：`…y-91 :ARG1 (s3m / 任务 :mod (s3mm / 载人航天) :ord (s3o / ordinal-entity :value 1 :range (s3h / 历史))) :ARG2 (s3f / 发射-01 :ARG0 (s3su / country :name (s3sun / name :op1 "苏联")) :ARG1 (s3sh / spacesh…`
  - 金标：`… 任务 :mod (s3x17 / 航天 :mod (s3x18 / 载人)) :ord (s3x20 / 首) :unit (s3x22 / 次)) :ARG2 (s3x / 返回-01 :ARG0 (s3i3 / individual-person :name (s3n3 / name :op1 "尤里" :op2 "·" :op3 "加加林") :ARG1-of (s3h…`

**42.** 金标 包括-01 9/10。

- 例：zh-0021 s11（p1r1）：除了 狭窄 的 全食 带 内 能 看见 日全食 之外 ， 月球 半影 覆盖 范围 内 都 能 看到 日偏食 ， 包括 波利尼西亚 中东部 ， 北美洲 除 阿拉斯加 大部 、 加拿大 与 阿拉斯加 交界 地区 、 多米尼克 中南部 、 向风群岛 以外 的 绝大部分 （ 背风安 的 列斯群岛 中 仅 阿鲁巴 能 看到 日偏
  - 有笔记：`…能) :aspect performance)) :op2 (s11inc / 包括-01 :ARG0 s11ph :ARG1 (s11ls / and :op1 (s11pl / 中东部 :part-of (s11pn / world-region :name (s11pm / name :op1 "波利尼西亚"))) :op2 (s11na / 绝大部分 :part-of …`
  - 对照：`…n) :ARG1 (s11p / 日偏食-00) :mod (s11inc / include-91 :ARG1 (s11l1 / and :op1 (s11pol / region :name (s11n1 / name :op1 "波利尼西亚")) :op2 (s11na / continent :mod (s11ex2 / 绝大部分) :name (s11n2 / nam…`
  - 金标：`…)) :aspect habitual) :ARG0-of (s11x10 / 包括-01 :ARG0 (s11a / and :op1 (s11c2 / country :name (s11n2 / name :op1 "波利尼西亚") :place-of (s11x11 / 中东部)) :op2 (s11x12 / 北美洲 :subtraction (s11a2 / and…`

**43.** 金标 activity 2、performance 1。

- 例：zh-0023 s7（p1r1）：目前 除 俄 美 中 三国 外 ， 还有 欧洲 空间局 、 日本 、 印度 、 伊朗 、 马来西亚 等 国家 和 机构 也 在 计划 实施 载人 航天 。
  - 有笔记：`(s7r / 计划-01 :ARG0 (s7l / and :op1 (s7eu / international-organization :name (s7eun / name :op1 "欧洲" :op2 "空间局")) :op2 (s7j / country :name (s7jn / name :op1 "日本")) :op3 (s7y / country :name …`
  - 对照：`…-strength full-affirmative) :op2 (s7p / 计划-01 :ARG0 s7and :ARG1 (s7sh / 实施-01 :ARG0 s7and :ARG1 (s7m / 载人航天) :aspect process :modal-strength partial-affirmative) :aspect state :modal-strengt…`
  - 金标：`(s7x / 计划-01 :ARG0 (s7h / have-example-91 :op1 (s7x4 / 国 :quant (s7x5 / 三) :example (s7c6 / country :name (s7n7 / name :op1 "俄" :op2 "美" :op3 "中"))) :op2 (s7a3 / and :op1 (s7o / organization…`

**44.** 同时 22/36（金标 5/6）；其中 20/24（金标 1/4，其余不标）。对照两者都丢掉。

- 例：zh-0026 s4（p1r1）：同时 ， 位列 正 国级 党 和 国家 领导人 的 3 位 中共 中央 政治局 常委 亲自 出面 会见 台湾 客人 ， 是 中华人民共和国 历史 以来 第一 次 。
  - 有笔记：`… :aspect performance) :temporal (s4tm / 同时) :aspect performance) :op2 (s4f / 次 :ord (s4o2 / ordinal-entity :value 1) :mod (s4hi / 历史) :range (s4xl / 以来 :op1 (s4ch / country :name (s4cn2 / na…`
  - 对照：`(s4s / 是-01 :ARG1 (s4e / 会见-01 :ARG0 (s4p / person :quant 3 :ARG1-of (s4r / have-org-role-92 :ARG2 (s4o / political-organization :name (s4on / name :op1 "中共" :op2 "中央" :op3 "政治局")) :ARG3 (s4…`
  - 金标：`(s4a / and :op1 (s4x / 出面-01 :ARG0 (s4x2 / 常委 :ARG1-of (s4h / have-org-role-91 :ARG2 (s4p2 / political-organization :name (s4n2 / name :op1 (s4x5 / 中共) :op2 (s4x6 / 中央) :op3 (s4x13 / 政治局))))`

### 套用过头的笔记（over-application）

- **逾 N → 逾-01**（第 83、273 行）被套到 超过 上：zh-0024 s11 `超过 180 亿元`，p1r1 写 `(s11f / 罚款 :ARG1-of (… / 逾-01 :ARG1 (monetary-quantity :quant 180 :unit (亿元) …`，p2r1 同样写 `逾-01`；原文没有 逾。金标 `:ARG0-of (超过-01 :ARG2 (monetary-quantity …))`。4 句 超过 × 6 轮里出现 2 次。
- **`:quote (sNi / implicit-predicate)`**（第 140 行，据 照片 显示）被用到 据 报：zh-0024 s4 `(婉拒-01 … :mod (曾) :quote (s4i / implicit-predicate) …)`，同时模态降成 `partial-affirmative`（第 201 行“据传”）；金标没有 :quote，模态是 full-affirmative。
- **“A dot inside one token stays inside one op”**（第 48 行）：zh-0035 s24 原文 `萨姆 · 阿尔特曼` 是三个词，p1r1 写 `:op1 "萨姆·阿尔特曼"`；金标 `"萨姆" "·" "阿尔特曼"`。
- **sentence-initial 但 → 单论元 but-91**（第 121、272 行）：4 句里照做 15/24，金标 0/4（条目 19）。
- **:quote**：新闻体裁的规定被用到全部新闻类文档（zh-0033 20 句次、zh-0030 11 句次），测试金标只有 zh-0024 一篇用（条目 28）。
- **“write a SIMPLER graph”**（第 1、269 行）：p1r1 的 zh-0026 整篇写成单行图并删掉名单（s23 五个人名只剩 `(人 :quant 5 …)`）；p1r1 的 zh-0027 s7、s10 只标了前半句。第二轮（p1r2）这几句是完整的，所以这是个别轮次的行为，不是稳定的。

### 与测试金标直接矛盾的笔记

| 笔记原文 | 测试金标 |
|---|---|
| “Never write contrast-91” (line 11) | zh-0029、zh-0036 的 9 句用 `contrast-91` |
| “never have-org-role-92” (line 175) | zh-0027、zh-0034、zh-0035 的 7 句用 `have-org-role-92` |
| “Never write `:modal-strength` inside a graph” (line 7) | zh-0036 等 15 句图内有 `:modal-strength` |
| “never date-interval” (line 119) | zh-0024 s10 `(date-interval :op1 (date-entity :year 2020 :month 10) :op2 (now))` |
| “Named persons … ALWAYS individual-person, never person” (line 12) | zh-0034 `(person :name (name :op1 "Jean-Michel" :op2 "André"))`、`(person :name … "Martin" "Solveig")` |
| “(document-creation-time :before date-entity), then (date-entity :overlap e)” (line 152) | 两种三元组在 15 篇金标里都是 0 个 |
| “Each space-separated token is its own node. Never merge tokens” (line 29) | 金标常把相邻词并成一个概念：`本-影`、`航天飞机`、`目前为止`、`工艺水平`、`检控-官`、`此事`、`跨-性别圈` |
| “A number before a unit token that contains 万 / 亿 stays as written” (line 169) | zh-0031 s3 `1.3 万栋` 金标 `:quant 13000 :unit (栋)`；zh-0024 s11 `:value "18,000,000,000" :unit (元)` |
| “Name organisations and events in full” (line 191) | zh-0032 s4 `福岛 第一 核电厂` 金标 `(facility :name (name :op1 "核电厂") :place (country-region … "福岛") :mod (第一))` |
| “曾 → :mod (曾)” (line 192) | 8 句里 4 句是 `:temporal (曾)`，1 句 `:mod` |
| “:degree intensifier … Never write a degree word as a concept” (line 107) | 6 句全是 `:mod (非常)`、`:degree (很)` 这类节点 |
| “首次 → :ord (ordinal-entity :value 1)” (line 112) | 0/7；`:ord (首) :unit (次)`、`:mod (首次)` |

笔记内部也有互相矛盾的地方，模型的输出跟着分裂：他/她 用 person（第 13、212 行）还是 individual-person（第 138 行）；X者 拆开（第 39–41 行）还是保留整词（第 182、198 行）；会/可 作 `:mod`（第 163 行）还是不成节点（第 196 行）；等 用 include-91（第 71 行）还是 :example（第 238 行）；:cause 还是 have-reason-91（第 5、123、173、250 行按“物理原因/动机”区分）。

## 第二部分：有了笔记还错在哪里

方法：(1) 读了 39 句（15 篇各 1–4 句，`sample.py` 里的 `SAMPLE`），以 p1r1 为主，对照 p1r2 看是否稳定；(2) 用 `resid.py` 对全部 236 句 × 6 轮做自动比较：在一句里按“去掉义项号的概念词”把输出节点和金标节点对上（只取在该句两边都唯一的词），再比较义项、aspect、两节点之间的角色、实体类型、模态强度和时间关系。自动比较只覆盖能对上的节点，所以下面的比例是粗略的。

整体量级（6 轮平均；括号内为对照）：概念召回率 0.70（0.51），精确率 0.78（0.73）；整句解析失败 9.3 句/轮（6.5）；对上的节点对里角色完全相同 63%（65%）；aspect 不同 54%（53%）；义项不同 23%（24%）；对上的专名里类型不同 24%（44%）；模态强度不同 13.5%（8%）、缺失 17%（35%）；金标时间关系里输出同一关系的 23%（9%）。**笔记提高的是“找得到节点”和“每个事件都有模态/时间三元组”，对角色、义项、aspect 的准确率基本没有影响。**

把 p1r1 的差异按类计数（共约 3340 处，不含多写的节点），粗略占比如下。

| 类别 | 占比 | 有没有笔记管 | 写规则能修吗 |
|---|---|---|---|
| 1. 词汇概念没对上（切分不同、轻动词、漏掉的词） | 24% | 第 29–45 行管切分，但与金标的切分习惯相反；轻动词只有 发生 一条 | 部分：金标自己不一致 |
| 2. 抽象节点/结构不同（and、identity-91、consecutive、country-region、have-org-role…） | 19% | 有，很多；见第一部分 | 部分：一半是金标两种写法并存 |
| 3. aspect | 11% | 有 8 条（141–145、170、188、227、237、243），按体裁写的 | 难：要看具体事件；对照同样差 |
| 4. 整句丢失（格式） | 10% | 有，反复强调，没用或更糟 | 能，但不是靠笔记：靠程序修复 |
| 5. 挂接位置不同（同两个节点，关系方向或父节点不同） | 9% | 基本没有 | 难：要理解句子 |
| 6. 时间关系（缺、关系错、锚点错） | 9% | 有（152–154、233） | 部分：默认值能写，先后要理解 |
| 7. 角色标签（核心 2%，外围 4%） | 6% | 外围有几条，核心靠 PropBank | 核心：查表；外围：金标不一致 |
| 8. 模态强度（不同或缺失） | 5% | 有（147–149、201、234、244） | 难：金标各篇尺度不同 |
| 9. 义项 | 5% | 有少量个案 | 一半是“名词还是谓词”的分歧 |
| 10. 专名类型 | 2% | 有很多个案，九成不触发 | 能，但要逐个记 |
| 11. 极性 | 1% | 有（136） | 基本已修 |

共指另算：输出约 197 个/轮，金标 68 个；按句对粗算精确率 0.17、召回率 0.44。

### 各类的例子

**1. 词汇概念：切分和轻动词。** 笔记要求一个词一个节点，模型照做，而金标经常并词，于是两边都对不上。
- zh-0021 s10 `本 影`：输出 `:ARG0 (s10b / 影 :mod (s10bn / 本))`，金标 `:ARG0 (s10x2 / 本-影)`。p1r2 写 `本影`，不稳定。
- zh-0023 s9 `航天 飞机 任务`：输出 `(任务 :mod (飞机 :mod (航天)) …)`，金标 `(任务 :mod (航天飞机) …)`。
- zh-0023 s2 `目前 为止`：输出 `:temporal (为止 :mod (目前))`，金标 `:temporal (目前为止)`。
- 轻动词：zh-0026 s5 `举行 两岸 领导人 会面`，输出 `(举行-01 … :ARG1 (会见-01 …))`，金标只有 `(会面-01 …)`；zh-0033 s11 `已 展开 调查`，输出 `(展开-01 … :ARG1 (调查-01 …) :mod (已))`，金标 `(调查-01 :ARG0 (检控-官 …) :aspect process)`；zh-0036 s2 `拿 美国 做 对比`，输出 `(拿-01 … :purpose (做-01 :ARG1 (对比)))`，金标 `(对比-01 :ARG1 (country … "美国"))`。只有 发生（第 214 行）有笔记。这一类规则能写（“举行/展开/进行/做 + 事件名词 → 只标事件”），但金标在 zh-0024 s17 又保留了 `进行-01 :ARG1 (改革-01)`。
- 名词性事件：输出把 飞行、检控、就职 标成 `-01` 事件并各带一个时间和模态三元组（zh-0035 s19 `就职 委员会` → `(委员会 :mod (就职-01))` + `(document-creation-time :overlap …)` + `(author :full-affirmative …)`），金标是普通名词、没有三元组。

**2. 结构：根节点和小句关系。**
- zh-0033 s2 `不少 国民 担心 手中 电话 实为 炸弹 ， 纷纷 弃置`：输出 `(consecutive :op1 (担心-01 …) :op2 (弃置-01 …))`，金标 `(弃置-01 … :cause (担心-01 …))`。两轮一致。第 266 行让新闻里先后发生的小句用 consecutive。
- zh-0029 s6：输出把 `因 … 而` 提成根 `(have-reason-91 :ARG1 (关注-01 …) :ARG2 (匹配-01 …))`（第 250 行），金标根是 `(可想而知-01 … :temporal (郁闷-01 … :cause (匹配-01 …)))`——原因修饰的是 郁闷，不是主句。这要理解句子，规则修不了。
- zh-0027 s3 `禁止 … ， 导致 … 加重`：输出 `(导致-01 :ARG0 (禁止-01 …) :ARG1 (加重-01 …))`（第 5 行的写法），金标 `(consecutive :op1 (禁止-01 …) :op2 (加重-01 … :cause s3x))`。
- zh-0035 s4 `主题 是 “ 恢复 信心 ”`：输出 identity-91（并漏了 主题），金标 `have-topic-91`。没有笔记管。

**3. aspect。** 54% 对不上，对照 53%。最常见的三种：金标有而输出没有（state 61、performance 39——多是嵌套事件和 -91 节点）；输出有而金标没有（约 90）；state ↔ performance（47）。
- zh-0024 s17 `一直 进行 一 系列 全面 改革`：输出 `进行-01 :aspect activity`、`改革-01 :aspect performance`，金标两个都是 habitual。
- zh-0022 s8 `受到 了 中国 很大 的 影响`：输出 `影响-01 :aspect state`，金标 performance；同句 `达 顶峰` 输出 performance，金标 state。
- zh-0027 s3 `销售`：输出 activity，金标 endeavor。
笔记里的 aspect 条目都是按训练文档的体裁写的（游戏机制、电视台日常、规章），测试文档里几乎不触发；计划-01 → endeavor 这条触发了也没照做，且金标是 activity。

**4. 整句丢失。** 55/1416 句（对照 39）。55 句里 52 句含带空格的概念（其中 12 句同时有无变量节点，3 句同时有 `?` 或 `...`），其余 3 句是别的括号问题或图里夹了 Note。例：p3r1 zh-0026 s12 `:place (s12p / 人民 大会堂)`；p1r1 zh-0026 s28 `(and :op1 (s28a / 拍摄-01 …`。此外 92 句有无变量节点但还能解析，丢的是那个节点的概念（如 `(have-rel-role-91 :ARG2 … :ARG3 …)` 变成没有概念的节点）。笔记有 20 多行在讲这件事，结果比对照差；这类错误适合用规则修复程序处理。

**5. 挂接位置。**
- zh-0024 s6：输出把 `透露` 和 `讨论` 并列 `(and :op1 (透露-01 … :ARG1 (参观-01 …)) :op2 (讨论-01 …))`，金标是 `(透露-01 :ARG1 (and :op1 (参观-01 …) :op2 (讨论-01 …)))`——讨论也是透露的内容。p1r2 这句干脆没写 讨论 小句，两轮都不对。
- zh-0022 s8 `玳瑁 工艺 在 中国 已 有 上千年 的 历史`：输出 `(have-91 :ARG1 (工艺 … :place (country "中国")) :ARG2 (历史 :mod (temporal-quantity …)))`，金标 `(exist-91 :ARG1 (中国) :ARG2 (玳瑁工艺) :mod (temporal-quantity …))`。
- zh-0031 s8：金标把 `构成 重大 威胁` 挂在 情况 的 identity-91 下面，输出作为并列的第四个 op。

**6. 时间关系。** 输出的形状是“主事件为中心的星形 + :overlap”，金标是“按叙述顺序的链 + :after/:before”。
- zh-0033 s5：输出 `派出-01 :overlap 飞越-01; 派出-01 :overlap 空袭-01`，金标 `飞越-01 :before 派出-01; 空袭-01 :before 飞越-01`。
- zh-0034 s8：输出 `收尾-01 :overlap 表演-01; 表演-01 :overlap 上台-01; 落幕-01 :after 收尾-01`，金标 `上台-01 :after 表演-01; 表演-01 :after 收尾-01; 收尾-01 :after 落幕-01`。
- zh-0024 s4：输出 `document-creation-time :after 支持-01`，金标 `表示-01 :after 支持-01`（将来事件挂在言说事件上）。
- 日期三元组（条目 33）每轮约 100 个没有金标对应。
在能对上的金标事件对里，63% 输出没有连这两个事件，14% 关系不同（其中一半是金标 before/after、输出 overlap）。“默认 :overlap”是笔记第 153 行顺序造成的；先后顺序要读懂句子。另外金标 zh-0030 整篇没有时间三元组，zh-0027 用 `depends-on`，各篇做法不同。

**7. 角色。** 核心角色：ARG0↔ARG1 最多（29/61），其次 ARG1↔ARG2（30/61）。
- zh-0031 s3 `建筑物 受损`：输出 `受损-01 :ARG0`，金标 `:ARG1`。
- zh-0026 s10 `日期 改为 10 日`：输出 `改为-01 :ARG1 (日期) :ARG2 (date-entity :day 10)`，金标 `:ARG0 (日期) :ARG1 (date-entity …)`。
- zh-0022 s8 `工艺水平 … 达 顶峰`：输出 `达到-01 :ARG1 … :ARG2 (顶峰)`（连谓词都换成了 达到），金标 `达-01 :ARG0 … :ARG1 (顶峰)`。
外围角色：`:manner`↔`:mod`（完全、正式）、`:temporal`↔`:mod`（曾、后续）、`:mod`↔`:quant`、`:mod`↔`:topic`、`:place`↔`:possessor`。笔记把副词一律写成 `:mod`，金标对方式副词用 `:manner`、对 曾 用 `:temporal`。

**8. 模态强度。** 输出在“转述”和“可能”上降强度，金标多数不降，或者降在别处。
- zh-0024 s4 `据 报 马云 曾 婉拒 回国 邀请`：输出 `(author :partial-affirmative 婉拒-01/邀请-01/回国-01)`，金标全是 full-affirmative。
- zh-0030 s2 `业内 人士 表示 …`：输出 full-affirmative，金标 `(author :neutral-affirmative 表示-01)`、`(author :neutral-affirmative 使用-01)`——同是转述，这一篇金标反而降了，而且降在言说动词上。
- zh-0030 s6 `不 可能 … 马马虎虎 ， 至少 不 会 … 含糊 吧`：输出两个 full-negative，金标 `full-negative 可能-01; neutral-negative 会-02; neutral-negative 含糊-01`（可能、会 在这篇金标里是谓词节点）。
- zh-0029 s12、zh-0027 s7：金标有以说话人为认知者的三元组（`(s7i3 :full-negative 通知-01)`），输出从不写。
有笔记后模态强度不同的比例从 8% 升到 13.5%（因为写了更多 partial/neutral）。

**9. 义项。** 23% 不同，其中约一半是“是否带义项号”：`航天-01`/`航天`、`飞行`/`飞行-01`、`保护-01`/`保护`、`广泛`/`广泛-01`、`可能-01`/`可能`、`能-01`/`能`。真正的义项差异：`恢复-01`/`恢复-02`、`要求-01`/`要求-02`（第 101 行让写 要求-02）、`有-01`/`有-06`、`形容-01`/`形容-03`、`造成-02`/`造成-01`、`have-org-role-92`/`-91`。

**10. 专名。** 类型：`country-region`（金标）对 `city`（输出）9 次——金标把 东京、巴黎、福岛 标成 country-region，这更像金标的问题；`organization`/`agency` 对 `government-organization`；`computer-program` 对 `product`（ChatGPT）；`river` 对 `geographic-entity`（尼亚加拉 瀑布）。名字切分：zh-0026 s10 `习马 二会`，输出 `"习" "马" "二会"`，金标 `"习马" "二会"`（并且该轮把 `传言` 写成 `传-01`）。

**11. 共指。** 输出给每个重复出现的实体都连 same-entity（zh-0021 p1r1 14 个，金标 0 个）；金标更多用 same-event（25/68），输出很少（约 20/197）。例：zh-0031 s3 金标 `(s3x3 :same-event s2x2)`（野火），输出 `(s2f :same-entity s3f)`——同一对提及，关系类型不同。zh-0027 p1r1 只给 15 句里的 2 句写了时间三元组；原始回答里的 7 个共指三元组因为指向解析失败的句子里的变量，全部被丢弃。

**12. 金标自身的问题和不一致（读样本时见到的）。**
- zh-0023 s6：`:ARG1-of (s6i4 / individual-person :name (s6n12 / name :op1 "have-org-role-91") …)`——把谓词名写进了 name。
- zh-0032 s4：`(earthquake … :temporal (date-entity) :year 2011)`——年份挂错了节点。
- zh-0030 s2：`:aspect perfective`（不是合法的 aspect 值）；整篇没有时间三元组。
- zh-0034 s8：`残奥 :duration (temporal-quantity :unit (日) :quant 13)`，原文 `13 日 的 巴黎 残奥` 是日期；`巴黎` 标成 country-region。
- zh-0035 s4：`恢复-01 :ARG0 (信心)`。
- 同一现象在不同文档里写法不同：but-91 / contrast-91，have-org-role-91 / -92，图内是否写 :modal-strength，政府 是否是命名实体，数词是否写成节点，`:temporal (曾)` / `:mod (曾)`。15 篇测试金标显然出自不同的标注习惯；从 18 篇训练文档归纳出的“全语料约定”在其中一部分文档上必然是错的。

## 小结

1. 笔记确实改变了行为，而且幅度很大：44 条里约 30 条在有笔记时照做的比例明显高于对照（常见的是从 0–10% 到 60–90%）。照做又对的有 14 条，集中在全局的、表面可判定的约定：individual-person、量词 :unit、中文概念和单位、图内不写 :modal-strength、不跨句连时间、每个事件都有模态三元组、-01 而不是 -00、identity-91、该/此、否定。
2. 照做但与测试金标不符（或金标两种写法并存）的有 16 条：副词和情态词一律 `:mod`、but-91 取代 contrast-91、单论元 but-91、因果提成根、日期锚点三元组、:quote、neutral-affirmative、政府 作命名实体、约/首次 的模板、:degree intensifier。原因是 15 篇测试金标的标注习惯彼此不同，从训练文档归纳的硬规则只对其中一部分成立。
3. 没照做或更糟的 7 条里有 3 条是格式：无变量节点（105 句，对照 3 句）、`?`/Note（47 句，对照 9 句）、带空格的概念（56 句，对照 28 句）。笔记用了二十多行反复引用这些错误形式，结果它们变多了；笔记自己的模板也全是无变量写法。任务里点名的 `:mod (跨性别)` 式无变量叶子在这套笔记下只有 20 个，主要是 `(and`、`(temporal-quantity`、`(identity-91` 等抽象节点和个别整篇塌缩（p1r1 zh-0026）。
4. 部分照做的 6 条都是笔记内部给了两种以上写法的地方（他/她、有、等、头衔、X者）。
5. 词汇个案层（64 行）只有约 28% 的行、10% 的个案在测试文档里出现触发词；触发了的也只有一半与金标一致（台湾、地球/月球、政府）。
6. 套用过头的例子：逾-01 用在 超过 上，`:quote (implicit-predicate)` 用在 据报 上，点号规则把三个词并成一个 op，“写简单些”导致删掉名单和半句话。
7. 有了笔记仍然错的，按粗略占比：词汇概念对不上 24%（切分与金标相反、轻动词、名词性事件），抽象结构 19%，aspect 11%，整句丢失 10%，挂接 9%，时间关系 9%，角色 6%，模态 5%，义项 5%，专名类型 2%。
8. 笔记没有改善的：aspect（54% 对 53%）、义项（23% 对 24%）、节点间角色（相同 63% 对 65%）、未定义变量的三元组（2.3% 对 2.1%）、共指（精确率 0.17）。模态强度不同的比例反而从 8% 升到 13.5%。
9. 规则能修的：格式（用程序）、轻动词、专名类型、日期三元组的去留。规则修不了、要读懂句子的：小句之间谁修饰谁、事件先后、哪个事件降模态、aspect。
10. 没能核查的：每条笔记对 AnCast++ 分数的单独贡献；对齐（alignment）部分；逐节点的遵循（这里是句子级正则）；第二部分的占比来自按唯一词匹配的自动比较，没对上的节点里的错误不在其中；(e) 层触发率是字符串粗算。
