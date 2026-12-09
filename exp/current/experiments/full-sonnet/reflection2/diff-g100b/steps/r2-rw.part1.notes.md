- These notes apply to every document: biographies, programme descriptions and news. Many of the rules below were broken in both practice runs, so check your output against each one before you finish.

**Form**
- Never use `:poss`; write `:possessor`. Never use `:domain`, `:beneficiary`, or `:time` on an event. Do not invent role names.
- Write one graph per sentence line. Never use `multi-sentence`. If the line holds two sentences, the root is `(x / and :snt1 … :snt2 …)`.
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: decompose it.
- Never put `:modal-strength` in a sentence graph.

**Senses: use the exact word of the sentence, then look it up**
- The predicate is the word as written, not a synonym or a shorter form:
  - 现任 → 现任-01 (not 任 + 现).
  - 自办 → 自办-01 (not 创办).
  - 到 → 到-01 (not 前往).
  - 分配 → 分配-01 (not 分-01).
  - 放到 → 放到-01 (not 放).
  - 带队 → 带队-01 (not 带 + 队).
  - 获评为 → 评为-01. 不再 → 不再-01. 出任 → 出任-01. 连任 → 连任-01.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives. Use `-00` only when the lookup returns nothing.
- The runs wrongly wrote these as -00. The lookup has them:
  - 虚报-01, 招生-01, 脱颖而出-01 (ARG0 the one who stands out, ARG1 the group or contest), 参政-01, 作出-01, 体检-01 (ARG0).
  - From earlier documents: 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 失联-01, 倒塌-01, 半倒-01, 停驶-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- Senses to choose with care:
  - 认为-02 (ARG1 the content).
  - 评价-02 and 称-01: ARG0 the speaker, ARG1 the person, ARG2 what is said.
  - 誉为-01 (ARG0, ARG1 the one praised, ARG2 what it is praised as).
  - 呼吁-01: ARG2 the action, often `(让-02 :ARG1 people :ARG2 event)`.
  - 了解-02 (to know), 摸索-02.
  - 受到-02 for 受到欢迎.
  - 具-01 for 最具 (ARG0 the entity).
  - 表决-01: 表决通过X → `(表决-01 :ARG0 meeting :ARG1 (通过-01 :ARG1 X))`.
  - 有别-01 (ARG0 the thing that differs).
  - 进行-01 (ARG0 what is carried out).
  - 包含-01 (ARG0 the whole, ARG1 the part).
  - 要求-02 (ARG1 the person asked, ARG2 the event).
  - Also: 地震-01, 发生-01, 自学-01, 报名-01, 入选-01, 知名-01, 满-02, 为主-01, 成长-01, 决定-01, 批准-01/-02.
- Chinese PropBank often numbers the theme ARG0. Follow the roleset exactly:
  - 知名-01: ARG0 the famous one.
  - 入选-01: ARG0 the one selected.
  - 成为-01: ARG0 the theme, ARG1 what it becomes.
  - 具有-01: ARG0 the entity, ARG1 what it has.
  - 满-02: ARG0 the entity, ARG1 the point reached. 未满15岁 → `(满-02 :ARG0 他 :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - 分配-01: ARG1 the task (吹奏-00 …), ARG2 the person it is given to.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Other event nouns with a roleset also become predicates: 提案 → 提案-01 (with ARG0 the proposer), 专访-01, 价值-01, 竞赛-01, 投票-01, 心爱-01, 有关-01.
- Nouns with no roleset stay bare nouns: 考究, 分析, 缓和, 祝福 (as a modifier: `仪式 :mod (祝福)`), 结合.
- 让 meaning "make / let" is its own predicate: `(让-02 :ARG0 causer :ARG1 person :ARG2 event)`. 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
- These modal words are predicates with the event as their ARG0: 必须 → 必须-01, 理应 → 理应-00. 须 in a "rules of the challenge" text → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, and at document level `(author :full-affirmative 须-01)` and `(须-01 :unspecified EVENT)`.
- These words get no node: 可, 可以, 应, 应该 (as an auxiliary), 能, 不可, 不应, 会, 将, 要.

**People, pronouns and nouns**
- A named person is `individual-person` (biographies) or `person` (news), with `:name`.
- Pronouns:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. Never a bare 我们 node.
  - 这 used as subject or object → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子.
  - 人们 → `(人们)`. 所有人 → `(人 :quant (所有))`. 一些人 → `(人 :quant (一些))`. 同性恋者 → `(者 :mod (同性恋))`.
  - Agent nouns: 建议人 → `(人 :ARG0-of (建议-01 …))`.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`. 陆军少将军衔 in a list of descriptions → `(implicit-predicate :ARG1 person :ARG1 (军衔 :ARG1-of (identity-91 :ARG2 (少将 :mod (陆军)))))`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - When the first part names the subject or field, use `:topic`:
    - 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 二奶歌 → `(歌 :topic (二奶))`.
    - 乐评界 → `(界 :topic (乐评))`, 音乐比赛 → `(比赛 :topic (音乐))`, 商业活动 → `(活动 :topic (商业))`.
    - 庆典活动 → `(活动 :topic (庆典 :mod …))`, 爱国主义 → `(主义 :topic (爱国))`.
    - 中国故事 → `(故事 :topic (country :name (name :op1 "中国")))`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰 → `(服饰 :mod (婚礼))`.
