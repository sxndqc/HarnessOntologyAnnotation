NOTES FOR CHINESE UMR DOCUMENT ANNOTATION (read after the specification)

These notes come from scoring earlier annotations against gold Chinese UMR with AnCast++.

Recent scores (0-100):
- Comprehensive scores were 31-47. Sentence graphs were 34-48, modal 26-73, temporal 22-44 and coreference 0-6.
- One 59-sentence document scored 0 on everything. Its output stopped after sentence 5, its roots had no variables, it contained "?", and it ended with an apology.
- In a 35-sentence document, four sentences scored as EMPTY (0) because they were unparseable:
  - concepts contained spaces, such as (x / 上场 挑战中), (x / 本次 挑战), (x / 回到 纽约后) and (x / 准备 工作);
  - roots had no variable, such as (but-91 :ARG1 ...).
  - The modal score also fell to 26, because aspect values were written as modal values and many events were marked partial-affirmative.

Where the points are, in order:
1. A complete, parseable graph for EVERY sentence.
2. Correct concepts and argument structure.
3. Modal links to author.
4. Temporal links.

Coreference rarely matches, so keep it simple.

== 0. Completion and validity (most important) ==

1. Start the output directly with "# ::snt 1".
   - Write no preamble, commentary, apologies or disclaimers anywhere.
   - Never say you could not finish.

2. Annotate every numbered sentence, then write the single document block at the end.

3. Long documents (30+ sentences) need a budget. A lean but valid graph for every sentence beats rich graphs for a few.
   - Give each sentence its main predicates, core arguments, named entities, polarity and aspect.
   - In the document block, give each event one modal line and one temporal line.
   - Add coreference only for the main recurring entities.

4. Before writing each sentence, check these HARD validity rules. Breaking any of them makes the whole sentence score 0.
   - Every node has its own variable: the root, every connective (and, but-91, consecutive, multi-sentence), every name node and every nested entity.
     - Wrong: (but-91 :ARG1 ...).
     - Right: (s24b / but-91 :ARG1 ...).
   - A concept is ONE token with NO spaces.
     - Never write two words as one concept.
     - Never write a phrase such as 回到 纽约后 as a concept. Decompose it, e.g. (后 :op1 (回到-01 :ARG1 city)).
   - There is no "?", no "..." and no empty value. Parentheses are balanced.
   - Use only real UMR roles and attributes.
     - Never write :modal-strength inside a sentence graph.
     - Never write :poss, :op2 on a person, have-org-role-92 or have-rel-role-92.
     - Never use a made-up value such as :degree intensifier. Use the actual word: :degree 极为.
   - :aspect takes only these values: state, habitual, activity, process, performance, endeavor.
     - Modal values (partial-affirmative and so on) go ONLY in the document block.

5. Variables:
   - Use s<N><letters>, unique across the document.
   - Never reuse another sentence's variable inside a sentence graph.
   - The document block may refer only to variables that actually exist, and to event or concept nodes, never to name nodes.
   - Before finishing, check each variable in the document block against the graphs.

== A. Graph shape ==

6. Give exactly one graph per numbered sentence. Join clauses under one rooted connective.
   - A line with two sentences separated by 。 → (sNm / multi-sentence :snt1 ... :snt2 ...).

7. Put :aspect only on events.

== B. Concepts and tokenization ==

8. Concepts are the Chinese words of the text. English is used only for UMR abstract concepts and entity types.

9. One token gives one concept. Never split a token.
   - 不战而降 → 不战而降-01. Not 降 :manner (战 :polarity -).
   - 带来 → 带来-01.
   - 此前, 婚后, 今日, 该国 and 该邦 stay whole. 该国 and 该邦 take :refer-number singular.

10. The gold DOES decompose some words:
   - agentive and derived nouns:
     - 工作 人员 → 人员 + 工作-01
     - 发行量 → 量 + 发行-01
     - 读者 → 者 + 读-01
     - 保暖服 → 服 :mod 保暖
     - 优缺点 → (and :op1 优点 :op2 缺点)
     - 淘汰 豁免权 → (权 :mod (豁免-01 :ARG1 淘汰-01 :ARG2 挑战))
   - degree compounds:
     - 严寒 → 寒 :extent 严
     - 最低 → 低 :degree 最
     - 最高 → have-degree-91 :ARG2 高 :ARG3 最
   - demonstrative + classifier tokens:
     - 这集 → 集 :mod 这
     - 这场 大雨 → 大雨 :mod 这场

