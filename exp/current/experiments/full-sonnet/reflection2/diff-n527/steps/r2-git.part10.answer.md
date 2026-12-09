## Errors
- 事发 was written as 发生-01, or as `(时 :op1 发生-01)`, in s4, s27, s37, s45, s53 and s56 of both runs. Gold uses 事发-01 (PropBank has it), with no 时 node when it is the time: `:temporal (事发-01)` and `(后 :op1 (事发-01))`.
- When a background clause comes before the main event (演唱会 临近 尾声 ，… 发生爆炸, s2 and s3), both runs joined the two clauses with `and`. Gold puts the background clause as `:temporal` on the main event.
- Relative day words were wrong. Run 2 wrote `:weekday (第二天)`/`:weekday (翌日)`, and both runs put 当晚 outside the date-entity. Gold puts them in `:day` when there is a clock time (`:day (当晚) :time h22m33`; 傍晚 1 点 32 分 → `:day (第二天) :time (h13m32)`). With only a part of the day, gold writes `(第二天 :temporal (早上))`.
- 在 事件/演唱会 中 again became `(中 :op1 …)` in both runs. The existing note covers this, but the runs did not apply it to 事件 and 演唱会.
- For "宣布 X 为 Y" and "确认 X 是 Y", both runs put identity-91 inside the verb's argument. Gold uses the verb's own ARG1 and ARG2 (s5, s35).
- 女王 and 首相: both runs used identity-91 for 女王. Gold uses have-org-role-91. The government ministry in 法国 内政 部长 was a named government-organization; 法国 电视台 was `(电视台 :place country)`, not a company.
- Event nouns were kept bare: 同情, 庇护, 慰问, 行动, 计划, 追思, 声明, 非议, 自杀, 默哀. Gold makes each of these an event with the right sense.
- Gold wrote -00 for 走散, 走失, 掀翻 and 穿透 although PropBank has -01 for them. It wrote 被捕-01 (the person arrested as ARG0), 写道-01 (ARG2 the medium, e.g. 推特) and 拍到-01 (ARG2 the person in the picture). The runs wrote 逮捕/捕-01, 写-01 and 拍-01.
- s59: 超过 was written as 逾-01 again, although the notes already cover it. Gold has `(超过-01 :ARG0 资金 :ARG1 (monetary-quantity …))`.
- "A 和 B 于 D1 和 D2 分别 被 V": both runs wrote one event with `and` dates. Gold writes two events, each with its own date.
- 怀疑 (suspected of): run 2 put partial-affirmative on 怀疑 itself. Gold has 怀疑-01 full-affirmative and its content events neutral-affirmative.
- 他 的 妻儿 became `(妻儿 :possessor X)`. Gold uses `(person :refer-number plural :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 (妻儿)))`.
- 多国 was kept as one node. Gold splits it: `(国 :quant (多))`.
- Run 2 chained the main events of successive news sentences with `:after`. Gold anchors each news sentence to document-creation-time instead.

