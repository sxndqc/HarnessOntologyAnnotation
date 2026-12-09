- These notes apply to every document: biographies, programme descriptions and news. Many of the rules below were broken in both practice runs, so check your output against each one before you finish.

**Form**
- Never use `:poss`; write `:possessor`. Never use `:domain`, `:beneficiary`, or `:time` on an event. Do not invent role names (no `:quote-of` on an `or`, no `:frequency (通常)`).
- Write one graph per sentence line. Never use `multi-sentence`.
  - Use `(x / and :snt1 … :snt2 …)` only when the line holds two sentences ended by 。.
  - Two clauses of one sentence joined by a comma → `and :op1 … :op2 …`, never `:snt`.
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: break it into its parts. Name strings, however, stay quoted: `:op1 "方济各"`.
- Never put `:modal-strength` in a sentence graph.
- Within one sentence, a pronoun or 这 whose antecedent is in the same sentence is the antecedent's variable again, not a new node.
  - 方济各于2013年当选教宗，他一直试图… → 试图-01 :ARG0 is the 方济各 variable. Never write a new `individual-person :refer-person 3rd`.
  - 海蒂·克隆…，她会担任… → 担任-01 :ARG0 is the 海蒂 variable.
  - 他们选择了 Michelle, with 他们 = 保持真我队 → :ARG0 is the team variable.
  - A 这 that refers back to the clause just before it is that event: 神父将被允许…为同性伴侣祝福，这…具有重要意义 → `(允许-01 :ARG1 (祝福-01 …) :ARG0-of (具有-01 :ARG1 (意义 …) :affectee …))`. Do not write a 这 node and an `and` root.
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
  - 存在 → 存在-01 (not exist-91): 教育意识存在问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题))`.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives.
  - Use `-00` only when the lookup returns nothing.
  - Exception: the gold wrote 停驶-01 and 失联-01, which are not in the lookup.
  - The runs wrongly wrote -00 or a bare word for words the lookup has: 封闭-01, 离谱-01, 接驳-01, 损毁-01, 虚报-01, 招生-01, 脱颖而出-01, 参政-01, 作出-01, 体检-01, 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 倒塌-01, 半倒-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- Do not drop a verb that governs another verb. Each of these is its own predicate:
  - 开始自学X → `(开始-01 :ARG0 he :ARG1 (自学-01 …))`.
  - 到山东招生 → `(到-01 :ARG0 org :ARG1 (province 山东) :purpose (招生-01 :ARG0 org))`.
  - 赴国外担任评委 → `(赴-01 :ARG0 he :ARG1 (国外) :purpose (担任-01 …))`.
  - 进入政界参政 → `(进入-01 :ARG1 (政界) :purpose (参政-01) :temporal (从此))`.
- 进行 has two senses:
  - Transitive (进行对比, 进行监督) → 进行-01 (ARG0 the agent, ARG1 the activity).
  - Intransitive, with the activity as subject (所有挑战赛以队制形式进行; 祝福仪式不应与民事结合同时进行) → `进行-04` or `进行-01 :ARG0 (the activity)`, with `:aspect performance` (state when negated as a rule).
- 称:
  - 称 meaning "say / claim" → 称-02 (ARG0 the speaker, ARG1 the content).
  - 称其“…” (calls / describes him as …) → 称-01 (ARG0 the speaker, ARG1 the person, ARG2 the description).
- Roles of other verbs, from the lookup or the gold:
  - 不再-01: ARG0 is the event that stops, not the person. 至2010年7月不再担任 → `(不再-01 :ARG0 (担任-01 :ARG0 he :ARG1 title) :temporal (至 :op1 date))`.
  - 被聘为X → `聘-01 :ARG0 hirer :ARG1 person :ARG2 X` (not 聘为-01).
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
  - 国歌的使用出现了乱象 → `(出现-01 :ARG0 (使用-01 :ARG1 国歌) :ARG1 (乱象 …))`.
  - 被X评选为Y → `(评选-01 :ARG0 X :ARG1 Y :ARG2 person)`. 获评为“award” → `(评为-01 :ARG1 person :ARG2 award)`.
  - 通过体检、政审 → `(通过-03 :ARG0 person :ARG1 (and (体检) (政审)))`: 体检 as the object of 通过 is a noun.
  - 未满年龄要求 → `(满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -)`.
- Senses to choose with care:
  - 认为-02 (ARG1 the content). The gold also used 认为-01 with ARG0 and ARG1.
  - 评价-02: ARG0 the speaker, ARG1 the person, ARG2 what is said.
  - 誉为-01 (ARG0, ARG1 the one praised, ARG2 what it is praised as).
  - 呼吁-01: ARG2 the action, often `(让-02 :ARG1 people :ARG2 event)`.
  - 了解-02 (to know), 摸索-02.
  - 反映-02 for "reflect / bring out" (反映出来), with ARG1 the thing reflected. 通过立法反映 → `:medium (立法-01)`.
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
- Adjectives in a description that have a roleset are predicates with ARG0 the thing described: 动作朴实大方，适度严谨 → `(and (朴实-01 :ARG0 动作) (大方-01 :ARG0 动作) (适度-01 …) (严谨-01 …))`. Use have-mod-91 only when there is no roleset.
- 知名:
  - As a predicate → 知名-01 (ARG0 the famous one).
  - Before a noun → `:mod (知名)`: 知名演员 → `(演员 :mod (知名))`.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Other event nouns with a roleset also become predicates: 提案-01, 专访-01, 价值-01, 竞赛-01 (`节目 :mod (竞赛-01 :aspect performance)`), 投票-01, 心爱-01, 有关-01, 帮助-01 (上帝帮助 → `(帮助-01 :ARG0 上帝)`).
- 提案 is ALWAYS 提案-01 with ARG0 the proposer; both runs got this wrong. 为X立法 → `立法-01 :affectee X`, never ARG1:
  - 他提出为国歌立法的提案 → `(提出-01 :ARG0 he :ARG1 (提案-01 :ARG0 he :ARG1 (立法-01 :affectee (国歌) :aspect process)))`.
  - 为我们的国歌立法 → `(立法-01 :affectee (国歌 :possessor (person :refer-person 1st :refer-number plural)))`.
- 设计 meaning someone's or the winning design (其设计, 优胜设计, 其心爱设计) → `(设计-01 :ARG0 designer …)`. A counted design (6款设计) stays the noun 设计.
- Nouns with no roleset stay bare nouns:
  - 考究, 分析, 缓和.
  - 祝福 as a noun subject or object (接受祝福, 祝福是一种仪式) → `(祝福)`. As a modifier: `仪式 :mod (祝福)`.
  - Verbal 祝福 (神父祝福X) → 祝福-01.
- 让 meaning "make / let" is its own predicate: `(让-02 :ARG0 causer :ARG1 person :ARG2 event)`. 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
- Modal words:
  - In rules, challenge texts and a person's stated opinion, these are predicates with the event as their ARG0: 必须 → 必须-01, 理应 → 理应-00. 须 → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`.
  - 认为 A，理应 B，所以必须 C (于海认为…) → `(认为-02 :ARG1 (have-reason-91 :ARG1 (必须-01 :ARG0 (立法-01 :purpose (保护-01 …))) :ARG2 (have-reason-91 :ARG1 (理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 法律 …))) :ARG2 (and identity-91 identity-91))))`.
  - In news reporting (该文件指出，神父必须…做出决定), the gold wrote no modal node: the event 决定-01 is directly the ARG1 of 指出. Never turn 必须 into 须-01.
