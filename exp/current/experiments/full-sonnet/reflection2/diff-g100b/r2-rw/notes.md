- These notes apply to every document: biographies, programme descriptions and news. Many of the rules below were broken in both practice runs, so check your output against each one before you finish.

**Form**
- Never use `:poss`; write `:possessor`. Never use `:domain`, `:beneficiary`, or `:time` on an event. Do not invent role names (no `:quote-of` on an `or`, no `:frequency (通常)`).
- Write one graph per sentence line. Never use `multi-sentence`.
  - Use `(x / and :snt1 … :snt2 …)` only when the line holds two sentences ended by 。.
  - Two clauses of one sentence joined by a comma → `and :op1 … :op2 …`, never `:snt`.
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: decompose it. Name strings, however, stay quoted: `:op1 "方济各"`.
- Never put `:modal-strength` in a sentence graph.
- Within one sentence, a pronoun or 这 whose antecedent is in the same sentence is the antecedent's variable again, not a new node. Both runs broke this rule again.
  - 方济各于2013年当选教宗，他一直试图… → 试图-01 :ARG0 is the 方济各 variable. Never write a new `individual-person :refer-person 3rd`.
  - 海蒂·克隆…，她会担任… → 担任-01 :ARG0 is the 海蒂 variable.
  - 他们选择了 Michelle, with 他们 = 保持真我队 → :ARG0 is the team variable.
  - 这 that refers back to the clause just before it is that event: 神父将被允许…为同性伴侣祝福，这…具有重要意义 → `(允许-01 :ARG1 (祝福-01 …) :ARG0-of (具有-01 :ARG1 (意义 …) :affectee …))`. Do not write a 这 node and an `and` root.
- Do not add an `and` root just to attach a trailing clause about the same subject. 节目X是…节目，在2013年由美国首播 → `(identity-91 :ARG1 (show :ARG0-of (首播-01 :place (country 美国) :temporal date)) :ARG2 (节目 …))`.
- Do not add an implicit-argument for an unexpressed generic subject inside an embedded clause (…时，不应受到道德考究 has no subject node). Use implicit-argument only for the dropped subject of a main predicate that needs one.

**Senses: use the exact word of the sentence, then look it up**
- The predicate is the word as written, not a synonym or a shorter form:
  - 现任 → 现任-01 (not 任 + 现).
  - 自办 → 自办-01 (not 创办).
  - 到 → 到-01 (not 前往).
  - 分配 → 分配-01 (not 分-01).
  - 放到 → 放到-01 (not 放).
  - 带队 → 带队-01 (not 带 + 队).
  - 获评为 → 评为-01. 不再 → 不再-01. 出任 → 出任-01. 连任 → 连任-01.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives.
  - Use `-00` only when the lookup returns nothing.
  - Exception: the gold wrote 停驶-01 and 失联-01, which are not in the lookup.
  - The runs wrongly wrote -00 or a bare word for words the lookup has: 封闭-01, 离谱-01, 接驳-01, 损毁-01, 虚报-01, 招生-01, 脱颖而出-01, 参政-01, 作出-01, 体检-01, 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 倒塌-01, 半倒-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- 进行 has two senses:
  - Transitive (进行对比, 进行监督) → 进行-01 (ARG0 agent, ARG1 the activity).
  - Intransitive, with the activity as subject (所有挑战赛以队制形式进行; 祝福仪式不应与民事结合同时进行) → `进行-04` or `进行-01 :ARG0 (the activity)`, `:aspect performance` (state when negated as a rule).
