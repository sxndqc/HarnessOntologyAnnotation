Notes for Chinese (zh) UMR document annotation. They come from comparing earlier outputs with gold annotations on ten documents: news, biography, coin description, terror attack report, a cold-wave/school-uniform story, a Hong Kong rainstorm report, a Doctor Who episode article, a Myanmar civil-war article, an Apple product-launch article, and a reality-TV season summary (天桥骄子). Read them after the specification and apply them throughout.

The scorer compares every triple: each concept node, each role name, each role direction, each attribute value and each document-level link. Extra triples cost precision and missing triples cost recall. Where the gold was inconsistent between documents, these notes say so and give the safer default.

Scores in the last three documents:
- Sentence graphs: about 50.
- Modal: 25-77.
- Temporal: 3-17.
- Coreference: 0-15.

The document-level blocks are the weakest part, so section 1 and section 6 matter most.

== 0. Output format (hard failures seen) ==
- Output only the annotation. Never write commentary or corrections.
- Each numbered line gets exactly one `# ::snt N` block, in order. Never repeat or skip a number. Never output a placeholder graph.
- A numbered line may contain two or more sentences separated by 。. Wrap them in one root (and :snt1 (…) :snt2 (…)). Never use multi-sentence.
- Every variable used in the document block must exist in a sentence graph.

== 1. Highest-impact fixes ==

A. MODAL: link everything to the author.
- The gold links almost every event straight to `author`, including the content of 表示 / 指 / 指出 / 写道 / 估计 / 告知. Examples: (author :full-affirmative 需要-01), (author :full-affirmative 逃往-01), (author :full-affirmative 上市-01).
- Do NOT hang reported content from the speech verb.
- Use :full-affirmative for:
  - plain facts
  - future 会 events
  - obligations 须 / 要 / 必须
  - abilities 可 / 能够
  - rules in a programme description
- The modal word is expressed in the graph instead, either as an event node (须-01) or as a :mod node (要, 可能).
- Use :full-negative only for events with :polarity -.
- Use :neutral-affirmative only for clear 可能 / 或许 / 也许 hedges.
- Use :partial-affirmative only for explicit wishes or plans (希望, 计划, 打算). It was seen once for 可 减少, but full-affirmative remains the default.
- In the reality-TV document, the output marked every 须 / 会 event partial-affirmative and the modal score fell to 25. Don't do that.
- Start with (root :modal author).
- Give every event and every abstract predicate a link, including identity-91, have-91, have-org-role-91, have-value-91, implicit-predicate and the modifier events (竞赛-01, 有关-01, 剩下-01).
- Never use :unspecified.

B. TEMPORAL: be exhaustive and anchor to the DCT directly.
- The gold gives EVERY event its own link to document-creation-time:
  - :before for past events, including past events described in plot summaries
  - :overlap for current states
- It also links neighbouring events inside each sentence, usually with :overlap, or with :before / :after when the order is clear.
- The reality-TV output linked only one event per sentence in a chain and scored 3. The gold had about 400 links. Write one DCT link per event and one link per adjacent event pair in each sentence.
- Direction: (parent :rel child) means the CHILD stands in that relation to the parent.
  - (document-creation-time :before e) means e is before the DCT.
  - If A happened first and B followed, write (A :after B)?? No: write (B :after A) or (A :before B).
  - Gold check: (袭击-01 :after 驱逐-01) was used for an attack that caused an expulsion. Treat that as a gold quirk. Default to cause :before effect: (cause-event :before effect-event).
  - Never put a date-entity, a person or a noun as an endpoint unless it is a time expression.
- Date entities:
  - The latest gold rarely linked a date-entity to the DCT.
  - Do not add (document-creation-time :before date) for every date. It produced many unmatched triples.
  - Prefer the direct DCT link on the event.
  - You may add one (date-entity :overlap e) or (date-entity :contained e) for an event with an exact date, e.g. (date-entity :overlap 首播-01).
- Generic or present states (product features) may use present-reference: (present-reference :overlap 展示-01), (present-reference :contained 搭载-01).
- :depends-on was used rarely for a framing event and the clause it governs. Avoid it otherwise, and never use it with document-creation-time.

C. Never write bare words as role values.
- Wrong: `:mod 恐怖`, `:quant 一些`, `:unit 美元`.
- Every Chinese word must be its own node with a variable.
- Only these may stay bare:
  - numbers and `-`
  - refer-person / refer-number values
  - aspect values
  - date-entity attribute values