- These words get no node: 可, 可以, 能, 能够, 不能, 应, 应该 (as an auxiliary), 不可, 不应, 会, 将, 要, 只好. They only change the modal triple at document level (see Document level).

**People, pronouns and nouns**
- A named person:
  - In news articles (anything reporting statements, the Vatican, earthquakes…) → `person`, with `:name`.
  - In biographies and programme descriptions → `individual-person`, in every sentence (never switch to `person` partway through).
  - Never add `:refer-person` / `:refer-number` to a named person.
- Pronouns with no antecedent in the sentence:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`. 幼年的他 → add `:mod (幼年)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. 咱…大家 → `:refer-person incl`.
  - 这 used as subject or object, with no clause to point back to → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子, 神父. 人们 → `(人们)`.
  - 所有人 → `(人 :quant (所有))`. 同性恋者 → `(者 :mod (同性恋))`. 建议人 → `(人 :ARG0-of (建议-01 …))`.
- Keep these as one node, do not split them:
  - 优胜者 (never `者 :mod 优胜`; 优胜的两位设计师 → `(优胜者 :quant 2 :unit (位))`).
  - 本季, 本集, 侍应服, 球童服, 国家级, 时尚之都, 性行为, 天主教会, 别人, 视唱练耳.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`.
  - 两人一队 → `(implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1))`.
  - 第十一季回顾 → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`.
  - 不应被要求达到完美及彻底道德分析 → `(and :op1 (达到-01 …) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - 电视广告 → `(广告 :mod (电视))`.
  - 杂志内页 / 杂志封面 → `(内页 :part (杂志))`, `(封面 :part (杂志))`.
  - 样板戏片段 → `(片段 :part (戏 :topic (样板)))`.
- When the first part names the subject or field, use `:topic`:
  - 工程兵 → `(兵 :topic (工程))`. The same for 二奶歌, 商业活动, 庆典活动 and 道德考究.
  - 语录歌 → `(歌 :topic (语录))`.
  - 乐评界 → `(界 :topic (乐评))` (never one node 乐评界).
  - 音乐比赛 → `(比赛 :topic (音乐))`.
  - 爱国主义 → `(主义 :topic (爱国))`.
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
  - Exception: 在速度、力度等方面没有统一标准 → `(exist-91 :ARG1 (方面 :example (and …)) :ARG2 (标准 :mod (统一)) :polarity -)`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰及手势 → `(and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.
- Y in a containing group (天主教会中的社区) → `(社区 :part (天主教会 …))`.
- A unit inside an organization: 解放军总政治部 → `(政治部 :mod (总) :part (armed-organization :name (name :op1 "解放军")))`.
- 院校学习阶段 → `(阶段 :duration-of (学习-01 :ARG0 he :place (院校)) :mod (正规) :mod (紧张))`.
- 本次挑战的材料 → `(材料 :place (挑战 :mod (本次)))`. 以往各季 → `(各季 :temporal (以往))`. 在历史上 → `:place (历史)`.
- 在天主教堂，祝福是… → `:place` goes on the subject 祝福, not on identity-91.
- 一种X in a definition is dropped: `(仪式 …)`, with no quant or unit.
- Negated adjectives or nouns: 不尊重 → `(尊重 :polarity -)`.
- "X or Y" lists use `or`: a list of kinds of behaviour joined with "or", and 在婚丧、商业活动中 → `:place (or (婚丧) (活动 :topic (商业)))`.
- Classifiers are `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - The same goes for 份, 款, 名, 个, 辆, 部, 套, 则, 次, 场, 所, 处, 栋.
  - 这一变化 → `(变化 :mod (这) :quant 1)`.
  - 一男一女 → `(男 :quant (一))`, `(女 :quant (一))`.
- Vague numbers are concept nodes: `:quant (x / 几)`, `(x / 多)`, `(x / 许多)`, `(x / 数)`, `(x / 十余)`. Keep the word written: 数天 → 数, not 几. 70多岁 → `:age (多 :op1 70)`.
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
- A quoted honorary description or an article title that is an ordinary phrase is NOT a name. Break it into its parts:
  - 授予“德艺双馨的名师名家” → `:ARG1 (and (名师 :mod (德艺双馨)) (名家 :mod 德艺双馨))`.
  - 以《军中第一青年指挥》为题评价于海 → `(评价-02 :ARG0 paper :ARG1 于海 :instrument (题 :ARG0-of (为-01 :ARG1 (指挥 :mod (青年) :place (军中) :ord (ordinal-entity :value 1)))))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`.
  - In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员.
  - 第十一届、十二届全国政协委员 → `:ord (and (ordinal-entity 11 …) (ordinal-entity 12 …))` on the organization, with one 委员.
- 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Write a name with every word that is written in it:
  - 美丽佳人杂志 → `:op1 "美丽" :op2 "佳人" :op3 "杂志"`.
  - Lexus GS 汽车 → three ops.
  - 恒春地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - 台湾花莲县近海 → `(近海 :part-of (county :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))`.
- Province + city (山东日照) is two entities, every time (place of origin, birthplace): `(city :name (name :op1 "日照") :place (province :name (name :op1 "山东")))`. Never one name "山东 日照".
- Organization types:

  | Named entity | Type |
  |---|---|
  | 国务院, 全国人大常委会, 全国艺术教育委员会, 中央气象署, 县议会 | `government-organization` |
  | 全国政协 | `political-organization` |
  | 国民党, 民进党 | `political-party` |
  | 协会, 学会, 文联 | `organization` (gold in the last document) or `association` |
  | 解放军军乐团 | `armed-organization` |
  | Magazines, and 《音乐周报》 | `magazine` (once `publication`) |
  | Newspapers (报, 解放军报) | `newspaper` |
  | Companies and brands (SPiN, 惠普, 欧莱雅, 罗德与泰勒) | `company` |
  | Teams (梦之队) | `organization` |
  | 天主教 | `religious-organization` |
  | 梵蒂冈 | `country` |
  | A ministry (教义部) | `organization` |
  | Named schools and universities | `university` or `school` |

- Other named things:
  - Facebook → `platform`. A museum → `museum`.
  - Named roads (中横公路, 苏花改) → `road`. 台铁北回线 → `(railway-line :name (name :op1 "台铁" :op2 "北回线"))`.
  - 全台 → `(region :name (name :op1 "全" :op2 "台"))`.
  - Festivals, and named 夏令营 listed with festivals → `festival`, with the name split into words. 文化大革命 → `event`. A car model → `vehicle`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
- Under 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 (ARG2 for 聘 and 推举) is that title node. With no organization: 当选教宗 → `当选-01 :ARG1 (教宗)`, with no have-org-role. 连任 has no ARG1.
- Several titles in one organization: `(and :op1 (演奏员 :ARG3-of h) :op2 (指挥 :ARG3-of h))`, re-using one have-org-role-91 h.
  - 任A、B、C (no 先后) → `consecutive` instead of `and`.
  - 先后任A、B、C → `and`, with `:mod (先后)` on 任-01.
- A title in apposition to a named person (news) → `(person :name … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗)))`. This holds even without an organization: 教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`.
- These get no have-org-role-91:
  - A title without an organization (艺术总监, 评委, 首任主席) that is not in apposition.
  - X等十余所大学的兼职教授 → `(教授 :mod (兼职) :place (大学 :quant (十余) :unit (所) :example (and school school school (等))))`.
  - 比赛的评委 → `(评委 :place (比赛 …))`.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description).
  - Use one identity-91 per description, joined under `and`.
  - A list of titles after one 是 (他是A，B，C) → one identity-91 whose ARG2 is `(and A B C)`.
  - X不是罪，但Y是 → two identity-91, each with its own 罪 node.
