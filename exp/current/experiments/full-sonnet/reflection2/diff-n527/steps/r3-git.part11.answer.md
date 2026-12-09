## Errors

- **Pronouns with an antecedent in the same sentence.** Both runs wrote a new `person` node for a pronoun whose referent is already in the sentence. Examples: 她 in s4, 他们 in s32, 他 in s39 and s45, 自己 in s12. The gold reused the antecedent's variable in each case. For 他 in s27, the gold wrote `individual-person` 金田一 instead of `person`. This happened in about 7 sentences in both runs.
- **他们 因此 来到/回到 X ，与 Y 连手 破案 (s36, s42).** The gold used `and`. Both runs used `consecutive` here.
- **Ongoing events in the background.** The gold gave `activity` to events in 时/期间/同时/为了 clauses and to an investigation someone is in the middle of: 寻找 in s5, 破解 in s14, 调查 in s17, s18 and s23, 逃走 时 in s26. The runs wrote process or performance.
- **要 说出 (about to tell) in s37 and s43.** The gold has `process`; both runs wrote performance. **表明 in s33** is `state` in the gold, like 揭露; both runs wrote performance.
- **所在地 (s55, s60).** The gold wrote `(地 :ARG1-of (所在-01 :ARG0 X))`. The runs kept 所在地 whole with a `:possessor`. In s60 the gold split 不同 的 人和物 into `(and (人 :ARG0-of 不同-01) (物 …))`.
- **Game-mode nouns (俯视图 调查, 3D 调查, 笔记 调查; s59–s62).** The gold wrote a bare noun `调查` (no sense) with `:instrument`/`:mod`. It also wrote 三种 形式 的 特殊 调查 as `:manner (形式 :quant 3 :unit 种)` with `:ARG0-of 特殊-01`. The runs wrote 调查-01.
- **Coordination under 让.** In s53 (让 X A ，并 能 B) and s58 (除了 能 让 A 外 ，还 可以 让 B), the gold has one 让-02 whose action is an `and`, with no subtract-91 and no outer `and`. In s58 the ARG0 is 系统, with `:ARG1-of 使用-01` the game.
- **对峙 with 与 犯人 (s64, s66).** The gold's ARG0 is `(and implicit-argument/玩家 犯人)`, not `:companion`. This matches PropBank: ARG0 is the adversaries.
- **Price in s74.** For 其 价格 为 5040 円 （含税）, the gold has an `identity-91` with 价格 as part of the content of 表示. Both runs followed the have-value-91 note, which was taken from a product-launch text.
- **Recorded cases missed by both runs:**
  - 少年 侦探团 → `(团 :part (侦探 :mod 少年))`; run 1 made it an organization name.
  - 目睹 X 而 失忆 → 失忆-00 `:reason` 目睹-01.
  - 更 改为 → 更改-01 `:end-state`.
  - The developer's name includes 游戏 (南梦宫 万代 游戏).
  - 找出 X 为 Y → X `:ARG1-of identity-91`.
- **就 会 in rule sentences (s63, s67).** The gold dropped 就; both runs kept `:mod 就`.
- **Not acted on.** The gold is inconsistent on 却/成功/都/均 and on 即, and it has one-off oddities (金田一一 written as "金田一", 纪念 周年). I made no edits for these.

## Edits