D. Dropped subjects become `implicit-argument`. Do not invent participants.
- Verbless clauses get `implicit-predicate`.
  - 两人一队 → implicit-predicate :ARG0 人 :ARG2 队.
- An unstated topic also gets implicit-argument.
  - 第十一季 回顾 → 回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit 季)).

E. Pronouns and plural markers.
- 他们 / 她们 → (person :refer-person 3rd :refer-number plural).
- 我们 → person 1st plural. 我 → person 1st singular.
- 它 / 其 (a thing) → (thing :refer-person 3rd :refer-number singular).
- 他 / 她 / 其 (a person) → (person :refer-person 3rd :refer-number singular).
- Noun + 们: drop 们 and add :refer-number plural.
  - 评审们 → (评审 :refer-number plural).
  - Never use the concept 评审们.
- 该国 / 该邦 / 该政权: the gold kept 该X as one concept with :refer-number singular (sometimes also :refer-person 3rd).
  - 该国 → (该国 :refer-number singular).
- Never use the pronoun word itself as the concept.

== 2. Tokens and compounds ==

1. Follow the tokenizer for determiner + classifier words.
   - If the text has the determiner as one token with the noun or classifier, keep it as one concept:
     - 本季 → (本季)
     - 本集 → (本集)
     - 该国 → (该国)
     - 每位 → 设计师 :mod (每位)
     - 每队 → 设计师 :part (每队)
   - If spaced, split:
     - 本次 挑战 → (挑战 :mod 本次)
     - 这 集 → (集 :mod 这)
   - Earlier gold split 这集 → (集 :mod 这). The newest gold kept unspaced 本季 / 本集 whole.
2. Classifiers after numbers go in :unit:
   - 多所 学校 → (学校 :quant 多 :unit 所)
   - 5 个 传感器 → (传感器 :quant 5 :unit 个)
   - 72 个 镇区 → (镇区 :quant 72 :unit 个)
   - 首批 返校生 → (返校生 :unit (批 :ord 首))
   - 首名 → (ordinal-entity :value 1 :unit 名)
3. Comparators stay as Chinese concepts. Do NOT use more-than / less-than.
   - 超过 三分之一 → (三分之一 :mod 超过)
   - 不到 40% → (不到-01 :ARG0 percentage-entity)
   - 4 万 多 人 → have-quant-91 :ARG2 (4万多) :unit 人
4. Large and approximate counts of people.
   - The newest gold (Myanmar) used have-quant-91 with the number token kept as written:
     - 1760 万 人 需要 … → 需要-01 :ARG0 (have-quant-91 :ARG2 1760万 :unit 人)
     - 数万 人 → have-quant-91 :ARG2 数万 :unit 人
   - An older document converted 697万人 → (人 :quant 6970000), and 一亿五千万 港元 → 150000000.
   - Use have-quant-91 for news statistics of people, and plain numbers for money.
5. Split compounds into head plus modifier or event, even when written as one token. Gold examples:
   - 失踪人口 → (人口 :ARG0-of 失踪-01)
   - 保暖服 → (服 :mod 保暖)
   - 豁免权 → (权 :mod (豁免-01 :ARG1 淘汰-01 :ARG2 挑战))
   - 初稿 → (稿 :ord 1)
   - 众人 → (人 :quant 众)
   - 严寒 → (寒 :extent 严)
   - 读者 → (者 :ARG0-of 读-01)
   - 受害者 → (者 :ARG1-of 受害-01)
   - 校 → 学校
   - Keep whole: 工作者, 幸存者, 人员, 上班族, 返校生, 时尚之都, 生死战, 侍应服.
6. Topic and material modifiers:
   - 毕业 晚会 → (晚会 :topic 毕业)
   - 缝纫 助手 → (助手 :topic 缝纫)
   - 时尚 编辑 → (编辑 :topic 时尚)
   - 秋装 系列 → (系列 :topic 秋装)
   - 五金 素材 → (素材 :material 五金)
   - 杂志 封面 → (封面 :part 杂志)