- 称 meaning "say / claim" → 称-02 (ARG0 speaker, ARG1 content). 称-01 is only "call someone X" (ARG0, ARG1 the person, ARG2 the name).
- Roles of other verbs, from the lookup or the gold:
  - 告知-01: ARG1 the content, ARG2 the person told.
  - 用作-01: ARG1 the thing used, ARG2 the use. 礼服用作宣传 → `(礼服 :ARG1-of (用作-01 :ARG2 (宣传-01 …) :aspect state))`.
  - 取代-01: ARG0 the one who replaces, ARG1 the one replaced, ARG2 the position. 设计师取代迈可·寇斯在评审的位置 → `(取代-01 :ARG0 设计师 :ARG1 person :ARG2 (位置 …))`.
  - 指导-02 when a person is guided (ARG1 the person): 指导顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 设计师))`.
  - 刊登美丽佳人 (appear in the magazine) → `刊登-01 :ARG0 magazine`.
  - 离谱-01: ARG0 the thing that is outrageous.
  - 发生 地震 → `(发生-01 :ARG1 (地震-01 …))`.
  - 罹难-01, 受伤-01, 失联-01 and 留置-01: the person is ARG1.
  - 停驶-01 and 封闭-01: the line or road is ARG1.
  - 造成-01: ARG1 the casualties, ARG2 the damage events.
  - 受到…损毁 → `(损毁-01 :ARG1 things)`.
  - 选择 X 加入 Y → `(选择-01 :ARG0 … :ARG1 (队员 :ARG0-of (加入-01 :ARG1 Y)))`. The same pattern for 吸引X进入Y → `(吸引-01 :ARG1 (群体 :ARG0-of (进入-01 :ARG1 教会)) :manner …)`, not 吸引-02 with ARG2.
  - Passive 被允许 (no allower) → the allowed event is ARG1 and the person is that event's ARG0: 神父被允许祝福X → `(允许-01 :ARG1 (祝福-01 :ARG0 神父 :ARG1 X))`. Do not write 允许 :ARG1 神父 :ARG2 event.
  - 视X为Y → `(视-01 :ARG0 subject :ARG1 X :ARG2 Y)`. The subject is the sentence's speaker or organization (re-entrancy), not implicit-argument.
  - 坚定-01: ARG1 the thing that stays firm (新声明), `:topic` for 在…方面.
  - 同性伴侣结合 → `(结合-01 :ARG1 (伴侣 :mod (同性)))`. 民事结合 → `(结合 :mod (民事))`.
- Senses to choose with care:
  - 认为-02 (ARG1 the content). The gold also used 认为-01 with ARG0 and ARG1.
  - 评价-02: ARG0 the speaker, ARG1 the person, ARG2 what is said.
  - 誉为-01 (ARG0, ARG1 the one praised, ARG2 what it is praised as).
  - 呼吁-01: ARG2 the action, often `(让-02 :ARG1 people :ARG2 event)`.
  - 了解-02 (to know), 摸索-02.
  - 受到-02 for 受到欢迎. 受到考究 → `受到-01 :ARG1 (考究 :topic (道德))`.
  - 具-01 for 最具 (ARG0 the entity).
  - 表决-01: 表决通过X → `(表决-01 :ARG0 meeting :ARG1 (通过-01 :ARG1 X))`.
  - 有别-01 (ARG0 本季, ARG1 各季).
  - 包含-01 (ARG0 the whole, ARG1 the part).
  - 要求-02 (ARG1 the person asked, ARG2 the event). Do not add an implicit ARG0.
  - 批准 a document → 批准-02. 批准 that someone may do something → 批准-01 :ARG1 event.
  - Also: 地震-01, 自学-01, 报名-01, 入选-01, 满-02, 为主-01, 成长-01, 决定-01.
- Chinese PropBank often numbers the theme ARG0. Follow the roleset exactly:
  - 入选-01: ARG0 the one selected.
  - 成为-01: ARG0 the theme, ARG1 what it becomes.
  - 具有-01: ARG0 the entity, ARG1 what it has.
  - 满-02: ARG0 the entity, ARG1 the point reached. 未满15岁 → `(满-02 :ARG0 他 :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - 分配-01: ARG1 the task, ARG2 the person it is given to.
- 知名:
  - As a predicate → 知名-01 (ARG0 the famous one).
  - Before a noun → `:mod (知名)`: 知名演员 → `(演员 :mod (知名))`.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Other event nouns with a roleset also become predicates: 提案-01 (with ARG0 the proposer), 专访-01, 价值-01, 竞赛-01 (`节目 :mod (竞赛-01 :aspect performance)`), 投票-01, 心爱-01, 有关-01, 帮助-01 (上帝帮助 → `(帮助-01 :ARG0 上帝)`).
- 设计 meaning someone's or the winning design (其设计, 优胜设计, 其心爱设计) → `(设计-01 :ARG0 designer …)`. A counted design (6款设计) stays the noun 设计.
- Nouns with no roleset stay bare nouns:
  - 考究, 分析, 缓和.
  - 祝福 as a noun subject or object (接受祝福, 祝福是一种仪式) → `(祝福)`. As a modifier: `仪式 :mod (祝福)`.
  - Verbal 祝福 (神父祝福X) → 祝福-01.
- 让 meaning "make / let" is its own predicate: `(让-02 :ARG0 causer :ARG1 person :ARG2 event)`. 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
- Modal words:
  - In rules or challenge texts, these are predicates with the event as their ARG0: 必须 → 必须-01, 理应 → 理应-00. 须 → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`.
  - In news reporting (该文件指出，神父必须…做出决定), the gold wrote no modal node: the event 决定-01 is directly the ARG1 of 指出. Never turn 必须 into 须-01.
- These words get no node: 可, 可以, 能, 能够, 不能, 应, 应该 (as an auxiliary), 不可, 不应, 会, 将, 要, 只好. They only change the modal triple at document level (see Document level).

**People, pronouns and nouns**
- A named person:
  - In news articles (anything reporting statements, the Vatican, earthquakes…) → `person`, with `:name`. Both runs wrongly used individual-person in a news text.
  - In biographies and programme descriptions → `individual-person`.
  - Never add `:refer-person` / `:refer-number` to a named person.
- Pronouns with no antecedent in the sentence:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. 咱…大家 → `:refer-person incl`.
  - 这 used as subject or object, with no clause to point back to → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子, 神父. 人们 → `(人们)`.
  - 所有人 → `(人 :quant (所有))`. 同性恋者 → `(者 :mod (同性恋))`. 建议人 → `(人 :ARG0-of (建议-01 …))`.
- Keep these as one node, do not split them:
  - 优胜者 (never `者 :mod 优胜`; 优胜的两位设计师 → `(优胜者 :quant 2 :unit (位))`).
  - 本季, 本集, 侍应服, 球童服, 国家级, 时尚之都, 性行为, 天主教会.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`.
  - 两人一队 → `(implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1))`.
  - 第十一季回顾 → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`.
  - 不应被要求达到完美及彻底道德分析 → `(and :op1 (达到-01 …) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - 电视广告 → `(广告 :mod (电视))`.
  - 杂志内页 / 杂志封面 → `(内页 :part (杂志))`, `(封面 :part (杂志))`.
- When the first part names the subject or field, use `:topic`:
  - 工程兵 → `(兵 :topic (工程))`, 语录歌, 二奶歌, 乐评界, 音乐比赛, 商业活动, 爱国主义, 庆典活动, 道德考究.
  - 缝纫助手 → `(助手 :topic (缝纫))`.
  - 时装系列 / 秋装系列 → `(系列 :topic …)`.
  - 毕业晚会 → `(晚会 :topic (毕业))`. 毕业晚会礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`.
  - 香水发布会 / 香水品牌 → `:topic (香水)`.
  - 时尚编辑 → `(编辑 :topic (时尚))`.
  - 乒乓社交俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`.
  - 中国故事 → `(故事 :topic (country :name …))`.
- 在X方面 / 在X问题上 qualifying a stance or claim → `:topic X`, with no 方面 node:
  - 在这个问题上的立场 → `(立场 :topic (问题 :mod (这个)))`.
  - 教会对婚姻的传统教义 → `(教义 :mod (传统) :topic (婚姻) :possessor (教会))`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰及手势 → `(and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.
- Y in a containing group (天主教会中的社区) → `(社区 :part (天主教会 …))`.
- 本次挑战的材料 → `(材料 :place (挑战 :mod (本次)))`. 以往各季 → `(各季 :temporal (以往))`.
- 在天主教堂，祝福是… → `:place` goes on the subject 祝福, not on identity-91.
- 一种X in a definition is dropped: `(仪式 …)`, with no quant or unit.
- Negated adjectives or nouns: 不尊重 → `(尊重 :polarity -)`. An "X or Y or Z" list of kinds of behaviour → `or`.
- Classifiers are `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - The same goes for 份, 款, 名, 个, 辆, 部, 套, 则, 次, 场, 所, 处, 栋.
  - 这一变化 → `(变化 :mod (这) :quant 1)`.
  - 一男一女 → `(男 :quant (一))`, `(女 :quant (一))`.
- Vague numbers are concept nodes: `:quant (x / 几)`, `(x / 多)`, `(x / 许多)`. 70多岁 → `:age (多 :op1 70)`.
- Money and time units:
  - Digits with 万 stay as written: 5.6万元 → `:quant 5.6 :unit (万元)`.
  - Chinese-numeral amounts become full digits in 美元 or 元:
    - 五万美元 → `:quant 50000 :unit (美元)`.
    - 二万五千美元 → 25000.
    - 一万美元 → 10000.
  - `(temporal-quantity :quant 1 :unit (天))`; also `(月)`, `(年)`, `(岁)`.
- Measurements:
  - 震级7.2级 → `(seismic-quantity :quant 7.2 :unit (级))`.
  - 15.5千米 → `(distance-quantity :quant 15.5 :unit (千米))`.
  - 北纬23.77度 → `(location :direction (北) :quant 23.77 :unit (度))`.
- Distributives:
  - 每位设计师 → `(设计师 :mod (每位))`.
  - 每队设计师 → `(设计师 :part (每队))`.
  - 两队设计师 → `(设计师 :part (队 :quant 2))`.
  - 剩下的N强设计师 → `(设计师 :mod (N强) :ARG0-of (剩下-01 :aspect state))`. 剩下的时间 → `(时间 :mod (剩下))`.

**Named entities**
- A quoted title of an event, show or award is one name containing all its words, ordinals included:
  - “中国首届非职业优秀管乐团队展演” → `(show :name (name :op1 "中国" :op2 "首届" … :op7 "展演"))`.
  - “第四届北京十大杰出青年” → `(award :name (name :op1 "北京" … :op4 "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`. In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员.
- 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Write a name with every word that is written in it:
  - 美丽佳人杂志 → `:op1 "美丽" :op2 "佳人" :op3 "杂志"`.
  - Lexus GS 汽车 → three ops.
  - 恒春地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - 台湾花莲县近海 → `(近海 :part-of (county :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))`.
- Organization types:

  | Named entity | Type |
  |---|---|
  | 国务院, 全国人大常委会, 全国艺术教育委员会, 中央气象署, 县议会 | `government-organization` |
  | 全国政协 | `political-organization` |
  | 国民党, 民进党 | `political-party` |
  | 协会, 学会, 文联 | `organization` or `association` |
  | 解放军军乐团 | `armed-organization` |
  | Magazines | `magazine` (once `publication`) |
  | Newspapers | `newspaper` |
  | Companies and brands (SPiN, 惠普, 欧莱雅, 罗德与泰勒) | `company` |
  | Teams (梦之队) | `organization` |
  | 天主教 | `religious-organization` |
  | 梵蒂冈 | `country` |
  | A ministry (教义部) | `organization` |

- Other named things:
  - Facebook → `platform`. A museum → `museum`.
  - Named roads (中横公路, 苏花改) → `road`. 台铁北回线 → `(railway-line :name (name :op1 "台铁" :op2 "北回线"))`.
  - 全台 → `(region :name (name :op1 "全" :op2 "台"))`.
  - Festivals → `festival` with the name split into words. 文化大革命 → `event`. A car model → `vehicle`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
- Under 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 (ARG2 for 聘 and 推举) is that title node. With no organization: 当选教宗 → `当选-01 :ARG1 (教宗)`, with no have-org-role.
- Several titles in one organization: `(and :op1 (演奏员 :ARG3-of h) :op2 (指挥 :ARG3-of h))`, re-using one have-org-role-91 h. Use `consecutive` instead of `and` when 先后 says they came one after another.
- A title in apposition to a named person (news) → `(person :name … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗)))`. This holds even without an organization: 教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`.
- A title without an organization (艺术总监, 评委) that is not in apposition → no have-org-role-91.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description). Use one identity-91 per description, joined under `and`.
  - X不是罪，但Y是 → two identity-91, each with its own 罪 node.
- A colon or 当中 that lists the members of a group → `include-91`:
  - 欧洲的时尚之都：伦敦、巴黎… → `(时尚之都 :ARG1-of (include-91 :ARG2 (and city …)))`.
  - 系列当中的3款设计 → `(设计 :ARG1-of (include-91 :ARG2 (系列 …)))`.
- Adjective predicates with no roleset → `have-mod-91`:
  - 乐谱版本不统一 → `(have-mod-91 版本 (统一) :polarity -)`.
  - 两队人数不均 → `(have-mod-91 :ARG1 (人数 :part (队 :quant 2)) :ARG2 (不均))`.
- 位于 X → `have-place-91` (ARG1 the thing, ARG2 the place). Never 位于-01: both runs got this wrong.
- 有 introducing participants of an event inside a time span is dropped: 本季有16位设计师争取冠军头衔 → `(争取-01 :ARG0 (设计师 …) :ARG1 (头衔) :temporal (本季))`, not exist-91.
- Other locative or thetic 有 → `exist-91`.
  - 是 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻)`.
  - X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`.
  - 立场有了一定的缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定)))`.
- Possession → `have-91`. 有N美元的预算和N天的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 …)) :purpose (完成-01 …))`.
- 有了 + event noun → `(have-91 他 (掌握-01 …))`.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`. 以X为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 以X作为材料 → `作为-01` with `:aspect state`. 作为 meaning "serve as" → `作为-02`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 淘汰豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 winner :aspect process) :aspect process))`.
- 为X立法 / 为X设计 → `:affectee X`. 对X具有意义 → `:affectee X`.
- 在某些情况下 → `:condition (情况 :mod (某些))` on the event, not `:place`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (等)`. A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`. 例如 at the start of a sentence → root `(have-example-91 :ARG2 main-event)`.
- 被祝福的人或人民 → `(or :op1 人 :op2 人民 :ARG1-of (祝福-01 …))`: the participle modifies the whole `or`.

**Discourse connectives**
- 而 / 但 / 不过 at the start of a sentence → no node. When the gold annotates a sentence-initial 不过 at all, it is `but-91 :ARG2 main`.
- 而 joining an extra clause inside a sentence:
  - When the clause adds a contrasting rule → `contrast-91 :ARG2`, and all the following negated clauses go together under one `and` as ARG2.
  - Otherwise → `and`.
- Use `contrast-91` for a real contrast (X不是…但Y却是). The gold kept 却 as `:mod (却)` once and dropped it once.
- 但 / 但是 inside a sentence → `but-91` (ARG1 the first clause, ARG2 the 但 clause), never `and-but`. 虽然…但 → also but-91.
  - In X表示A，但该文件指出B the two speech events are the args: `(but-91 :ARG1 (表示-01 …) :ARG2 (指出-01 …))`.
- 并 joining a clause → the clause goes under `and`, with `:mod (并)` on the verb.
- 因 / 因为 / 由于 / 鉴于 X:
  - When it is the whole sentence → root `(have-reason-91 :ARG1 Y :ARG2 X)`.
  - Otherwise → `:reason X` on the event, or `:ARG1-of (have-reason-91 :ARG2 X)`.
  - News: 因为 / 受…影响 → `:cause`.
- 凭借 → `:reason (凭借-01 …)`. 通过X来Y → `Y :manner X`.
- 以投票方式 → `:manner (投票-01 :ARG0 …)` (no 方式 node). 透过X选出Y → `(选出-01 … :purpose-of (X))`.
- `consecutive` only for life events in time order or an explicit 之后 / 从此 / 后来 / 结果 (结果 also gets `:mod (结果)`). A list of tasks or rules, and clauses with 并 → `and`.
- Adverbs:
  - Keep 才, 曾, 却, 同样, 仍然, 通常, 分别, 一度, 只, 只能, 全面, 均, 都 as `:mod`.
  - 亲自 and 一同 → `:manner`. 最后 → `:temporal (最后)`. 连续 / 再次 → `:frequency`. 一直 → `:temporal (一直)`. 事先 → `:temporal` on the event it modifies (达到), not on 要求.
  - The gold usually drops 还, 也, 亦, 已经, 完全, 同时 (as a connective), 更, 不仅.
- A quoted sentence appended after a comma with no speech verb (…宣布了这一变化，“人们不应…”) → `(implicit-predicate :ARG0 speaker :ARG1 (content))`, as one more `:opN` of the `and`. Its content events carry `:quote` pointing back to the implicit-predicate.

**Temporal and locative words**
- The Chinese word is the concept, with `:op1`. Never use English after / before:
  - X后 → `(后 :op1 X)`. X之前 → `(之前 :op1 X)`. X期间 → `(期间 :op1 X)`.
  - 工作期间 → `(期间 :op1 (工作-01 :ARG0 …))`.
  - 截至 DATE → `(截至 :op1 date)`.
  - 四个月内 → `:range (内 :op1 (temporal-quantity …))` on the event.
  - 1968年底 → `(底 :part-of (date-entity :year 1968))`.
- X时 with an event X → `:temporal X`, the event directly, with NO 时 node. Both runs wrongly wrote `(时 :op1 …)`.
- 会上 → `:place (上 :op1 (会))`. 本次挑战 → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`:
  - 担任 in a programme, 选择, 告知, 竞赛-01, and design and complete tasks.
  - 重申, 宣布, 批准, 当选, 决定.
  - An event under 可以 / 能 / 不能 / 不应 (神父可以祝福X, 神父不能祝福同性婚姻, 上帝不能祝福罪恶).
  - 不应被要求 → performance.
  - Do not use habitual for these.
