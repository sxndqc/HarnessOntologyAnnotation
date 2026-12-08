- The document is a Wikipedia-style Chinese article about a video game, with a plot summary and gameplay section. The gold keeps graphs close to the surface words. It does not add wrappers or reinterpret. It still annotates every event and abstract node.

**Names and entities**
- Named people are `individual-person :name`, not plain `person`. This includes the speaker, victims and attackers. Use plain `person :refer-person 3rd :refer-number plural` only for unnamed 他们.
- Use the name tokens as segmented in the text (e.g. "日冲龙平" is one op there, "日冲 龙平" is two). Follow each sentence's own tokenization and do not merge or split. Drop 「」 from names. Keep 《》 only for the title in sentence 1. Do not use "金田一一" for 金田一 unless it is written that way. Title words like 镇长 and 巡警 can sit inside the name op ("三井" "镇长", "熊田" "巡警").
- Product and platform: the game title is `game :name`. The platform (任天堂 DS, NDS) is `:medium (product :name ...)` on the game. It is not `:mod`.
- Group nouns: 一行人 is the node, with `:ARG2-of include-91 :ARG1 (and members… 等)`. The same pattern covers "X 等人" (`人 :ARG2-of include-91 :ARG1 (and X 等)`) and "其中包括" with 事件 (`事件 :ARG2-of include-91 :ARG1 first :ARG2 second :ARG3 third :ARG4 等`). Use plain `包括-01` for object-list sentences such as 小游戏 and keep `包含-01` as is.
- Kin and role: use `individual-person :ARG1-of have-rel-role-91 :ARG2 other :ARG3 女儿`. The role noun is the `:ARG3` value, not the node. For occupations or titles use `:ARG1-of identity-91 :ARG2 title`. "掌权者" is `者 :ARG0-of 掌权-01 :aspect state :place island`.
- 个/名/种/款/套/具 are `:unit`, and the number goes on the counted noun as `:quant`. The unit is not a node that carries the quant.
- Descriptive modifiers that are verbs or properties are events with `:ARG0-of` or `:ARG1-of`: `事件 :ARG0-of 奇怪-01`, `矿坑 :ARG1-of 废弃-01`, `ARG0-of 可疑-01`, `真实-01`, `不错-01`, `特殊-01`, `特别-01`. Give them `:aspect state`. A bare property is `:mod`. Do not make `have-mod-91` for 销量不错. Write `不错-01 :ARG0 销量`.
- The 真凶 apposition ("真凶 滨田凉子") is `真凶 :ARG1-of identity-91 :ARG2 individual-person`. The person is not the head with `:mod 真凶`. Use `identity-91 :ARG1 真凶 :ARG2 name-person` for "发现真凶是X".
- A topic or "type of" noun, such as "足球游戏", "柯南结局" or "定时炸弹拆除游戏", is `游戏 :topic 足球` or `结局 :topic person`. It is not `:mod`. A verbal topic is an event, e.g. `:topic 拆除-01 :ARG1 炸弹 :aspect process`. A game's "of this" is `:mod 此`.
- Elements of parts and wholes: 资料馆 is `馆 :topic 资料`, 海上餐厅 is `餐厅 :place 海上`, 海滩上 is `上 :op1 海滩`, 岛上 is `上`, and 夕闇岛 is `island :name`. 小游戏 is `游戏 :mod 小`. 关键词 is `词 :mod 关键`. Prefer splitting compound nouns into head and modifier like the gold does. Use `:part` for the whole-to-part relation, not `:part-of`.
- A named title-like thing with 世: 另一个夕闇岛 is an `event` or `island` name. Keep the name ops without 「」.
- "N 年前" is `前 :op1 (temporal-quantity :quant N :unit 年)`. The gold keeps it. For "N 周年", use `周年 :age 50`. Money: `monetary-quantity :value N :unit 円`. 含税 is `:ARG2-of include-91 :ARG1 税`. Digit rule: copy numbers exactly from the text.
- "逾 N" is `逾-01 :ARG1 noun-with-quant` and does not use more-than.
- 最高 or 最 is `have-degree-91 :ARG2 高 :ARG3 最`. "销量第六高" is `have-degree-91 :ARG2 高 :ARG3 ordinal-entity :value 6` on 销量, with the game linked by `mod-of`.

