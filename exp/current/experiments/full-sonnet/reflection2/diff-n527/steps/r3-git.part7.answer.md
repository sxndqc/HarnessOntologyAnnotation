## Errors
- Both runs wrote `:mod (每队)` on 设计师. The gold writes `(设计师 :part (每队))` (or `:part (队 :mod (每))`) in almost every sentence of doc 14.
- Both runs made 设计 the ARG1 of 须 and put 以 X 为/作为 Y under it as `:manner`. The gold makes 为-02 or 作为-01 the ARG1 of 须-01, puts the 设计 clause as `:purpose`, and gives 作为-01 `:aspect state` (s8, s14, s18).
- Both runs wrote `材料 :mod/:possessor 挑战` for 本次 挑战 的 材料. The gold has `材料 :place 挑战`.
- Both runs analysed 以 队制 形式 with identity-91. The gold has `(形式 :mod (队制))`. The note about 以 「侦查」 的 形式 misled them.
- Both runs wrote `:quant 1 :unit … :mod 最后` plus `:temporal`/`:part` 本季 for 本季 最后 一场/一个 挑战. The gold uses `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))` (s20, s30).
- Both runs wrote `选择-01 :ARG1 (加入-01 …)` for 选择 X 加入 Y. The gold has `(选择-01 :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))` (s16, s17).
- Both runs gave 淘汰 and 豁免 inside 淘汰 豁免权 the aspects performance and state. The gold gives both `process`.
- Both runs wrote `:mod` for type modifiers that the gold writes as `:topic`: 缝纫 助手, 秋装 系列, 毕业 晚会 礼裙, 香水 发布会.
- Both runs replaced 刊载 with 刊登-01. The gold has 刊载-01 (ARG0 the place, ARG1 the thing published).
- Both runs used identity-91 for 欧洲 的 时尚之都 ： 伦敦 、 巴黎 …. The gold has include-91.
- Both runs split s1 into `and` with `首播-01 :ARG0 country`. The gold keeps one identity-91 graph, with `(show :ARG0-of (首播-01 :place (country "美国")))`.

## Edits
```json
[
{"op":"add","new":"- In show-rule texts, 每队/每位 + noun: 每队 设计师 → `(设计师 :part (每队))`, never `:mod (每队)` (gold doc 14 s9-s22). 每位 设计师 keeps `:mod (每位)`.","why":"Both runs wrote :mod 每队 in every sentence; gold has :part"},
{"op":"add","new":"- 须 以 X 为/作为 Y ， 设计 Z → the 为/作为 predicate is the ARG1 of 须-01 and 设计 is its `:purpose`: `(须-01 :ARG0 p :ARG1 (作为-01 :ARG1 (胶带) :ARG2 (材料 :place (挑战 :mod (本次))) :purpose (设计-01 :ARG0 p …) :aspect state))`; 以 纽约 为 灵感 → `(为-02 :ARG0 city :ARG1 (灵感) :purpose (设计-01 …))`. Never `设计-01 :manner (作为-01 …)`, and never `材料 :mod/:possessor 挑战`.","why":"Both runs inverted head and manner in s8, s14, s18"},
{"op":"add","new":"- 以 队制 形式 进行 → `:manner (形式 :mod (队制))`, with no identity-91. Use identity-91 only for a quoted action term (以 「侦查」 的 形式).","why":"Both runs used identity-91 for a plain modifier of 形式"},
{"op":"add","new":"- 本季 最后 一场/一个 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`, never `:quant 1 :mod (最后) :temporal (本季)` (gold doc 14 s20, s30). 本季 stays one node: never `(季 :mod (本))`.","why":"Both runs used quant/mod for last-in-range; run 2 split 本季"},
{"op":"add","new":"- 选择 X 加入 Y → `(选择-01 :ARG0 … :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))`: X, the person chosen, is ARG1, not the 加入 event.","why":"Both runs made 加入-01 the ARG1 of 选择 in s16, s17"},
{"op":"modify","old":"- Exceptions to splitting 者: 优胜者 stays one node `(优胜者)` (gold doc 14, every sentence). 淘汰 豁免权 of 下一场 挑战 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.","new":"- Exceptions to splitting 者: 优胜者 stays one node `(优胜者)` (gold doc 14, every sentence), also with a count: 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`. 淘汰 豁免权 of 下一场 挑战 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 优胜者 :place (挑战 :mod (下一场)) :aspect process) :aspect process))`: both events take `process`, never performance or state.","why":"Both runs gave performance/state to 淘汰/豁免 and dropped 淘汰's ARG1"},
{"op":"add","new":"- A modifier noun that gives the field or kind of a person, set or event takes `:topic`, not `:mod`: 缝纫 助手 → `(助手 :topic (缝纫))`; 秋装 系列 → `(系列 :topic (秋装))`; 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`; 香水 发布会 → `(发布会 :topic (香水))`; 时尚 编辑 → `(编辑 :topic (时尚))`.","why":"Both runs used :mod where the gold has :topic"},
{"op":"add","new":"- 刊载 → `刊载-01` (ARG0 the place or cover, ARG1 what is published), never 刊登-01. 欧洲 的 时尚之都 ： A 、 B … (a list of the members) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and A B …)))`, not identity-91.","why":"Both runs swapped the verb and used identity-91 for an enumeration"},
{"op":"add","new":"- X 是 一个 … 节目 ， 在 date 由 country 首播 → one identity-91 graph: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 :place (country …) :temporal (date-entity …))) :ARG2 (节目 …))`. Do not write `and`, and the country is `:place`, not ARG0.","why":"Both runs split s1 with and and made the country ARG0"}
]
```