- Negated adjectives or nouns: 不尊重 → `(尊重 :polarity -)`. An "X or Y or Z" list of kinds of behaviour → `or`.
- Classifiers are `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - 一位老音乐家 → `(音乐家 :quant 1 :unit (位) :mod (老))`.
  - The same goes for 份, 款, 名, 个, 辆, 部, 套, 则, 次, 场, 所, 处.
- Vague numbers are concept nodes: `:quant (x / 几)`, `(x / 数)`, `(x / 十余)`. 70多岁 → `:age (多 :op1 70)`.
- Money and time units are Chinese words:
  - `(monetary-quantity :quant 1000 :unit (美元))`.
  - 5.6万元 → `:quant 5.6 :unit (万元)`.
  - `(temporal-quantity :quant 1 :unit (天))`; also `(月)`, `(年)`, `(岁)`.
- Distributives:
  - 每位设计师 → `(设计师 :mod (每位))`.
  - 每队设计师 → `(设计师 :part (每队))`.
  - 两队设计师 → `(设计师 :part (队 :quant 2))`.
  - 剩下的N强设计师 → `(设计师 :mod (N强) :ARG0-of (剩下-01 :aspect state))`.

**Named entities**
- A quoted title of an event, show or award is one name containing all its words, ordinals included:
  - “中国首届非职业优秀管乐团队展演” → `(show :name (name :op1 "中国" :op2 "首届" … :op7 "展演"))`.
  - “第四届北京十大杰出青年” → `(award :name (name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`. In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员. 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Organization types:

  | Named entity | Type |
  |---|---|
  | 国务院, 全国人大常委会, 全国艺术教育委员会 | `government-organization` |
  | 全国政协 | `political-organization` (the gold also used `government-organization`) |
  | 协会, 学会, 文联 | `organization` or `association` |
  | 解放军军乐团 | `armed-organization` (once `organization`) |
  | 音乐周报, and other magazines | `magazine` |
  | Newspapers (解放军报, 中国艺术报) | `newspaper` |
  | Companies | `company` |
  | Teams | `organization` |
  | 天主教 | `religious-organization` |
  | 梵蒂冈 | `country` |
  | A ministry such as 教义部 | `organization` |

- Other named things:
  - Festivals and summer camps → `festival`, with the name split into words ("南昌" "国际" "军乐" "节").
  - 文化大革命 → `event`. A car model → `vehicle`.
- 解放军总政治部 → `(政治部 :mod (总) :part (armed-organization :name (name :op1 "解放军")))`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
- Under 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 (ARG2 for 聘 and 推举) is that title node: 当选全国政协委员 → `(当选-01 :ARG0 他 :ARG1 (委员 :ARG3-of (have-org-role-91 :ARG2 org)))`.
- Several titles in one organization:
  - Write `(and :op1 (演奏员 :ARG3-of h) :op2 (指挥 :ARG3-of h) …)`, re-using one have-org-role-91 h.
  - Use `consecutive` instead of `and` when 先后 says they came one after another.
- 是 + titles → `(identity-91 :ARG1 他 :ARG2 (and :op1 (委员 :ARG3-of …) :op2 (主席 :ARG3-of …)))`.
- A title in apposition to a named person (news) → `(person :name … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗)))`. Repeat it on every later mention with the title.
- A title without an organization (艺术总监, 评委 of a contest) → no have-org-role-91, or `:ARG2` the contest.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description). Use one identity-91 per description, joined under `and`.
- Adjective predicates with no roleset → `have-mod-91`. 乐谱版本不统一 → `(have-mod-91 版本 (统一) :polarity -)`.
- 是 / 视为 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant 1) :op2 (女 :quant 1))) :ARG2 婚姻)`.
- X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`. Locative or thetic 有 (只有8个名额; 立场有了一定的缓和) → `exist-91` (ARG1 location, ARG2 theme). Possession → `have-91`.
- 有了 + event noun (对要领有了掌握) → `(have-91 他 (掌握-01 …))`.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 位于 X → `have-place-91`.
- 以《X》为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`.
- 以X作为材料 → `作为-01`. 作为 meaning "serve as" → 作为-02.
- 预算 / 时间 with an amount → `(预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 豁免权 → `(权 :mod (豁免-01 :ARG1 …))`.
- 为X立法 / 为X设计 → `:affectee X`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (等)`. A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`.

**Discourse connectives**
- 但 / 但是 / 不过 → `but-91`, never `and-but`:
  - ARG1 the first clause, ARG2 the 但 clause.
  - 虽然…但 → also but-91, not have-concession-91.
  - 不过 starting a sentence → `(but-91 :ARG2 MAIN)`.
- 而 contrasting two clauses, and X不是…但Y却是 → `contrast-91`.
- 因 / 因为 / 由于 X (而) Y, and 所以:
  - When this is the whole sentence (biography gold) → root `(have-reason-91 :ARG1 Y :ARG2 X)`.
  - Nested → `:reason X`. The causes can nest: X, 理应Y, 所以必须Z → have-reason-91 (ARG1 Z, ARG2 have-reason-91 (ARG1 Y, ARG2 X)).
  - The news gold used `:cause` for 因为.
- 凭借 → `:reason (凭借-01 :ARG0 他 :ARG1 …)`. 为此 → `:reason (thing :refer-person 3rd :refer-number singular)`. 受地震影响而封闭 → `:cause (影响-01 :ARG0 地震)`. 通过 X 来 Y → `Y :manner X` (or `:medium` for 通过立法).
- Life events told in time order → `consecutive`. This covers 并, 之后, 从此, 后来 and "X后，Y": 考入…之后才开始学习 → `(consecutive :op1 考入 :op2 开始)`. 后来 itself gets no node then.
- A plain list, or verbs sharing one subject with no sequence → `and`.
- 例如 at the start of a sentence → `(have-example-91 :ARG2 MAIN)`.
- 或 → `or`.
- Adverbs:
  - Keep 才, 曾, 却, 同样, 仍然, 通常, 分别, 一度, 只, 只能 as `:mod`.
  - 连续 / 再次 → `:frequency`.
  - The gold usually drops 都, 还, 也 (additive), 已经, 完全, 同时. Do not add nodes for them.
  - 一直 → `:temporal (一直)`.

**Temporal and locative words**
- The Chinese word is the concept, with `:op1`. Never use English after / before / now:
  - X后 → `(后 :op1 X)`. X之前 → `(之前 :op1 X)`. X期间 → `(期间 :op1 X)`. X之间 → `(之间 :op1 X)`.
  - 截至 / 至 DATE → `(至 :op1 date)`.
  - 1968年底 → `(底 :part-of (date-entity :year 1968))`.
  - A–B年间 → `:duration (between :op1 … :op2 …)` (the gold also wrote `间`).
- X时 with an event X → `:temporal X`, the event directly, with no 时 node: 发表文章时表示 → `(表示-01 :temporal (发表-01 …))`.
- These become `:place`:
  - 会上 → `(上 :op1 (会))`.
  - 根据这份声明 → `(声明 :mod (这份))`.
  - 在逐案的基础上 → `(基础 :mod (逐案))`.
  - 道德上的完美 → `(完美 :place (道德))`.
  - 在考核中 → `:ARG1` of 脱颖而出-01.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`. This includes childhood learning (学习, 了解), 当选, 担任 (as an episode), 演唱, 嬉笑, 播放 and 使用. The gold almost never uses `activity` or `process`.
- An event nominalized under 提案 / 建议 / 希望 (立法) → `process`.
- Holding a post, identity-91, exist-91, have-91, have-mod-91, 须-01, 具有, 喜欢, 知名, 凭借 and negated rules → `state`.
- An institution stating its position (表示 / 指出) is often `state`.
- Repeated actions over years (连续十年提出, 经常…演出) and general permissions or rules → `habitual`.

**Document level**
- Temporal:
  - A past event → `(document-creation-time :before EVENT)`. Never `:after`.
  - A date and its event: `(date :overlap event)`.
  - Chain the other events of the sentence to its main event, mostly with `:overlap`.
- Modal:
  - Write `(root :modal author)` once.
  - Each event gets `(author :full-affirmative X)`, or `:full-negative` when negated (不 / 未 / 没有 / 不应), reported content included.
  - Do not build nested conceiver chains such as `(认为 :partial-negative X)`.
  - 可得到 / 能 → `(author :neutral-affirmative EVENT)`.
- Coref:
  - Chain the main person across sentences with `:same-entity`, earlier to later. Do not skip sentences where he is an implicit-argument.
  - Also chain repeated organizations, the show, the documents and repeated events (`:same-event`).
  - Never write a self-loop.