## Edits
```json
[
{"op":"add","new":"- 事发 (the incident happens) → `事发-01` (ARG0 implicit-argument), never 发生-01 and never a 时 node: 事发 时 → `:temporal (事发-01 :ARG0 (implicit-argument))`; 事发 后 → `:temporal (后 :op1 (事发-01))` (gold doc 17 s4, s27, s37, s45).","why":"Both runs wrote 发生-01 / (时 :op1 发生-01) for 事发 in six sentences"},
{"op":"add","new":"- A background clause that sets the time of the main event (演唱会 临近 尾声 ， … 发生爆炸) → `(爆炸-01 :temporal (临近-01 …))`, not `and` of the two clauses (gold doc 17 s2, s3).","why":"Both runs joined the background clause and the main event with and"},
{"op":"add","new":"- Relative days: with a clock time they go into the date-entity as `:day`: 当晚 22 点 33 分 → `(date-entity :day (当晚) :time (h22m33))`; 第二天 傍晚 1 点 32 分 → `(date-entity :day (第二天) :time (h13m32))`. With only a part of the day → `(第二天 :temporal (早上))`. Never `:weekday (第二天/翌日)`.","why":"Run 2 wrote :weekday 第二天; both put 当晚 outside the date-entity"},
{"op":"modify","old":"- 在 + event or meeting + 上/中 (在 活动 上, 在 开发商 大会 上) → `:place (活动)` directly, with no 上 node. Keep `(上 :op1 X)` for physical places.","new":"- 在 + event or meeting + 上/中 (在 活动 上, 在 开发商 大会 上, 在 事件 中, 在 演唱会 中) → `:place (活动)` directly, with no 上/中 node. Keep `(上 :op1 X)` for physical places.","why":"Both runs again wrote (中 :op1 事件/演唱会) in doc 17"},
{"op":"add","new":"- 宣布 X 为 Y / 确认 X 是 Y / 认定 X 为 Y → the verb's own roles, with no identity-91: `(宣布-01 :ARG1 事件 :ARG2 (袭击 :mod (恐怖)))`; `(确认-02 :ARG1 物品 :ARG2 (衣物 …))`.","why":"Both runs nested identity-91 under 宣布 and 确认 in doc 17 s5 and s35"},
{"op":"add","new":"- 女王, 首相, 大臣 and 部长 are office titles: have-org-role-91, never identity-91. 法国 内政 部长 X → `:ARG1-of (have-org-role-91 :ARG2 (government-organization :name (name \"法国\" \"内政\" \"部\")) :ARG3 (部长))`. A generic 电视台 is not named: 法国 电视台 → `(电视台 :place (country \"法国\"))`.","why":"Runs wrote identity-91 for 女王 and company for 法国 电视台"},
{"op":"add","new":"- More event nouns written as events in gold doc 17: 同情-01 (表达 她 的 同情 → `(同情-01 :ARG0 her)`, 最 深切 → `:manner (深切 :degree intensifier)`), 庇护-01, 慰问-01, 行动-01, 计划-01, 追思-01, 声明-01, 非议-01, 默哀-01, 自杀-01 (自杀 攻击 → `(攻击-01 :manner (自杀-01))`).","why":"Both runs kept these nouns bare"},
{"op":"add","new":"- Senses from gold doc 17: 走散-00, 走失-00, 掀翻-00 and 穿透-00 (write -00 although PropBank offers -01); 被捕 → 被捕-01 with the person arrested as :ARG0; 写道 → 写道-01 (ARG2 the medium: 于 推特 上 写道 → `:ARG2 (cultural-artifact \"推特\")`), not 写-01; 拍 到 → 拍到-01 (ARG2 the person in the picture); 事发 → 事发-01.","why":"Both runs wrote 走散-01, 逮捕/捕-01, 写-01 and 拍-01"},
{"op":"add","new":"- A 和 B 于 D1 和 D2 分别 被 V → two V events joined by `and`, each with its own date-entity, with no `:mod (分别)` (gold doc 17 s24).","why":"Both runs wrote one event with and-dates"},
{"op":"add","new":"- 怀疑 (X is suspected of V-ing) and 疑似: 怀疑-01 is full-affirmative, and the suspected events are `(author :neutral-affirmative …)`.","why":"Run 2 put partial-affirmative on 怀疑 itself; gold has its content events neutral-affirmative"},
{"op":"add","new":"- 他 的 妻儿 / 父母 as relatives of a named person → `(person :refer-number plural :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 (妻儿)))`. 多国 X → `(X :mod (国 :quant (多)))`. 超过 with an amount → `(超过-01 :ARG0 thing :ARG1 (monetary-quantity …))`, never 逾-01.","why":"Runs wrote 妻儿 :possessor, kept 多国 as one node, and wrote 逾-01"},
{"op":"add","new":"- In news reports of one incident (gold doc 17), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.","why":"Run 2 chained 50 news sentences, which the gold does not do"}
]
```