11. Sense suffixes.
   - Put a sense suffix ONLY on predicates used as events. Plain nouns get no suffix: 内战, 攻势, 行动, 反攻, 援助, 抗议, 装备, 革命, 专访.
   - Wrong: 内战-00, 攻势-00, 行动-00.
   - Default to -01. Prefer -01 over -00 for real verbs: 开始-01, 联合-01, 政变-01, 分-01 (分为), 有别-01 (有别于), 胜出-01, 作为-01, 须-01.
   - Gold senses seen so far:
     - 要求-01, 降-01, 至-02, 吸引-02, 协助-02, 认为-02, 称-02, 加入-02, 治理-02, 追溯-02;
     - 升级-02, 高-02, 进行-04 (挑战 以 形式 进行), 指-02, 为-02 (以 X 为 灵感).
   - Use -00 only for clearly unlisted compounds: 出演-00, 制伏-00, 动手脚-00, 得分-00, 染疫-00, 奏请-00.

12. Adjectives, states and manner words become predicates when they predicate.
   - Gold examples: 急骤-01 :ARG1 气温; 有限-01; 安全-01; 众多-01; 异常-01; 普遍-01 :degree 极为; 不足-01 :ARG0 时间 :ARG2 temporal-quantity.
   - Do not use have-mod-91.
   - 不同 → (同-01 :polarity -).

13. Modal and obligation verbs.
   - 须 / 必须 is a predicate: (须-01 :ARG0 agent :ARG1 event).
   - 可能, 要 and 可 are usually :mod on the event: 高-02 :mod 可能 :mod 要.
   - 会 marking the future is not a node.

14. Use :polarity - for 不/未/没/无/并未/非.

15. Pronouns.
   - Usual form: (person :refer-person 3rd :refer-number singular|plural).
   - Pronoun-as-concept is also seen: (他 ...), (它 :refer-number singular), (我们 :refer-person 1st :refer-number plural), (其 ...), (自己 ...).
   - 这/此 used as a pronoun → (这 :refer-number singular).
   - A plural group noun gets :refer-number plural, e.g. 评审们 → (评审 :refer-number plural).

16. 有.
   - Existential 有 meaning "some" (有 学校 强制…) → (学校 :quant 有).
   - Possession or existence → have-91 or exist-91.
   - 有 [budget] 和 [time] 完成 作品 → (have-91 :ARG0 设计师 :ARG1 (and :op1 预算 :op2 时间) :purpose 完成-01). Add (identity-91 :ARG1 预算 :ARG2 monetary-quantity) and (identity-91 :ARG1 时间 :ARG2 temporal-quantity).

17. Placeholders.
   - implicit-argument / implicit-predicate fill a missing argument or predicate.
   - 两人 一队 → (implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1)).
   - Sentence-initial 比如/如 → (implicit-argument :example X) or have-example-91.

== C. Named entities ==

18. Types seen in the gold:
   - individual-person: named people.
   - city: 香港, 深圳, 广州, 纽约.
   - province (广东), state (若开 邦, 钦邦), country, city-district, park, building, station.
   - work-of-art (自由 神像).
   - show: TV series and episodes. Do not use broadcast-program.
   - book, newspaper, magazine, publication.
   - company: 苹果, Meta, BBC One, 港铁, IGN.
   - product: Apple Vision Pro, Quest Pro, Mac 电脑, M2 处理器.
   - international-organization: 联合国 (UN), UNOCHA.
   - government-organization, organization (also teams such as 梦之队 and 保持真我队).
   - military: armed groups and armies, e.g. 缅军, 钦兰 国防军, 反 军政府 武装.
   - war: named wars and operations, e.g. 缅甸 内战, 1027 行动 → (war :name (name :op1 "1027" :op2 "行动")).
   - ethnic-group (戴 立克), natural-disaster, test, festival, language, planet.

19. Name ops copy the tokens one by one, INCLUDING the head noun and the middle dot ·.
   - Mac 电脑 → :op1 "Mac" :op2 "电脑". M2 处理器 → :op1 "M2" :op2 "处理器".
   - 美丽 佳人 杂志 → :op1 "美丽" :op2 "佳人" :op3 "杂志".
   - 民族 团结 政府 → (government-organization :name "民族" "团结" "政府").
   - 海蒂·克隆 stays one op when it is one token.
   - Title brackets 《 》 are NOT included.
   - Parenthesised abbreviations: the gold once included them, e.g. 联合国 人道 事务 协调 厅 （ UNOCHA ） → ops 1-5, then :op6 "（" :op7 "UNOCHA" :op8 "）". It also wrote 联合国 （ UN ） as :op1 "联合国" :op2 "UN". Include the abbreviation as an op, not as a separate entity.