- A colon or 当中 that lists the members of a group → `include-91`:
  - 欧洲的时尚之都：伦敦、巴黎… → `(时尚之都 :ARG1-of (include-91 :ARG2 (and city …)))`.
  - 系列当中的3款设计 → `(设计 :ARG1-of (include-91 :ARG2 (系列 …)))`.
- Adjective predicates with no roleset → `have-mod-91`:
  - 乐谱版本不统一 → `(have-mod-91 版本 (统一) :polarity -)`.
  - 两队人数不均 → `(have-mod-91 :ARG1 (人数 :part (队 :quant 2)) :ARG2 (不均))`.
- 位于 X → `have-place-91` (ARG1 the thing, ARG2 the place). Never 位于-01.
- 有 introducing participants of an event inside a time span is dropped: 本季有16位设计师争取冠军头衔 → `(争取-01 :ARG0 (设计师 …) :ARG1 (头衔) :temporal (本季))`, not exist-91.
- Other locative or thetic 有 → `exist-91`.
  - 是 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻)`.
  - X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`; the second time, re-use the same 中 node.
  - 立场有了一定的缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定)))`.
- Possession → `have-91`. 有N美元的预算和N天的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 …)) :purpose (完成-01 …))`.
- 有了 + event noun → `(have-91 他 (掌握-01 …))`, with `:aspect state` on both.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`. 以X为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 以X作为材料 → `作为-01` with `:aspect state`. 作为 meaning "serve as" → `作为-02`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 淘汰豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 winner :aspect process) :aspect process))`.
- 为X立法 / 为X设计 → `:affectee X`. 对X具有意义 → `:affectee X`.
- 在某些情况下 → `:condition (情况 :mod (某些))` on the event, not `:place`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (等)`.
  - A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`. This holds also for X、Y、Z等民族乐器 → `(乐器 :mod (民族) :example (and X Y Z (等)))`.
  - 例如 at the start of a sentence → root `(have-example-91 :ARG2 main-event)`.
