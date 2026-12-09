## Errors
- Both runs wrote `individual-person` for named people and added `:refer-person`/`:refer-number` to them. The gold for this news document uses plain `person` with only `:name`. The note on this was too weak.
- 他 in sentence 12 points back to 方济各 in the same sentence. Both runs gave it a new pronoun node; the gold re-uses the variable (`试图-01 :ARG0 s12p`).
- 允许: both runs wrote `允许-01 :ARG1 神父 :ARG2 祝福-01`. The gold has `允许-01 :ARG1 祝福-01`, with 神父 as the ARG0 of 祝福. Both runs also wrote 在某些情况下 as `:place`; the gold has `:condition (情况 :mod (某些))`.
- 同性伴侣结合: the gold has `结合-01 :ARG1 伴侣`. Both runs wrote the bare noun 结合 with `:mod`, because the notes said 结合 is always a bare noun.
- 道德考究 is `:topic 道德`, not `:mod`. 在…方面 is `:topic` (`坚定-01 :topic 教义`), not `:place`. 在这个问题上的立场 is `立场 :topic 问题`. 坚定-01 takes ARG1, not ARG0 (run 2).
- 获得…时: both runs again built a 时 node over a clause. The gold puts 获得-01 directly under `:temporal`.
- 非传统: the gold keeps 非 as a node, `(非 :mod (传统))`. Both runs wrote `传统 :polarity -`.
- 一男一女: the gold has `:quant (x / 一)`, a node, where the numeral is a separate token. The notes' own example writes `:quant 1`.
- 视婚姻为X: the gold has `视-01 :ARG0 梵蒂冈 :ARG1 婚姻 :ARG2 (exist-91 :ARG1 之间)`, and that exist-91 has no ARG2. Both runs nested 婚姻 inside exist-91 as ARG1 of 视.
- 但…却 under contrast-91: the gold gives 却 no node. The notes listed 却 as a `:mod` adverb, so both runs added it. The gold also adds no node for 亦 in a negated rule.
- Sentence 6: 神父必须…做出决定, reported in a news document. The gold has no 必须 node; 决定-01 hangs straight from 指出-01. Run 1 added 须-01. When 但 brings in a second statement (梵蒂冈表示…，但该文件指出…), the gold makes but-91 the root over both reporting verbs; run 2 put but-91 inside 表示.
- Aspect: 重申 is performance (both runs: state). 要求-02 under 不应该被要求 is performance (both runs: state). 祝福-01 is performance in sentences 1, 3 and 10 (both runs: habitual or state). Negated 没有改变 is state (both runs: performance).
- 一种X ("a kind of X") gets no quant or unit in the gold. Both runs added `:quant 1 :unit 种`. 通常 is `:mod`, not `:frequency` (run 1). Run 1 also left 天主教堂 unsplit.
- 当选教宗 with no organization named: the gold has a bare `:ARG1 (教宗)`. Run 1 built a have-org-role-91 node as the ARG1.
- 吸引X进入Y: the gold has `吸引-01 :ARG1 (群体 :ARG0-of (进入-01 :ARG1 教会))`. Run 1 used `:purpose`; run 2 used 吸引-02 with ARG2.
- Run 1 used `:snt1`/`:snt2` for a single sentence that only had commas in it.
- 性行为 stays one node (run 2 split it).
- Sentence 5: the quoted clause is `implicit-predicate :ARG0 方济各`, and each quoted event carries `:quote` pointing to it. Run 2 wrote `:quote-of` and two ARG0s. 这一变化 → `变化 :mod (这) :quant 1`.
- Sentence 10: the gold represents the scare-quoted “祝福罪恶” as `:quote (quote :content "祝福罪恶")`. Both runs left it out.