20. City government offices are often plain concepts with :place: 广州 教育局 → (教育局 :place (city :name ...)).

21. Roles and apposition.
   - Roles: (have-org-role-91 :ARG1 person :ARG2 org :ARG3 role). Example: 国家 行政 委员会 主席 敏昂莱 → ARG2 (organization :name ...), ARG3 主席.
   - Appositions use identity-91.
     - 神秘 女子 克拉拉 → identity-91 :ARG1 person :ARG2 noun.
     - 增强 现实 装置 "Apple Vision Pro" → (identity-91 :ARG1 装置 :ARG2 product).

== D. Relations and constructions (recorded gold choices) ==

22. Pick a peripheral role instead of a blanket :mod.
   :degree
   - 非常, 很, 十分, 极为, 一点, 最, 得多.
   :extent
   - 广泛, 壮观, 首要, 严.
   :manner
   - 大肆, 逐步, 普遍, 统一, 稳定 (控制 :manner 稳定).
   :era
   - 古代, 清代.
   :place
   - Locations, and the area a noun belongs to: 气温 :place city; 材料 :place 挑战.
   :timezone
   - 美国 西岸 时间 的 活动 → (活动 :timezone 西岸), with 美国 :part 西岸.
   :quant / :unit
   - 部分, 各, 许多, 一些, 所有.
   - Classifiers become :unit: 位, 名, 个, 款, 部, 面, 套.
   - 第一 批 学生 → 学生 :unit 批 :ord 第一.
   :temporal
   - Time nodes: 今年, 目前, 事先, 下半年, 当日.
   - 截至 X → (截至 :op1 date-entity).
   - 到 2022 年 → (到 :op1 date-entity).
   - 随着 X → (随着 :op1 X).
   :example
   - X 等 科技 巨擎 → (巨擎 :mod 科技 :example (and ...)).
   Others
   - :purpose, :instrument, :material, :beneficiary, :affectee (designing FOR someone), :content, :condition.

23. Possession: the OWNER is the head, with :possessor pointing to the possessed thing.
   - 女子 的 自由 → (女子 :possessor 自由).
   - 苹果 的 股价 → (company :possessor 股价).
   - 钦邦 的 国防军 → (钦邦 :possessor military).
   - 该 邦 的 大部分 地区 → (该邦 :possessor 地区).
   - Never use :poss.
   - :part is mostly whole :part part: 每队 :part 设计师, 美国 :part 西岸, organization :part 队员, 杂志 :part 内页.

24. Numbers.
   - General numbers are Arabic numerals with the multiplier applied: 一 → 1, 两 → 2, 3,499 → 3499.
   - Counts of people as event arguments (recent gold) keep the Chinese number token as a concept inside have-quant-91:
     - 1760 万 人 → (have-quant-91 :ARG2 1760万 :unit 人);
     - 4万多 人 → (have-quant-91 :ARG2 4万多 :unit 人);
     - 数万 人 → (have-quant-91 :ARG2 数万 :unit 人).
   - Vague amounts are concepts: 数千, 一系列, 大部分.
   - 至少 N → :mod 至少.
   - 超过 N → (N :mod 超过). 超过 can also be 超过-01.
   - 不到 40 % → (不到-01 :ARG0 percentage-entity).
   - Never invent more-than / less-than.

25. Prices and values.
   - 定价 N 美元 / 价格 为 N → (have-value-91 :ARG1 item :ARG2 monetary-quantity).
   - 概率 在 千分之二 → have-value-91.
   - Ranges → range-entity or range-91.
   - 得分 85 分 → score-entity.

26. Times.
   - Clock times → date-entity :time 23h44m.
   - Relative time words stay as concepts. NEVER compute absolute dates for them. 明年 初 → (初 :op1 明年), not :year 2027.
   - X 后 → (后 :op1 X).
   - N 小时 后 → (后 :op1 temporal-quantity).
   - 较 前一日 → :temporal 较前一日.

27. Copulas and comparison.
   - 是/为 → identity-91.
   - 最 → have-degree-91; comparative → have-degree-92.
   - 是否 → truth-value.