**Predicates and roles**
- Sense numbers are guesses. Check these: 作为-02 (with ARG2 章节), 协助-02, 破解/解破-01, 带到-01, 掳走-01, 破案-01, 指使-01, 救出-01, 困-01, 杀掉-01, 通过-02, 进行-04 and 发展-05 (for "以…形式进行/发展"), 组织-02, 下跌-02, 下降-02, 抢-04, 结合-02, 所在-01, 捡回-01, 通信-00, 扣减-00, 得分-00. In general, prefer `-01` over my `-00` for ordinary verbs. When a transfer verb is unclear, still use `-01`.
- 神隐 is `神隐-00 :ARG0` (not ARG1) and 被 is ignored. A passive's patient such as 被杀 or 被带走 is `:ARG1`. A cause or reason for an event uses `:reason`.
- 所在/位于: `所在-01 :ARG1 place :ARG0 entity`. For locative clauses (岛屿 being at a place) use `have-location-91 :ARG1 theme :ARG2 location`. Write `:ARG1 theme`, not `:ARG0`.
- 有 with a count ("游戏有两个结局", "事件有两个犯人") is `exist-91 :ARG1 whole :ARG2 thing`, not `have-91`.
- "X 是 Y" with a clause such as "此游戏是…游戏" is `identity-91 :ARG1 :ARG2`. Use it for 分别是 lists too, with `:mod 分别-01`.
- 声称 and 表明 give `:ARG0 speaker :ARG1 (identity-91 ...)`, with no `:quote` inside the sentence graph. Gold gives 声称 `:aspect state` and 表明 `:aspect state`.
- 但/可是/但是 at the start of a sentence is `but-91 :ARG1 (clause)`. It is not ARG2. Inside a sentence, the first clause is `:ARG1` and the second is `:ARG2`, with no wrapping `and`. Exception: 可是 with 包围 in sentence 28 uses `:ARG2`. If in doubt, use `:ARG1` for the sole clause. Do not wrap in `and`.
- 之后/随后 chains of two events usually give `consecutive`. A "while / after the other" 后 is `:temporal 后 :op1 event`. Use `consecutive` for `发现` plus `声称`, and for "困 and 救出". Parallel "合作 / 发现 / 是" is `and`. Gold uses `and` for 36 and 42.
- A purposive or concessive subclause hangs as `:purpose`. 因此 or 因 for a pronoun reason is `:reason (thing :refer-person 3rd :refer-number singular)`, not `此`. 因 + noun is `:reason event`. "X 以…的方式" is `:manner 方式 :ARG1-of identity-91 :ARG2 event`.
- "以…形式" manner: `:manner (形式 :ARG1-of identity-91 :ARG2 X)`. The cause-effect 因此 sentence, such as sentence 50, is `have-reason-91 :ARG1 effect :ARG2 cause`.
- Manner of a modal 需要 or "能 让玩家…": `让-02 :ARG0 指令 :ARG1 玩家 :ARG2 event`. If there are two complements, put an `and` under `:ARG2`. Ability 能 does not add anything. 玩家 is an unnamed `玩家` and is shared as a re-entrancy.
- 需要-02 `:ARG0 玩家 :ARG1 or :ARG2 event` is taken by gold with `:ARG0 :ARG1/ARG2 event` and with `:temporal` for 在X中 ("在组织概念图中"). `:topic` for 对峙中. Keep the event of 在…中 as `:temporal` or `:topic` event.
- Commands (指令) get `:purpose event :aspect process`, e.g. 「对话」指令 is `指令 :purpose 对话-01`.
- Adverbs: 接连 is `:mod 接连` (or `接连-01 :manner`). 均 is `:quant` or `:mod`. 却, 则, 还, 亦 and 都 are `:mod`. 最终/最后/随即/之后 are `:temporal`. 其实 is `:mod`. 幸好 is `:mod`. 成功 is `ARG0-of 成功-01` or `:mod`.
- 的 possessive "游戏的销量" is `销量 :mod 游戏`. "story 主线" is `主线 :part 故事 :part 游戏` with the whole as `:part`.
- Elided or dropped arguments use `implicit-predicate`, `implicit-argument`, or `thing :refer-person 3rd :refer-number singular`.
- For "解决 阶段", the stage is `阶段 :temporal-of 解决-01 :aspect process`.

**Aspect and modality**
- Gold marks nearly every event with `:aspect`. 来到 is `state` in the plot summary when it is the main verb, but `performance` when embedded. `identity-91` is `state`. Plan or ability complements (协助, 寻找, 让, 沟通, 获取) are `performance`. Command nominals (对话, 移动, 调查, 检查, 拆除, 解除) are `process`. 发现/杀/击败/带走 are `performance`. 调查 and 进行 as nominal modifiers are `process`.
- Mod: 发现 at sentence 31 揭露-01 is `state` in gold. Do not over-think; keep `performance` for plain actions.
- Do not add `:quote` in the sentence graph. In the 宣布 and 表示 sentence the content is under the report event. Gold nests under `and`.

**Document level**
- Gold repeats `(root :modal author)` per sentence, then `(author :full-affirmative event)` for every event, including nested modifier events and states. Unspecified links: `(modal-event :unspecified complement)` for 决定, 需要, 让, 协助, and also `(participant :full-affirmative modal-event)`. In 能 sentences, `(author :neutral-affirmative command)` for the modal.
- Temporal: gold chains overlap, before and after for sub-events, and uses `document-creation-time :before` for dates in the past and `:overlap` for generic gameplay statements (present tense).
- Coref: gold links the same game across sentences with `:same-entity`, each person to their earlier mention, and the same event (惨剧) with `:same-event`. Use `:subset-of` for a group member (他们 to 柯南). Don't link name nodes; link the person nodes. Avoid linking the wrong people. Cross-sentence links need the right variable (e.g. 柯南 in s2, s3, s7).