7. Event senses.
   - Default to -01, and use the token as written: 写道-01 (not 写-01).
   - Gold -01: 不战而降-01, 流离失所-01, 联合-01, 有别-01 (for 有别于), 有关-01, 竞赛-01, 要求-01, 提供-01, 降-01, 至-02, 吸引-02, 穿-01 (for 穿着), 点出-01, 分-01 (for 分为), 须-01.
   - Gold -02: 指-02, 高-02, 升级-02, 协助-02, 加入-02, 赞扬-02, 准备-02, 了解-02, 认定-02, 确认-02, 称-02, 让-02, 破-02, 评价-02, 反映-02, 为-02 (以 X 为 Y).
   - Gold -04: 进行-04 (a challenge is conducted). The Myanmar gold used 进行-01 for an operation continuing.
   - Gold -00 (verb-result compounds and rare verbs): 开小差-00, 晋身-00, 展示-00 (once), 送院-00, 诱使-00, 制伏-00, 出演-00, 编剧-00, 得分-00, 舍身取命-00, 接触-00, 吹奏-00, 掀翻-00, 走散-00, 礼拜-00, 创始-00.
   - Adjectival predicates are events: 强大-01, 精良-01, 稀少-01, 普遍-01, 低落-01, 急骤-01, 易-01, 容易-01, 有限-01, 剩下-01.
8. Keep aspectual and modal verbs as events.
   - 开始 X → 开始-01 :ARG1 X. This replaces the older advice to drop 开始.
   - 继续 X → 继续-01 :ARG1 X.
   - 须 X → 须-01 :ARG0 subject :ARG1 X. 须 is very frequent in rule descriptions.
   - 要 / 可能 → :mod nodes.
9. Degree.
   - Use :degree for 极为 and 得多: 高-02 :degree 得多; 普遍-01 :degree 极为.
   - Use :degree intensifier for plain 很 / 非常.
   - Use have-degree-91 for 最 / 更 / 新高.

== 3. Named entities ==

1. Name tokens follow the tokenizer.
   - An unspaced token is one op, even with an interpunct:
     - 海蒂·克隆 → (name :op1 "海蒂·克隆")
     - 美丽佳人 → :op1 "美丽佳人"
   - Space-separated tokens are separate ops: 海蒂 · 克隆 → "海蒂" "·" "克隆".
   - Never split an unspaced token into pieces. Wrong: "美丽" "佳人".
   - Include the parenthesised abbreviation and brackets as ops when they follow the name: 联合国 人道 事务 协调 厅 （ UNOCHA ） → ops … "（" "UNOCHA" "）". The gold for 联合国 （ UN ） added :op2 "UN".
   - Drop 《》 and quotation marks.
2. The category noun belongs in the name when it follows a brand or model:
   - Mac 电脑 → (product :name (name :op1 "Mac" :op2 "电脑"))
   - M2 处理器 / R1 处理器 → op2 "处理器"
   - 美丽 佳人 杂志 → op3 "杂志"
   - 缅甸 内战 → (war :name (name :op1 "缅甸" :op2 "内战"))
   - 美丽佳人 美国版 → ops "美丽佳人" "美国版"
3. An appositive name after a common noun is an identity-91:
   - 装置 “Apple Vision Pro” → identity-91 :ARG1 装置 :ARG2 product
   - 虚拟 现实 VR → identity-91 :ARG1 现实 :ARG2 (product :name "VR")
   - 时尚之都 ： 伦敦 、 巴黎 … → include-91 :ARG1 时尚之都 :ARG2 (and city…)
4. Entity types.
   - Persons: individual-person.
   - Companies, TV stations, IGN: company. Lexus GS: vehicle. Devices: product.
   - War operations such as 1027 行动 and 1111 行动: war. Never use event for them.
   - Armed groups in the Myanmar gold were `military`: 钦兰 国防军, 人民 防卫军, 三兄弟 联盟, 反 军政府 武装 (ops "反" "军政府" "武装"). Older gold used armed-organization. Prefer `military` for rebel and army forces, and `organization` for a regime's own named army (缅甸 国防军).
   - Political councils: organization or political-organization. The gold used organization for 国家 行政 委员会. The 届 ordinal goes in :ord.
   - NGOs and UN bodies: international-organization.
   - Regulators: government-organization (CRTC, NASA, 国务院, 医管局, 港府, 广州市教育局).
   - Plain 政府 / 当局 / 军政府 are common nouns.
   - Teams in a show: organization (梦之队, 保持真我队).
   - Magazines: magazine. publication was seen once.
   - Shows, series, episodes and concerts: show. Films and works: work-of-art. Books: book. Newspapers: newspaper.
   - Continents: continent (欧洲). Countries: country. Provinces: province. Cities: city. Myanmar states: state (若开 邦, 钦 邦).
   - Districts and towns: city-district or 城镇 with :name. Stations: station. Buildings: building. Parks: park.
   - Typhoons: natural-disaster. Ships: ship. Fictional species: ethnic-group. Universities: school.
   - Titles used as names stay common nouns (博士).