- 表示, 指出 and 视 → `state`. 允许 in an announced permission → `state` (habitual only in a rule list).
- An event nominalized under 提案 / 建议 / 希望 / 豁免 / 用作 / 宣传 → `process`.
- `state`:
  - Holding a post, identity-91, exist-91, have-91, have-mod-91.
  - 须-01, 作为-01, 用作-01, 包含, 具有, 喜欢, 知名, 凭借, 价值, 坚定.
  - Negated rules and negated 改变 (没有改变立场).
- Repeated actions over years and general rules → `habitual` (试图, 吸引 with 一直).

**Document level**
- Temporal:
  - Every main event of a past report or programme description, rules included → `(document-creation-time :before EVENT)`. Never `:overlap` or `:after` with document-creation-time.
  - A date and its event: `(date :overlap event)`.
  - Chain every other event of the sentence to the main event, mostly with `:overlap`. Use `:before` / `:after` only for a clear order (prize 获得 after the work: `(have-91 :after 获得-01)`).
- Modal:
  - Write `(root :modal author)` once.
  - Each event gets `(author :full-affirmative X)`, or `:full-negative` when negated (不 / 未 / 没有 / 不会), reported content included.
  - Ability or permission (可, 可以, 能, 能够 + verb) → `(author :neutral-affirmative EVENT)`. Both runs wrongly wrote full-affirmative for 可得到, 可选择 and 能够晋身. Exception: in the news gold, 批准神父可以祝福 had 祝福 full-affirmative, because the permission is granted by 批准.
  - 须-01: write `(author :full-affirmative 须-01)` and `(须-01 :unspecified X)` for its ARG1 event and every purpose event under it. Never `(author :full-affirmative X)` for those.
- Coref:
  - Chain repeated entities across sentences with `:same-entity`, earlier to later: the main person, the designers, the judges (评审们), the magazine, companies, cities, organizations (梵蒂冈, 教会), 上帝, and 本季 with the show.
  - Chain repeated events with `:same-event`.
  - Never write a self-loop such as `(x :same-event x)`, and never link two different people.
  - Same-sentence repeats are re-entrancies, not coref triples.
