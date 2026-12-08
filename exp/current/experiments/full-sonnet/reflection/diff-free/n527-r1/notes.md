- Chinese Wikipedia-style article about a video game, with a fictional detective-story plot summary and gameplay description. Earlier tuning used a tabloid, a Doctor Who article, a Manchester-bombing article and this one. Keep close to the surface words. Don't invent wrapper events. Follow the gold's habits below.

**Roles**
- Use PropBank-style numbered roles for Chinese verbs, not `:actor`, `:undergoer`, `:theme`, `:recipient` or `:experiencer`. The agent or experiencer is `:ARG0`, the patient or object is `:ARG1`, and `:ARG2` and up are further arguments. Intransitive subjects (逃走, 死, 神隐, 失忆) are `:ARG0`.
- Use `:ARG0-of` or `:ARG1-of` for relative-clause and modifier predicates. Examples: `游戏 :ARG1-of (开发-01 ..)`, `事物 :ARG0-of (可疑-01)`, `事件 :ARG0-of (奇怪-01 :aspect state)`, `销量 :ARG0 ..` under 不错-01, and `真实-01`.
- A property or state word as a modifier is a state event with `:ARG0-of`. Examples: 可疑, 不同, 特别, 废弃, 奇怪, 真实.
- Use these relations:
  - Place is `:place`.
  - Time is `:temporal`, including 最终, 最后, 随即 and 之后 (bare adverbs as `:temporal` rather than `:mod`).
  - `:reason` is the motive. `来到 :reason 邀请-01` replaces `have-reason-91` when the cause hangs off the event. 因此 is `:reason (thing :refer-person 3rd :refer-number singular)`.
  - Manner is `:manner`.
  - `:medium` is for a platform: `游戏 :medium (product 任天堂 DS)`.
  - Topic is `:topic`. Use it for 柯南结局 (`结局 :topic person`), 足球游戏 (`游戏 :topic 足球`), 知道 `:topic 结局` and `馆 :topic 数据`. Do not use `:mod` or `:part-of` for these.
  - `:part` is for 章节 of 游戏.
  - Pronoun-plus-quantity is `:quant` (均 on 炸毁, 不少).