5. Nest place names rather than merging them: (city 广州 :part (province 广东)).
6. Time zones: 美国 西岸 时间 → (活动 :timezone 西岸).

== 4. Constructions ==

1. Copulas and values.
   - 是 / 为 / 即 → identity-91 :ARG1 :ARG2, including appositives.
   - Prices:
     - 定价 X → have-value-91 :ARG1 item :ARG2 monetary-quantity.
     - 价格 为 X → have-value-91 :ARG1 item :ARG2 monetary-quantity. Fold 价格 in.
   - Amount + noun (1000 美元 的 预算, 一天 的 时间) → identity-91 :ARG1 预算 :ARG2 (monetary-quantity :quant 1000 :unit 美元), and identity-91 :ARG1 时间 :ARG2 (temporal-quantity :quant 1 :unit 天).
   - Money: use monetary-quantity. The gold also used money-quantity once and :value once.
   - Possessive 有 → have-91 :ARG0 possessor :ARG1 possessed. For 在 X 的 正面 有 Y, the gold used have-91 :ARG1 头盔 :ARG2 荧幕.
   - Existential 有 → exist-91.
   - 有 N 位 设计师 争取 … → just 争取-01 with :temporal 本季. No exist-91.
   - 包括 / 包含 → 包含-01 :ARG0 whole :ARG1 parts.
2. Arguments.
   - Change-of-value verbs take the moving thing as ARG1: 下跌-01 :ARG1 股价; 报-01 :ARG1 股价 :ARG2 amount.
   - Verbs with X 为 Y keep both arguments directly:
     - 合成 / 改造 X 为 Y → :ARG1 X :result Y
     - 宣布 / 认定 / 称 X 为 Y → :ARG1 X :ARG2 Y
   - 以 X 为 灵感 → 为-02 :ARG0 X :ARG1 灵感.
   - 以 X 作为 Y, 设计 … → 作为-01 :ARG1 X :ARG2 Y :purpose 设计-01.
   - Offices use have-org-role-91 :ARG1 person :ARG2 org :ARG3 role. Kinship and 同事 use have-rel-role-91.
3. Speech and reporting verbs (表示, 指出, 写道, 估计, 告知) take the content as :ARG1.
   - Do not use :quote / :quote-of for reported speech.
   - For 告知: :ARG1 the person told, :ARG2 the content. This is how the gold did it.
4. Clause relations.
   - Reason:
     - 因为 / 由于 / 鉴于 → have-reason-91 :ARG1 result :ARG2 reason.
     - A local reason may be :cause.
     - 导致 → 导致-01 :ARG1 cause :ARG2 effect.
   - Contrast and concession:
     - 尽管 / 虽然 → have-concession-91 :ARG1 main clause. This is the newest gold and replaces the old ban.
     - 但 / 然而 → but-91 :ARG1 :ARG2.
     - Contrastive 而 between two parallel clauses → contrast-91 :ARG1 :ARG2.
     - Sentence-initial 而 / 并 that just continues the text → and.
     - 不…而是 → and-but.
   - Exclusion: 除开 / 除了 X 外 → main event :condition (除开-01 :ARG1 X). The newest gold did this. subtract-91 was seen earlier.
   - Purpose: 为了 / 以 / 用作 → :purpose. 用作 X → 用作-01 :ARG1 thing :ARG2 X.
   - Time framing:
     - 恰逢 X → :temporal (恰逢 :op1 X)
     - 随着 X → :temporal (随着 :op1 X)
     - 截至 / 到 DATE → :temporal (截至 :op1 date-entity), (到 :op1 date-entity)
     - 至今 → (至今-01 :op1 date-entity) as :temporal
     - Keep localizers: (后 :op1 …), (时 :op1 …), (初 :op1 明年)
   - Coordination:
     - Narrative sequences (后, 然后, 于是, 结果, 并) → consecutive.
     - Simultaneous facts → and.
     - 或 → or.
   - Lists ending in 等: example lists → :example, or have-example-91 :ARG1 category :ARG2 (and …).
   - 联同 X / 与 X 一同 → :companion X.
5. Time expressions.
   - date-entity :time uses the format 23h44m.
   - :weekday 星期一. :dayperiod 晚上 / 午夜.
   - 下半年 2023 → (下半年 :year 2023).
   - N 周年 of an event → (政变-01 :quant 2 :unit 周年).
   - Spans: 几个月 → :duration (temporal-quantity :quant 几 :unit 月).
   - Frequency: 五百年一遇 → 遇-01 :frequency (rate-entity-91 …).