- 被祝福的人或人民 → `(or :op1 人 :op2 人民 :ARG1-of (祝福-01 …))`: the participle modifies the whole `or`.

**Discourse connectives**
- 而 / 但 / 不过 at the start of a sentence → no node. When the gold annotates a sentence-initial 不过 at all, it is `but-91 :ARG2 main`.
- 而 joining an extra clause inside a sentence:
  - When the clause adds a contrasting rule → `contrast-91 :ARG2`, and all the following negated clauses go together under one `and` as ARG2.
  - Otherwise → `and`.
- Use `contrast-91` for a real contrast (X不是…但Y却是). The gold kept 却 as `:mod (却)` once and dropped it once.
- 但 / 但是 inside a sentence → `but-91` (ARG1 the first clause, ARG2 the 但 clause), never `and-but`. 虽然…但 → also but-91.
  - In X表示A，但该文件指出B the two speech events are the args: `(but-91 :ARG1 (表示-01 …) :ARG2 (指出-01 …))`.
- 并 joining a clause:
  - In biographies the gold puts no node for 并: the clause goes under `and`, or under `consecutive` when it follows in time (自办X，并被推举为主席 → consecutive).
  - In other texts, `:mod (并)` on the verb is acceptable.
- 因 / 因为 / 由于 / 鉴于 X:
  - 因X而Y, when it is the whole sentence → root `(have-reason-91 :ARG1 Y :ARG2 X)`. Both runs wrongly wrote `Y :reason X` for 于海因…而知名.
  - When it is one clause of several → `(have-reason-91 …)` for that clause, or `:reason X` on the event.
  - 所以 → `have-reason-91` (ARG1 the 所以 clause, ARG2 the reason).
  - News: 因为 / 受…影响 → `:cause`.