28. Connectives.
   - Clause coordination → and.
   - Narrative sequence (于是, 然后, 并, 结果, X 后 继续 Y) → consecutive. Use it often in story or report texts.
   - 因为/所以/故 → have-cause-91; 即 / 原来 → have-reason-91; 因 X 而 Y → (Y :cause X).
   - 导致: (导致-01 :ARG1 cause :ARG2 result). Note ARG1 and ARG2, not ARG0 and ARG1.
   - 尽管 / 虽然 (concession) → (have-concession-91 :ARG1 main :ARG2 conceded).
   - 但/然而 → but-91.
   - 大片 但 人口 稀少 的 领土 → (领土 :mod (but-91 :op1 大片 :op2 稀少-01)).
   - 而/就/则 contrast between clauses → contrast-91 (or and-contrast).
   - 或 → or.
   - 包括 / 等 lists → have-example-91 :ARG1 whole :ARG2 (and ...). Also seen: include-91.
   - 除了…外 → subtract-91; 除开…外 → (除开-01 :ARG1 X) as :condition.
   - 透过 X → (透过 :ARG1 X) attached by :manner.
   - 透过 点出 X 并 选出 Y → (点出-01 :purpose 选出-01).

29. Frame-taking verbs.
   - 以 X 为 灵感 设计 → (为-02 :ARG0 X :ARG1 灵感 :purpose 设计-01).
   - 以 X 作为 材料 设计 → (作为-01 :ARG1 X :ARG2 材料 :purpose 设计-01).
   - Put both under 须-01 when 须 is present.
   - Carrier verbs make the device ARG1:
     - (搭载-01 :ARG1 显示器 :ARG2 parts);
     - (配有-01 :ARG1 头盔 :ARG2 product);
     - passive 可 控制 → (控制-01 :ARG1 头盔).
   - 下跌 / 跌: (下跌-01 :ARG1 股价).
   - 面对 X → :condition 面对-01.
   - 形容 X 是 Y → 形容-01 :ARG1 X :ARG2 Y.
   - Reported content goes under ARG1 of the speech verb.

30. Relative clauses (X 的 Y) become :ARGn-of on Y. Bare noun modifiers become :mod.

== E. Aspect ==

31. Choose aspect as follows.
   - performance: completed single events, AND single events that are planned, required, future or modalized. Examples: 设计, 完成, 获得, 上市, 争取, 选出 in rule or plan descriptions.
     - Do NOT mark these as process. Overusing process was a major error.
   - state: copulas, possession, have-91, identity-91, adjectives, wearing, devices that can be controlled, 有别, 须-01, 指-02 (claims), mental states.
   - habitual: customs, policies and recurring practices.
   - activity: ongoing events (继续, 正在, 内战 ongoing).
   - process: rare. Use it only for a gradual change explicitly described as unfolding.

== F. Document block ==

32. Direction: (A :rel B) places B relative to A.
   - (document-creation-time :before E) means E is past.

33. Temporal.
   - Anchor each sentence's main event to the document creation time:
     - :before for past events;
     - :overlap for states that still hold;
     - :after for future events.
   - Use present-reference :overlap or :contained for generic and product-spec statements (what a device has or can do).
   - Link EVERY other event of the sentence to the main event, with the main event first: (main :overlap E), (main :after E) or (main :before E). The gold has many within-sentence :overlap links.
   - Order sequential events: (袭击-01 :after 驱逐-01); (政变-01 :after 镇压-01).
   - Use :depends-on for reported or modalized content.
   - Include only events and time nodes. Never link a connective (and) or a name node.
   - Never use (past-reference :contained X).

34. Modal.
   - Write (root :modal author) once. Then link EVERY event directly to author.
   - full-affirmative is the default, including requirements, rules and plans stated as fact in show or competition descriptions. Do not mark those partial.
   - full-negative for negated events.
   - neutral-affirmative for 可能 ("may be higher").
   - partial-affirmative for 可 / 能够 ability or possibility (可 减少).
   - Never write an aspect value as a modal value.

35. Coreference.
   - Use a star pattern: (first-mention :same-entity later-mention).
   - Only link nodes that exist. Never link name nodes.
   - Cover the main recurring entities: companies, countries, armies, the show or season (本季 mentions corefer with the show), and pronouns or 该国 / 该邦 to their antecedent.
   - Use :same-event for repeated events and :subset-of for parts (自己 → its group).
   - Keep it short. It must never cost completion.