6. Ordinals.
   - 首次 → :ord (ordinal-entity :value 1 :unit 次).
   - 最后 一场 挑战 → (挑战 :ord (ordinal-entity :value 1 :unit 场 :mod 最后 :range 本季)).
   - 第二次 机会 → (机会 :ord (ordinal-entity :value 2 :unit 次)).
7. Peripheral roles.
   - Parts: (part :part whole).
   - Never use :part-of, :poss, :modifier or :subtraction.
   - Use :possessor for ownership.
   - Use :manner for 稳定 / 陆续 / 分别 / 亲自.
   - Use :mod for 已, 也, 又, 还, 都, 仍, 同样, 只, 就 and 际.
   - Use :extent for 广泛 / 壮观.
   - Use :place for nationality and location (时尚之都 :place continent).
   - Never put :modal-strength inside sentence graphs.
8. Negation: :polarity - on the event, plus full-negative in the modal block. 不 必 → 必-01 :polarity -.
9. Aspect. Every event needs :aspect.
   - performance:
     - completed or future single episodes
     - every step of a TV-season or plot summary (获得, 得到, 穿, 选出, 设计, 前往, 控制了)
     - The habitual output scored 42 on aspect.
   - state: states, copulas, have-91, identity-91, roles, adjectives, 搭载 / 配有 features, 表示 / 指 (seen as state in the product doc).
   - habitual: only real repeated or generic behaviour (annual 更新, standing policies).
   - activity: ongoing agentive action (联合起来, 进行).
   - process: non-agentive change (淘汰-01 in 豁免权, 浸-01).
   - endeavor: incomplete attempts.

== 5. Recorded cases ==
- 广州市气温急骤至3.3度，打破近年纪录 → 急骤-01 :ARG1 气温; 至-02 :ARG1 气温 :ARG2 (度 :quant 3.3); 打破-01 :ARG1 (纪录 :mod 近年).
- 强制 学生 穿 校服 → 强制-01 :ARG1 穿-01.
- 学校 应 以 学生 安全 为 首要 任务 → identity-91 :ARG1 安全-01 :ARG2 (任务 :mod 首要).
- 一 河 之 隔 的 深圳 → 隔-01 :ARG0 city :ARG1 河.
- 致使 X 全员身亡 → have-cause-91 :ARG1 身亡-01 :ARG2 袭击-01.
- 数千 名 士兵 不 战而降 ， 包括 … 六 名 将军 → 不战而降-01 :ARG0 (and :op1 士兵 :op2 have-org-role-91 …), with 包括 folded in.
- 大片 但 人口 稀少 的 领土 → (领土 :mod (but-91 :op1 大片 :op2 稀少-01)).
- 苹果 推出 公司 首款 增强 现实 装置 → 推出-01 :ARG1 (装置 :mod 首款 :mod 增强).
- 微软、Google 等 … 陆续 投入 …，苹果 … 就 没有 … 发布 → contrast-91 :ARG1 投入-01 :ARG2 (发布-01 :polarity -).
- 本季 有别于 以往 各季 → 有别-01 :ARG0 本季 :ARG1 (各季 :temporal 以往).
- 一个 有关 时装 设计 的 实境 竞赛 节目 → (节目 :quant 1 :unit 个 :mod 竞赛-01 :ARG0-of (有关-01 :ARG2 设计-01)).
- 节目组 为 设计师 分为 两队 → 分-01 :ARG0 节目组 :ARG1 设计师 :ARG2 队.
- 优胜 设计 会 由 X 穿着 并 刊载 在 … 封面 → 穿-01 :ARG0 X :ARG1 设计; 刊载-01 :ARG1 穿-01.
- 设计 一个 包含 6 款 设计 的 系列 → 包含-01 :ARG0 系列 :ARG1 (设计 :quant 6 :unit 款).

== 6. Coreference block ==
- Chain repeated mentions with :same-entity / :same-event, each to the previous mention. Typical chains:
  - named organisations and people across sentences (苹果 every time, 缅军, 军政府, 反对派, 美丽佳人, 惠普公司)
  - the same product under different names (Apple Vision Pro ↔ 头戴显示器 ↔ 头盔)
  - the same show or season (show ↔ 本季 ↔ 本集)
  - repeated events (政变 in s1, s4, s6 and s9)
  - pronouns to antecedents (她 → 海蒂·克隆; 他们 → 保持真我队)
- Link only nodes of the same kind. Never link an event to an entity, an and-node to a person, or a name node.
- Use :subset-of for subsets (16 位 设计师 → 十强 设计师).
- No self-links. No duplicate links.