- 凭借 → `:reason (凭借-01 :ARG0 subject …)`. 通过X来Y → `Y :manner X`; 通过立法反映 → `:medium`.
- 以投票方式 → `:manner (投票-01 :ARG0 …)` (no 方式 node). 透过X选出Y → `(选出-01 … :purpose-of (X))`.
- `consecutive`:
  - Use it for life events in time order, or with an explicit 之后 / 从此 / 后来 / 结果 (结果 also gets `:mod (结果)`).
  - 考入X之后，他才开始Y → `(consecutive :op1 (考入-01 …) :op2 (开始-01 … :mod (才)))`, not `:temporal (之后 …)`.
  - 从此 is also kept as `:temporal (从此)` on its event.
  - A list of tasks or rules → `and`.
- Adverbs:
  - Keep 才, 曾, 却, 同样, 仍然, 通常, 分别, 一度, 只, 只能, 全面, 均, 都, 甚至 as `:mod`. 成功(考入) → `:mod (成功)`. 顺利 → `:manner`.
  - 只有 (只 + 有) → `:mod (只)` on the exist-91 or have-91, not on the noun.
  - 亲自 and 一同 → `:manner`. 最后 → `:temporal (最后)`. 再次 → `:frequency`. 连续 → `:frequency` or `:mod`. 一直 → `:temporal (一直)`. 事先 → `:temporal` on the event it modifies (达到), not on 要求.
  - The gold usually drops 还, 也, 亦, 已经, 完全, 同时 (as a connective), 更, 不仅.
