## Errors
- **认为 sense.** Both runs wrote 认为-02 because the notes say so. Here 认为 takes a clause ("believes that…"), and the gold has 认为-01. PropBank defines -01 as "thing regarded as true" and -02 as "regard X as Y". The notes give one number for both uses, which is misleading.
- **可以 + event in news.** Run 1 wrote `(author :neutral-affirmative 祝福-01)` for 可以祝福 and followed the general 可/可以 note. The gold has full-affirmative, as the news-specific note already says. The two notes contradict each other.
- **进行 in 不应与X同时进行.** Both runs wrote 进行-04 with `同时 :op1 结合`. The gold has 进行-01 with a bare `:temporal (同时)`. 出现-01 also takes the ceremony as ARG0. The current 进行-04 note came from the programme document and was applied too widely.
- **批准 and 阻止 senses.** Both runs wrote 批准-01 and 阻止-01. The gold has 批准-02, and 阻止-02 with ARG1 the party prevented (教会) and ARG2 the action (接触).
- **Experiencer added to 受到/获得.** The sentence names no experiencer. The runs still added one: ARG0 伴侣 in run 1, an implicit-argument in run 2. Run 1 also made 上帝 the ARG2 of 获得. The gold has no agent.
- **这 pointing back to the previous clause (s3).** The gold attaches the clause to the permission: `允许-01 :ARG0-of (具有-01 …)`. The root is 宣布, not `and`. Both runs used an `and` root with a 这 node. Also, 天主教会中的社区 is `:part`, not `:place`.
- **X的标志.** The gold has `标志 :mod (and 欢迎-01 接纳-01)`. The runs wrote identity-91 (run 1) or `:topic` (run 2).
- **被祝福的人或人民.** The gold puts `:ARG1-of (祝福-01 :ARG0 上帝)` on the whole `or`. The runs put it on 人 only. Run 2 also made new 天主教堂 nodes inside the same line instead of re-using the variable.
- **教导-01 roles.** The taught content is ARG2. Run 1 wrote ARG1.
- **Two small attachment errors in s9.** 事先 belongs on the inner event (达到), not on 要求 (run 1). In 道德分析, the gold has `:mod`, not `:topic`.
- **总主教.** This is one node. Run 2 split it into 主教 :mod 总.
- **吸引 under 一直试图 (s12).** It should be habitual with no repeated ARG0. Run 2 wrote performance and added ARG0 on 吸引-01 and 改变-01.
- **s4 structure.** The gold root under 表示 is `(and :op1 允许-01 :op2 (but-91 :ARG1 成为-01 :ARG2 联系))`, with habitual aspect throughout. Both runs used `but-91` with the permission as ARG1. Run 1 also mistyped 某些 as 莫些.
- **Not turned into edits:**
  - the gold's odd name-op forms (bare `教义-部`, `víctor`);
  - its inverted `:possessor-of`;
  - the many events where it has no aspect;
  - its use of `:time` in s12;
  - its document-level annotation, which covers sentence 1 only.

  These look like gaps or noise in the gold rather than rules.

