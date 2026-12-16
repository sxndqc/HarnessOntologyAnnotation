## Errors

- **Output hygiene (run 1, doc 2): the annotation broke down.** It had placeholder attributes (`:modal-placeholder-none`, `:subset-of-placeholder none`, `(用作-02? )`, `:mod 化妆?`) and pseudo-variables such as `设计师-s7` and `设计师-s10` that were never defined. Variables were used without being defined (`s30ps`, `s31tm`, `s34ps`). It added prose notes between graphs and a closing apology. This cost whole sentences.
- **Nodes without a variable (both runs, both documents).** Root `(and :op1 …`, list members, `(预算 :ARG1-of (identity-91 …))` and similar nodes were written without `sX /`. Each one becomes "None" and loses all its relations. This is the most common error in every run.
- **进行:** the gold uses 进行-04 with ARG0 (所有挑战赛…以队制形式进行) and aspect performance. Both runs wrote 进行-01, ARG1, habitual. The current note says -01.
- **"本季 有 16 位 设计师 争取 头衔":** the gold makes 争取-01 the root, with 本季 as `:temporal`. The runs used exist-91 or have-91, because the 有 note sent them there.
- **以 X 为 灵感:** the gold has 为-02 :ARG0 X :ARG1 灵感, aspect state. The runs wrote 作为-01 when the token was 为. 作为 stays 作为-01 (ARG1, ARG2).
- **Senses and roles:** 取代-01 (gold: ARG0 newcomer, ARG1 the person replaced, ARG2 位置; the runs used ARG1/ARG2 for the people). 有别-01 (gold ARG1 各季; the runs used an `and` or `:other-role`). 分为 should be 分-01 (the runs wrote 分为-01).
- **Run 2 wrote `earthquake` for 地震**, translating it. Only a named quake is `earthquake :name`.
- **Run 2 put 第十一季 inside the show name.** The gold puts it in `:ord`.
- **Modality under 须:** the gold has `(须 :unspecified event)` for the event it governs. Run 1 gave such events author full-affirmative, or nothing at all.
- **Run 2 document level (doc 2):** temporal and modal triples were given only for main events, again.

## Edits

```json
[
{"op":"add","new":"- Output ONLY the graphs and the document block: no prose, no 'Note:', no apologies, no placeholder attributes (`:x-placeholder none`), no `?`. If a graph is wrong, fix it before writing it. Every `(` is followed by `variable /`: write `(s2a / and :op1 …)`, `(s9p / 预算 :ARG1-of (s9i / identity-91 …))`, `(s4p1 / 人 :quant 17)`. Without a variable the node is lost (scored as None), and this happened to the root `and` and to many list members in every run. A node mentioned again in its sentence is its defined variable alone (`s7d`), never a made-up form like `设计师-s7`. Define every variable you use.","why":"Unvariabled nodes, pseudo-variables, placeholders and commentary wiped out large parts of both runs"},
{"op":"modify","old":"  - 进行 = 进行-01 (an activity being carried out; gold also used -04).","new":"  - 进行 with a subject that proceeds (所有挑战赛 都 会 以 队制 形式 进行; 挑战 不会 以 队制 形式 进行) → `(进行-04 :ARG0 挑战赛 :manner (形式 :mod 队制))`, :aspect performance (not habitual). 进行-01 (ARG0 agent, ARG1 activity) only for 'X 进行 Y-activity' (进行 对比).","why":"Gold used 进行-04 with ARG0 and performance; runs used -01/ARG1/habitual"},
{"op":"add","new":"  - 取代-01: ARG0 the newcomer, ARG1 the one replaced, ARG2 the position (设计师 取代 迈可·寇斯 在…的位置 → `:ARG0 设计师 :ARG1 person :ARG2 位置`). 有别-01: ARG0 本季, ARG1 the thing it differs from (以往各季). 分为 → 分-01 (ARG0 divider, ARG1 thing divided, ARG2 parts).","why":"Runs mis-numbered 取代/有别 and invented 分为-01"},
{"op":"add","new":"- 'X 有 N 位 Y + verb' (本季 有 16 位 设计师 争取 冠军 的 头衔) is not exist-91 or have-91. The verb is the root, Y is its subject and X is `:temporal`/`:place`: `(争取-01 :ARG0 (设计师 :quant 16 :unit 位) :ARG2 (头衔 :mod 冠军) :temporal 本季)`.","why":"Both runs made 有 the root; gold drops it"},
{"op":"modify","old":"  - 以 X 为灵感/作为材料, 设计… → `(作为-01 / 为-02 … :purpose 设计-01)`.","new":"  - Use the verb that is written. 以 X 为 灵感 → `(为-02 :ARG0 X :ARG1 灵感 :aspect state :purpose 设计-01)`. 以 X 作为 材料 → `(作为-01 :ARG1 X :ARG2 材料 :aspect state :purpose 设计-01)`. Never write 作为-01 for the token 为.","why":"Runs wrote 作为-01 for 为; gold 为-02 ARG0/ARG1, aspect state"},
{"op":"add","new":"- 地震 stays 地震 (or 地震-01 as the event), never `earthquake`. Only a named quake is a named entity: 恒春地震 → `(earthquake :name (name :op1 \"恒春\" :op2 \"地震\"))`. Show seasons: 天桥骄子 第十一季 → `(show :name (name :op1 \"天桥\" :op2 \"骄子\") :ord (ordinal-entity :value 11 :unit 季))`. Do not put 第十一季 in the name.","why":"Run 2 translated 地震 to earthquake and put the season ordinal into the name"},
{"op":"add","new":"- Events under 须/必须: give the modal verb `(author :full-affirmative 须-node)` and give every event it governs `(须-node :unspecified event)`, including purposes inside it (设计-01 under 为-02). Do not give those events an author triple.","why":"Gold links events under 须 to the 须 node as unspecified; runs used author full-affirmative or nothing"},
{"op":"add","new":"- Before you close the document block, go through the sentences one by one and check that EVERY event variable you defined (embedded 提供-01, 设计-01, purposes, relative clauses, identity-91, have-91) has one temporal triple and one modal triple. Run 2 covered only the main event of each sentence.","why":"Document-level coverage was again limited to main events"}
]
```