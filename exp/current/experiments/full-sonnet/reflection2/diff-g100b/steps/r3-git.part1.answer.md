## Errors
- **Additive adverbs:** both runs gave 也 / 还 / 都 / 同时 a `:mod` node in most sentences. The 于海 biography gold dropped them almost everywhere (s3, s5, s24, s25, s32, s36, s37). The current note lists 都 and 也 as `:mod` nodes, which misled the runs.
- **Frequency adverbs:** both runs wrote 多次, 连续 and 再次 as `:mod`. The gold uses `:frequency` (s4, s5, s12, s24), which matches the guidelines on `:frequency`. The current note even lists 连续 as `:mod`.
- **Dropped subjects:** some sentences have no written subject (2004年自办…, 翌年举办…, 2011年被…授予). The runs made a 他 node for these instead of `implicit-argument`. The gold has implicit-argument in s21, s22 and s39.
- **评选:** both runs swapped its arguments. PropBank and the gold give 评选-01 ARG1 = the title and ARG2 = the person chosen. This is the reverse of 评为-01.
- **通过体检 / 未满年龄要求:** Run 1 made 体检 a predicate (`体检-01`); the gold keeps the noun. For 未满年龄要求 the runs used `:cause` with the person as ARG0. The gold has `:reason (满-02 :ARG0 年龄 :ARG1 要求 :polarity -)`.
- **到山东招生:** both runs made 招生 the main verb. The gold has `到-01 :ARG1 Y :purpose 招生-01`.
- **不再担任:** both runs wrote it as 担任 with `:polarity -`. The gold has `不再-01 :ARG0 (担任-01 …)`, and 不再-01 is in PropBank.
- **有了掌握:** the runs made 掌握-01 the root. The gold has `have-91 :ARG0 他 :ARG1 (掌握-01, state)`.
- **提案 / 立法:** both runs left out `提案-01 :ARG0` (the proposer) and gave the nominal 立法-01 performance. The gold has ARG0 and aspect `process`.
- **如 / 例如 lists:** Run 2 used include-91 or have-example-91 for 如 X、Y and 例如 lists. The gold uses `:example (and …)`.

## Edits
```json
[
{"op":"modify","old":"- Adverbs are `:mod` nodes on their own event: 却, 同样, 都, 也, 曾, 才, 仍然, 通常, 不仅, 分别, 一度, 全面, 连续, 只能. 一直 → `:temporal (一直)`.","new":"- Adverbs are `:mod` nodes on their own event: 却, 同样, 曾, 才, 仍然, 通常, 不仅, 分别, 一度, 全面, 只能, 成功. 一直 → `:temporal (一直)`. Frequency adverbs are `:frequency`, not `:mod`: 多次, 连续, 再次, 经常 (`:frequency (x / 多次)`). In biographies, additive 也 / 还 / 都 / 同时 / 此外 / 另外 get NO node (the 于海 gold dropped them almost everywhere).","why":"Gold used :frequency for 多次/连续/再次 and dropped 也/还/都/同时 in the biography"},
{"op":"add","new":"- A sentence with no written subject (2004年自办…; 翌年举办…; 2011年被…授予X) has `(x / implicit-argument)` as that argument, never a new 他 `individual-person` node, even when the person is obvious from the biography. Link it by coref.","why":"Runs invented 他 nodes for dropped subjects in s21, s22 and s39"},
{"op":"add","new":"- 评选 follows PropBank: `评选-01 :ARG0 elector :ARG1 TITLE :ARG2 PERSON` (被音乐周报评选为年度人物 → ARG1 人物, ARG2 于海). 评为-01 is the reverse: ARG1 the person, ARG2 the title.","why":"Both runs swapped the arguments of 评选-01"},
{"op":"add","new":"- 通过体检/政审 → `通过-03 :ARG1 (and :op1 (体检) :op2 (政审))`, with nouns, not 体检-01. 因未满年龄要求而未被录取 → `录取-01 :polarity - :reason (满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -)`.","why":"Runs used 体检-01, :cause, and the person as ARG0 of 满-02"},
{"op":"add","new":"- More recorded cases. X到Y招生 → `(到-01 :ARG0 X :ARG1 Y :purpose (招生-01 :ARG0 X))`. 至DATE不再担任 → `(不再-01 :ARG0 (担任-01 :ARG0 他 :ARG1 title) :temporal (至 :op1 date) :aspect state)`. 对X有了掌握 → `(have-91 :ARG0 他 :ARG1 (掌握-01 :ARG0 他 :ARG1 X :aspect state) :aspect state)`.","why":"Runs flattened 到…招生, 不再担任 and 有了掌握"},
{"op":"add","new":"- 提出为国歌立法的提案 → `(提出-01 :ARG0 他 :ARG1 (提案-01 :ARG0 他 :ARG1 (立法-01 :affectee 国歌 :aspect process)))`. Nominal 立法 / 保护 inside 提案, 建议, 通过立法 or 受到…保护 takes aspect `process`.","why":"Runs omitted 提案-01 ARG0 and gave 立法-01 performance"},
{"op":"add","new":"- 如 / 例如 X、Y等 after a noun (乱象，如…; 行为，例如…) → `(noun :example (and :op1 X :op2 Y :op3 (等)))`. Do not use include-91 or have-example-91 here. have-example-91 is only for a sentence-initial 例如 introducing the whole clause.","why":"Run 2 used include-91 / have-example-91 where the gold uses :example"}
]
```