## Edits
```json
[
{"op":"modify","old":"  - 地震-01, 发生-01, 自学-01, 报名-01, 入选-01, 知名-01, 满-02, 为主-01, 成长-01, 评价-02, 认为-02, 要求-02 (ARG1 = the person asked, ARG2 = the event), 批准-01/-02, 决定-01.","new":"  - 地震-01, 发生-01, 自学-01, 报名-01, 入选-01, 知名-01, 满-02, 为主-01, 成长-01, 评价-02, 要求-02 (ARG1 = the person asked, ARG2 = the event), 决定-01. 认为 + a clause (\"believes that…\") → 认为-01 (ARG0, ARG1 the clause). Use 认为-02 only for \"regard X as Y\" (ARG1 X, ARG2 Y). 批准 + a document or an event (the news) → 批准-02. 阻止 X 做 Y → 阻止-02 (ARG1 the party X, ARG2 the action Y). 教导-01: ARG2 = the content taught, ARG1 = the student.","why":"Gold used 认为-01 for 认为 + clause, 批准-02, and 阻止-02 with ARG1 教会 / ARG2 接触"},
{"op":"modify","old":"- 可 / 可以 + event (可得到, 可选择) in any document: no node, and `(author :neutral-affirmative EVENT)`.","new":"- 可 / 可以 + event (可得到, 可选择) in programme or biography texts: no node, and `(author :neutral-affirmative EVENT)`. In news, 可以 + event is `(author :full-affirmative EVENT)` (see the news rule above).","why":"Run 1 used neutral-affirmative for 可以祝福 in the news; gold has full-affirmative"},
{"op":"modify","old":"- 进行 with an object (进行对比, 进行监督) → 进行-01 (ARG1 = what is carried out). Intransitive \"X proceeds\" (所有挑战以队制形式进行) → 进行-04 :ARG0 X :manner …, aspect performance.","new":"- 进行 with an object (进行对比, 进行监督) → 进行-01 (ARG1 = what is carried out). Intransitive \"X proceeds\" in a programme recap (所有挑战以队制形式进行) → 进行-04 :ARG0 X :manner …, aspect performance. But a negated rule in the news, 仪式不应与民事结合同时进行 → `(进行-01 :ARG0 (仪式 :mod (祝福)) :ARG0 (结合 :mod (民事)) :temporal (同时) :polarity - :aspect state)`: bare 同时, no :op1. Under the same rule, 不可出现婚礼的服饰及手势 → `出现-01 :ARG0 仪式 :ARG1 (and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.","why":"Both runs wrote 进行-04 with 同时 :op1; gold has 进行-01, bare :temporal 同时, and 出现-01 :ARG0 仪式"},
{"op":"add","new":"- Do not add an experiencer or agent that the sentence does not name. In 认为获得上帝恩典及慈爱时，不应受到道德考究, 受到-01 has only ARG1 (考究) and 获得-01 has only ARG1 (and 恩典 慈爱, each related to 上帝). Write no ARG0 and no implicit-argument, and do not make 上帝 an ARG2.","why":"Runs added ARG0 伴侣 / implicit-argument and ARG2 上帝; gold has none"},
{"op":"add","new":"- A clause-initial 这 that sums up the preceding clause, inside the same reported content, re-uses that event instead of a 这 node: 宣布，神父将被允许…祝福，这对…社区具有重要意义 → `(宣布-01 :ARG1 (允许-01 :ARG1 祝福-01 :ARG0-of (具有-01 :ARG1 (意义 :mod (重要)) :affectee (社区 :mod (同性恋) :part (天主教会 :place (罗马)))) :aspect state))`, with no `and` root. X中的社区 → `:part`.","why":"Both runs built an and root with a 这 node and :place; gold attached 具有-01 to 允许-01 and used :part"},
{"op":"add","new":"- More news cases. X的标志, with X an event → `(标志 :mod (and :op1 (欢迎-01 …) :op2 (接纳-01 …)))`, not identity-91 or :topic. 被祝福的人或人民 → `(or :op1 (人) :op2 (人民) :ARG1-of (祝福-01 :ARG0 上帝))`, the role on the whole `or`. 总主教 is one node. In 要求事先达到…, 事先 is `:temporal` on 达到-01, not on 要求. 彻底道德分析 → `(分析 :mod (道德) :mod (彻底))`. A noun repeated within one line (天主教堂 … 天主教堂) re-uses the first variable.","why":"Runs used identity-91/:topic, placed 祝福 on 人 only, split 总主教, misattached 事先 and duplicated 教堂"},
{"op":"add","new":"- 但 inside one 表示 that joins a permission to two negated restrictions (梵蒂冈表示，神父可以被允许…祝福，但这不应成为…，也不应与…联系) → `表示-01 :ARG1 (and :op1 (允许-01 …) :op2 (but-91 :ARG1 成为-01 :ARG2 联系))`. Use habitual aspect on these general rules, including 允许 and 祝福. 一部分 → `(部分 :quant 1)`.","why":"Both runs made but-91 with 允许 as ARG1 and used performance; gold has and + but-91, all habitual"},
{"op":"modify","old":"- 吸引X进入Y → `(吸引-01 :ARG1 (X :ARG0-of (进入-01 :ARG1 Y)))`, not :purpose and not 吸引-02 ARG2.","new":"- 吸引X进入Y → `(吸引-01 :ARG1 (X :ARG0-of (进入-01 :ARG1 Y)))`, not :purpose and not 吸引-02 ARG2. Under 一直试图, 吸引-01 is `habitual` like 试图-01. Do not repeat the 试图 subject as ARG0 of 吸引 or of its `:manner` event (改变-01).","why":"Run 2 gave 吸引-01 performance and added ARG0 on 吸引/改变"}
]
```