```json
[
{"op":"add","new":"- A pronoun (他/她/他们/自己/其) whose referent is named earlier in the same sentence reuses that node's variable; never write a new `person` node (gold doc 18: 协助 她 → 七濑美雪's variable; 而 他 就是 X → the 久保 哲也 variable; 把 他们 救出 → the 人 of 金田一 等人). When the referent is clear from the previous clause (金田一 侦破 案件 后 ， … 把 他 带到), write the `individual-person` itself (gold s27).","why":"Both runs wrote new person nodes for pronouns that had an antecedent in the same sentence (s4, s12, s27, s32, s39, s45)"},
{"op":"add","new":"- 他们 因此 来到/回到 X ， 与 Y 连手 破案 → `(and :op1 (来到-01 … :reason (thing …)) :op2 (破案-01 …))`, not consecutive (gold doc 18 s36, s42).","why":"Both runs used consecutive where the gold has and"},
{"op":"add","new":"- Aspect in narratives: an event that is in progress as the background of another event (X 时/期间/同时 clauses, 为了 调查, 寻找 X 期间, 逃走 时, a reporter who 调查 a case) → `activity`, not process or performance (gold doc 18 s5, s14, s17, s18, s23, s26). 要 + V (about to V; 要 说出) → `process`. 表明 → `state`, like 揭露.","why":"Both runs gave process/performance to background ongoing events"},
{"op":"add","new":"- 所在地 → `(地 :ARG1-of (所在-01 :ARG0 X))`, never `(所在地 :possessor X)` (gold doc 18 s55, s60). 不同 的 人和物 → `(and :op1 (人 :ARG0-of (s / 不同-01)) :op2 (物 :ARG0-of s))`.","why":"Both runs kept 所在地 whole with possessor"},
{"op":"add","new":"- Names of game modes or investigation types (俯视图 调查, 3D 调查, 笔记 调查) → a bare noun `(调查 :instrument (俯视图))` / `(调查 :mod (3d))`, with no -01 and no aspect, also as ARG1 of a 即 definition. 三种 形式 的 特殊 调查 → `(调查 :manner (形式 :quant 3 :unit (种)) :ARG0-of (特殊-01))` (gold doc 18 s59-s62).","why":"Both runs wrote 调查-01 for mode names"},
{"op":"add","new":"- One enabler and several actions: X 能 让 玩家 A ， 并 能 B → one `(让-02 :ARG0 X :ARG1 玩家 :ARG2 (and :op1 A :op2 B))`. 此 游戏 使用 「Z 系统」 ， 除了 能 让 玩家 A 外 ， 还 可以 让 玩家 B → root `(让-02 :ARG0 (系统 … :ARG1-of (使用-01 :ARG0 game)) :ARG1 (and :op1 B :op2 A))`, with no subtract-91 and no outer `and` (gold doc 18 s53, s58).","why":"Both runs split shared 让 into and/subtract-91 structures"},
{"op":"add","new":"- 与 X 对峙 → `(对峙-01 :ARG0 (and :op1 (implicit-argument) :op2 X))`, where ARG0 is both adversaries and the player is op1 when written. Never use `:companion` (gold doc 18 s64, s66).","why":"Both runs used :companion for the adversary of 对峙"},
{"op":"modify","old":"- Prices: 定价 X 美元 / 价格 为 X on a product → `(product … :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant X :unit (美元))))`, not a separate 定价 clause or identity-91 with 价格. 苹果 推出 装置 X ， 定价 3,499 美元 → one 推出-01 graph.","new":"- Prices in product-launch news: 定价 X 美元 on a product → `(product … :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant X :unit (美元))))`; 苹果 推出 装置 X ， 定价 3,499 美元 → one 推出-01 graph. But a clause 其 价格 为 X （含税） in a game or wiki article → `(identity-91 :ARG1 (价格 :possessor game) :ARG2 (monetary-quantity :value X :unit (円) :ARG2-of (include-91 :ARG1 (税))))`, placed as one more `:opN` inside the content of 表示/宣布 (gold doc 18 s74).","why":"Both runs applied have-value-91 where the gold wrote identity-91 with 价格"},
{"op":"add","new":"- Recorded from gold doc 18: 少年 侦探团 → `(团 :part (侦探 :mod (少年)))`, not a name. 目睹 X 而 失忆 的 女孩 → `(女孩 :ARG0-of (失忆-00 :reason (目睹-01 :ARG0 女孩 … :aspect state)))`. 把 名称 更 改为 X → `(更改-01 :ARG1 名称 :end-state X)`. X 找到 金矿 (a place where something was found) → `(找到-01 :ARG1 金矿 :place X)`. The developer 南梦宫 万代 游戏 → `(company :name (name "南梦宫" "万代" "游戏"))`. 找出 抄袭者 为 Y → `(找出-01 :ARG1 (者 … :ARG1-of (identity-91 :ARG2 Y)))`, whereas 发现/揭露 真凶 为 Y keeps identity-91 as the ARG1.","why":"Both runs missed these recorded constructions"},
{"op":"add","new":"- 就 会 / 就 in rule or condition sentences of game mechanics (当 玩家 … 后 ， 游戏 就 会 进入 …; 其 生命条 就 会 扣减) is dropped, not `:mod (就)` (gold doc 18 s63, s67).","why":"Both runs kept :mod 就 that the gold dropped"}
]
```