- A quoted sentence appended after a comma with no speech verb (…宣布了这一变化，“人们不应…”) → `(implicit-predicate :ARG0 speaker :ARG1 (content))`, as one more `:opN` of the `and`. Its content events carry `:quote` pointing back to the implicit-predicate.

**Temporal and locative words**
- The Chinese word is the concept, with `:op1`. Never use English after / before:
  - X后 → `(后 :op1 X)`. X之前 → `(之前 :op1 X)`. X期间 → `(期间 :op1 X)`.
  - 工作期间 → `(期间 :op1 (工作-01 :ARG0 …))`.
  - 截至 DATE → `(截至 :op1 date)`. 至 DATE → `(至 :op1 date)`: use the word written.
  - 四个月内 → `:range (内 :op1 (temporal-quantity …))` on the event.
  - 1968年底 → `:temporal (底 :part-of (date-entity :year 1968))`. Never put 底 inside a date-entity.
  - A span between two dates, never `date-interval`:
    - X年至Y年间 → `:duration (间 :op1 date1 :op2 date2)`.
    - 在X至Y间 → `:duration (between :op1 date1 :op2 date2)`.
- A time phrase that opens a sentence with several clauses (2010年7月后，他…，…，…) → `:temporal` on the root `and`, not on the first clause only.
- X时 with an event X → `:temporal X`, the event directly, with NO 时 node.
- 会上 → `:place (上 :op1 (会))`. 本次挑战 → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`:
  - 担任 in a programme, 选择, 告知, 竞赛-01, and design and complete tasks.
  - 重申, 宣布, 批准, 当选, 决定, 成为, 建议 (in 建议人), 提案-01.
  - An event under 可以 / 能 / 不能 / 不应 (神父可以祝福X, 神父不能祝福同性婚姻, 上帝不能祝福罪恶).
  - 不应被要求 → performance.
  - A negated experience (没有接触过) → performance.
  - Do not use habitual for these.
- 表示, 指出 and 视 → `state`. 允许 in an announced permission → `state` (habitual only in a rule list).
- An event nominalized under 提案 / 建议 / 希望 / 豁免 / 用作 / 宣传 → `process`.
- `state`:
  - Holding a post, identity-91, exist-91, have-91, have-mod-91.
  - 须-01, 作为-01, 用作-01, 包含, 具有, 喜欢, 知名, 凭借, 价值, 坚定, 满-02, 存在-01.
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
  - Ability or permission (可, 可以, 能, 能够 + verb) → `(author :neutral-affirmative EVENT)`. Both runs wrongly wrote full-affirmative for 能用乐器演奏 (gold: neutral-affirmative), 可得到, 可选择 and 能够晋身.
    - Exception: in the news gold, 批准神父可以祝福 had 祝福 full-affirmative, because the permission is granted by 批准.
  - 须-01: write `(author :full-affirmative 须-01)` and `(须-01 :unspecified X)` for its ARG1 event and every purpose event under it. Never `(author :full-affirmative X)` for those.
- Coref:
  - Chain repeated entities across sentences with `:same-entity`, earlier to later: the main person, the designers, the judges (评审们), the magazine, companies, cities (日照 in s1 and s6), organizations (梵蒂冈, 教会), 上帝, and 本季 with the show.
  - A dropped-subject `implicit-argument` that stands for the main person (任…, 自办…, 举办…) joins the person's coref chain too.
  - Chain repeated events with `:same-event`.
  - Never write a self-loop such as `(x :same-event x)`, and never link two different people.
  - Same-sentence repeats are re-entrancies, not coref triples.