- Do not use `:possessor` for kin. Use `:possessor` for 公馆, 证词, 价格, 名称 and 销量 only when the gold does.
- When a verb takes a classifier (一个, 一款, 一名, 一具, 套, 个, 种), write `:quant 1 :unit 个`. Write 24470 套 as `游戏 :quant 24470 :unit 套`, not `套 :quant .. :mod 游戏`. Digits are copied exactly (73929 vs the gold's 73939 is a typo). 逾 80000 is `逾-01 :ARG1 游戏 :quant 80000`.
- Scalar adjectives are modifiers. 第六高的销量 is `销量 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 ordinal-entity)`.
- A superlative 最高 is `者 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最)`.
- Verb frames the gold uses with a sense number other than 01:
  - 作为-02: `ARG0 / ARG1 role / ARG2 章节`
  - 协助-02
  - 让-02 (`ARG0 指令, ARG1 玩家, ARG2 action`)
  - 需要-02 (`ARG0 玩家`, `ARG1` or `ARG2` the action)
  - 进行-04 (`ARG0` thing, `:manner 形式`)
  - 发展-05
  - 抢-04
  - 通过-02
  - 下降-02
  - 结合-02
  - Use `-00` for 神隐, 通信, 失忆, 扣减 and 得分.

**Structure**
- A sentence-initial `但是/可是/但` clause is `but-91 :ARG1 <that clause>`, not `:ARG2`, when there is no prior clause in the sentence. For `X，但 Y`, put X in `:ARG1` and Y in `:ARG2`.
- Use `consecutive` for sequential events, e.g. 杀 then 声称, 发现 then 声称, 困 then 救出, and the chain 找到, 杀掉, 抢, 更改 in sentence 48. Use `and` for simultaneous or listed events and for 并列 parts.
- Sentence 1 is 是: `identity-91 :ARG1 game(name) :ARG2 游戏 :ARG1-of 开发-01 :ARG1-of 发布-01 :medium product`. Do not wrap it in `and`. Put the 发布 clause under the noun as `:ARG1-of`.
- Use `identity-91` for 是 and for appositions, with `:aspect state`.
- Titles and organizational roles in the gold are:
  - `individual-person :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :place island)))`.
  - 领袖, 矿工 and 镇长 are `identity-91 :ARG2 领袖 :mod 矿工`, or merged into the name op ("三井" "镇长"). Do not use `have-org-role-91` here. Earlier notes said otherwise, and the gold contradicted them.
- Kin is `have-rel-role-91 :ARG1 person :ARG2 other :ARG3 女儿/儿子/姊姊/同学`. For 母亲 it is `identity-91 :ARG2 (母亲 :ARG3-of (have-rel-role-91 :ARG2 ..))`. Don't add `:aspect state` there when the gold doesn't, but it is harmless.
- Use `include-91` for 等 and 其中包括 lists. `一行人 :ARG2-of (include-91 :ARG1 (and .. :op5 等))` and `人 :ARG2-of (include-91 :ARG1 (and person 等))` for 日冲龙平等人. Use `事件 :ARG2-of (include-91 :ARG1 .. :ARG2 .. :ARG3 .. :ARG4 等)`. This overrides my old "don't use include-91" note when the source has 等 or 其中包括 inside a noun phrase. Do not use `:mod 等`.
- 包括 as an actual verb in 小游戏 `:ARG0-of (包括-01 :ARG1 (and ..) :aspect state)` is fine. For 包含, use `包含-01 :ARG0 :ARG1`.
- Use `exist-91` for 有 meaning "there is": `exist-91 :ARG1 游戏 :ARG2 结局` for 此游戏有两个结局, and `发现 :ARG1 (exist-91 :ARG1 事件 :ARG2 犯人)`. Use `have-location-91` rather than `have-place-91` (e.g. 看似).
- `他们` is `person :refer-person 3rd :refer-number plural`. Coordinate subjects are `and` of persons. 二人 is `人 :quant 2`. For `X 与 Y 连手 破案`, put `破案-01 :ARG0 (and 他们 Y) :manner 连手`. Do not make 连手 a separate event.
- Complex noun phrases with a verb usually keep their event: 失忆-00 `:reason 目睹-01`, 抄袭者 is `者 :ARG0-of 抄袭-01`, and 真凶 袭击 is `真凶 :mod (袭击-01 ..)`.
- Time clauses use `:temporal` with the event directly under it (`:temporal 说出-01`, `:temporal 破解-01`, `:temporal 调查-01`, `:temporal 逃走-01`). Do not wrap in a 时 or 同时 node. 后 and 前 do take `:op1`, and 内 and 上 take `:op1`. 25年前 is `前 :op1 temporal-quantity`.
- 并 and 而 connectives are not written as nodes beyond `and`/`consecutive`.
- Reported speech (声称, 表示, 宣布) takes `:ARG1 (identity-91 ..)`. Don't add `:quote` inside. Sentences with 声称 have `:mod 都` and gold aspect `state` or `performance`, so don't worry.
- 就是, 是 and 即 give `identity-91`. 即 as an appositive is `ARG0-of (即-02 :ARG2 ..)`.
- Gameplay description: 即 definitions are `identity-91 :ARG1 (游戏/调查 :topic/:instrument ..) :ARG2 event`. 若 gives `have-condition-91`. 因此/所以 gives `have-reason-91 :ARG1 effect :ARG2 cause`. 能/可以 modals take the complement as `:ARG2` of 让 and don't add a node.
- Use `implicit-predicate` and `implicit-argument` for gaps (e.g. 证词's owner, 自辩's owner, `对峙 :ARG0 (and implicit-argument 犯人)`).
- Money: `monetary-quantity :value 5040 :unit 円`, with `:ARG2-of (include-91 :ARG1 税)` for 含税.
- Dates: 2008年11月28日 is a `date-entity` under `:temporal`. A week "in 2009 Feb" is `星期 :ord .. :temporal date-entity`. 截至 `:op1 date-entity` is a `:temporal` event.

**Names and types**
- Use `individual-person` for named people. Use `person` only for unnamed or pronoun referents. Names are split by space as tokenized. 柯南 is `individual-person`, and 金田一一 is written as "金田一" in the gold. Compounds like 日冲龙平 written as one token stay one op.
- Titles in angle brackets 《 》 become ops: the first and last ops are `"《"` and `"》"`. The name of a game is `game`. Magazines are `magazine`, companies are `company`, platforms are `product`, and a place is `island`/`country`.
- 另一个夕闇岛 as a name in a list can be typed `event` (a name used as an event) or `island`. Don't use `:mod 另一个` on a separate island.

**Aspect**
- Every event gets `:aspect`. Gold values:
  - 来到 is `state` or `performance`.
  - 调查 nominal events are `process`.
  - 合作-01 is `state`.
  - 需要-02, 包含, 分为, 让-02, identity and 声称 are `state`.
  - Nouns as purposes (指令 `:purpose 对话-01`) are `process`.
- Put `:aspect` on nominal events too.

**Document level**
- Temporal: link events within each sentence with `:overlap` (state or containment) or `:before`/`:after` for sequence, and between sentences. Use `(document-creation-time :before X)` for the first event of a narrative sentence, and `:overlap` for present-tense generic game description. Date-entities are `:before` DCT and `:overlap` their event. `:contained` relates time clauses and events: `(寻找 :contained 杀)`.
- Modal: write `(root :modal author)` before each sentence. Give `(author :full-affirmative X)` for each event. Complements of 决定, 让 and 需要 get `(agent :full-affirmative modal-event)` and `(modal-event :unspecified complement)`, plus `(author :neutral-affirmative <modal event's argument>)`. Don't give `neutral-affirmative` to purpose or complement events directly under author.
- Coref: link all mentions of the same person, island and 游戏 chain-wise. Plurals are `:subset-of`. Use `:same-event` for 惨剧 and 神隐. Don't link `name` nodes.