## Edits
```json
[
{"op":"modify","old":"- A named person is `person` or `individual-person` with `:name`. The biographies used `individual-person`, and the news document used `person`.","new":"- A named person is `person` or `individual-person` with `:name`. Biographies use `individual-person`. News documents (the 梵蒂冈 / 方济各 news) use `person`: both runs wrote individual-person there and lost every match. Never put `:refer-person`/`:refer-number` on a named person.","why":"Runs used individual-person + refer attributes in news doc; gold person"},
{"op":"add","new":"- A pronoun (他/她/其) that refers to someone mentioned earlier in the SAME sentence is that person's variable again, not a new node: 方济各于2013年当选教宗，他一直试图… → `试图-01 :ARG0 s12p`.","why":"Runs created a new pronoun node instead of re-entrancy"},
{"op":"add","new":"- 允许 + event: `允许-01 :ARG1 EVENT` (the permitted event; the person allowed is the agent inside it): 神父被允许为伴侣祝福 → `(允许-01 :ARG1 (祝福-01 :ARG0 神父 :ARG1 伴侣))`. 在某些情况下 → `:condition (情况 :mod (某些))`, never `:place`.","why":"Runs used ARG1 person / ARG2 event and :place; gold ARG1 event and :condition"},
{"op":"modify","old":"- Nouns with no roleset stay bare nouns: 考究, 分析, 缓和, 祝福 (as a modifier: `仪式 :mod (祝福)`), 结合 (民事结合 → `(结合 :mod (民事))`).","new":"- Nouns with no roleset stay bare nouns: 考究, 分析, 缓和, 祝福 (as a modifier: `仪式 :mod (祝福)`), 结合 in 民事结合 → `(结合 :mod (民事))`. But 同性伴侣结合 (the couple unite) → `(结合-01 :ARG1 (伴侣 :mod (同性)))`.","why":"Gold used 结合-01 ARG1 伴侣 where runs used bare 结合 :mod"},
{"op":"add","new":"- More `:topic` cases from the news gold: 道德考究 → `(考究 :topic (道德))`. 在X方面 → `:topic X` (新声明在…教义方面仍然坚定 → `(坚定-01 :ARG1 (声明 :mod (新)) :topic (教义 …))`, with no 方面 node and ARG1, not ARG0). 在这个问题上的立场 → `(立场 :topic (问题 :mod (这个)))`.","why":"Runs used :mod/:place where gold used :topic"},
{"op":"add","new":"- 非 + adjective is kept as a node: 非传统伴侣 → `(伴侣 :mod (非 :mod (传统)))`, not `传统 :polarity -`. When the numeral is its own token (一 男 一 女), write it as a node: `(男 :quant (x / 一))`.","why":"Gold kept 非 and 一 as nodes"},
{"op":"add","new":"- 视X为Y → `(视-01 :ARG0 viewer :ARG1 X :ARG2 Y)`: 视婚姻为一男一女之间 → `(视-01 :ARG0 梵蒂冈 :ARG1 (婚姻) :ARG2 (exist-91 :ARG1 (之间 :op1 …)))`. This exist-91 has no ARG2 and no aspect.","why":"Runs nested 婚姻 inside exist-91 as ARG1 of 视"},
{"op":"modify","old":"- 而 contrasting two clauses, and 但…却 between two parallel statements (X 不是罪，但 Y 却是) → `contrast-91` (ARG1, ARG2).","new":"- 而 contrasting two clauses, and 但…却 between two parallel statements (X 不是罪，但 Y 却是) → `contrast-91` (ARG1, ARG2). Under contrast-91, 却 gets NO `:mod` node, and 亦 in a negated rule gets none either. If the 而 clause holds two rules, ARG2 is `(and :op1 … :op2 …)`, and contrast-91 is the direct ARG1 of the reporting verb. Keep 性行为 as one node.","why":"Runs added :mod 却/亦 and an outer and; gold has neither"},
{"op":"add","new":"- In news, 必须 / 应该 inside a reported statement (文件指出，神父必须…做出决定) gets NO node: `(指出-01 :ARG1 (决定-01 :ARG0 神父 …))`. 须-01 is only for programme-rule texts. When 但 joins two statements by different speakers (梵蒂冈表示…，但该文件指出…), the root is `(but-91 :ARG1 表示-01 :ARG2 指出-01)`.","why":"Run 1 added 须-01; run 2 put but-91 inside 表示"},
{"op":"add","new":"- News aspect in the gold: 重申, 宣布, 批准 → performance. 祝福-01 as a single permitted or forbidden act (神父可以祝福 / 不能祝福) → performance. 不应该被要求 → 要求-02 performance. Negated 没有改变 (立场) → state. Write `执行 … 通常` as `:mod (通常)`, not `:frequency`.","why":"Runs used state/habitual where gold used performance and vice versa"},
{"op":"add","new":"- 一种X meaning \"a kind of X\" (祝福是一种…仪式) gets no :quant and no :unit: `(仪式 :mod …)`. 在天主教堂，祝福是… → `(祝福 :place (教堂 :mod (天主)))`, placed on the subject.","why":"Runs added quant 1 unit 种; gold none"},
{"op":"add","new":"- 当选 / 任 a title with no organization named (当选教宗): the bare title is ARG1, `:ARG1 (教宗)`. Never make have-org-role-91 itself the ARG1.","why":"Run 1 built have-org-role-91 as ARG1 of 当选"},
{"op":"add","new":"- 吸引X进入Y → `(吸引-01 :ARG1 (X :ARG0-of (进入-01 :ARG1 Y)))`, not :purpose and not 吸引-02 ARG2.","why":"Runs used :purpose / 吸引-02"},
{"op":"add","new":"- `:snt1`/`:snt2` under `and` only when the line holds two sentences split by 。. Clauses joined by a comma use `:op1`/`:op2`.","why":"Run 1 used :snt on a single comma-joined sentence"},
{"op":"add","new":"- A quote whose reporting is implied by 宣布 (宣布了这一变化，“人们不应该阻止…”) → `(implicit-predicate :ARG0 speaker :ARG1 (or …))`, and each quoted event carries `:quote <implicit-predicate>`. Never use `:quote-of` on 宣布. Scare-quoted words (上帝不能“祝福罪恶”) → on that event, `:quote (q / quote :content \"祝福罪恶\")`. 这一变化 → `(变化 :mod (这) :quant 1)`.","why":"Run 2 used :quote-of and a double ARG0; gold marks quotes with :quote"}
]
```