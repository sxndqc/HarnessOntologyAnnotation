## Errors
- **BBC One:** run 1 typed it `broadcast-program`. That came from the notes' broadcast-program line, even though another note gives `company` for BBC One. The gold has `company` in s1 and s52.
- **故 / 故此 / 因而 / 于是 + result clause:** both runs used `consecutive` or `and`, in s10, s17, s19, s25, s36, s39 and s45. The gold has `have-reason-91` (ARG1 the result, ARG2 the cause).
- **Trailing ，令/使 + consequence clause:** in s37, s54, s56 and s58 both runs wrote a `令-01`/`使-00` node. The gold puts `:cause-of` on the cause event and writes no 令 node. `令-01` stays only for real orders (s27).
- **尽管/虽然 X ，Y with no 但:** in s42 and s44 the runs wrote `have-concession-91` or `:concession`. The gold has `but-91 :ARG1 X :ARG2 Y`. The current note on 尽管 is too broad.
- **此外 opening a sentence in a TV-episode wiki article:** run 1 dropped it, as the notes say. The gold has `(and :op1 (implicit-predicate) :op2 …)` in s40 and s46, and the same for 然后 是 … 问题 in s49.
- **而 X 则 Y in a plot summary (s14):** both runs wrote `contrast-91`, following the notes' news rule. The gold has plain `and`, with 不料 as `:manner` on the `and`.
- **合成 为 X:** both runs wrote `:ARG2 X`. The gold has `:result X` (s8, s11).
- **大萧条:** both runs wrote a named `event`. The gold has `(date-entity :era (大萧条))` (s37, s58).
- **Aspect of planned or attempted events that were not completed** (改造 under 试图/深信, 杀掉 under 试图, 合成 under 打算, 拆走, 停泊 under 打算): the runs gave `performance`. The gold has `process`.
- **在 X 合作/相救 下:** the runs wrote `:manner`/`:cause`. The gold has `:reason`.
- **Senses guessed or split wrongly:**
  - 交由 → `交由-01` (runs: 交-01)
  - 侧重于 → `侧重-01` (runs: 侧重于-00)
  - 出现异常 → `异常-01` (run 1 wrote 出现异常-00)
  - 意识 到 → `意识-01` (run 1 wrote 意识到-00)
  - 拆 走 → one node
  - 这时 → `(时 :mod (这))`
- **影评人:** run 1 split it into 人 + 影评-00. The gold keeps it whole.
- **Self-coreference:** run 2 again wrote one (`s10a :same-event s10a`). The notes already cover this, so I made no new edit for it.

## Edits
```json
[
{"op":"modify","old":"- 尽管 X standing alone, with no 但 after it (Y ， 尽管 X) → `(Y :concession X)` or `(have-concession-91 :ARG1 Y :ARG2 X)`, not but-91 (gold doc 9 s10, s11).","new":"- Only a trailing 尽管 X (Y ， 尽管 X) → `(Y :concession X)` (gold doc 9 s10, s11). A sentence-initial 尽管/虽然 X ，Y, even with no 但, → `(but-91 :ARG1 X :ARG2 Y)` (gold doc 16 s42, s44), never have-concession-91.","why":"Both runs used concession for sentence-initial 尽管/虽然; gold uses but-91"},
{"op":"add","new":"- 故 / 故此 / 因而 / 于是 introducing a result clause in plot summaries and wiki articles → `(have-reason-91 :ARG1 result-clause :ARG2 cause-clause)`, never consecutive or and (gold doc 16 s10, s17, s19, s25, s36, s39, s45: 深信 X ，于是 诱使 Y → `(have-reason-91 :ARG1 (诱使-00 …) :ARG2 (深信-01 …))`).","why":"Both runs wrote consecutive/and for 故/于是 in 7 sentences"},
{"op":"add","new":"- A trailing ，令/使 + clause stating a consequence (令 这集 打 大 折扣, 令人 觉得 沉闷, 令 故事 的 深度 不足, 这 也 使 她 …) → `(cause-event :cause-of (result-event …))`, with no 令-01 or 使 node (gold doc 16 s37, s54, s56, s58). Keep 令-01 only when someone orders someone to act (戴立克 令 X 攻击 博士).","why":"Both runs created 令-01/使-00 nodes for consequence clauses"},
{"op":"add","new":"- 把 X 合成 为 Y → `(合成-01 :ARG0 … :ARG1 X :result Y)`, never :ARG2 Y. 大萧条 as a time → `(date-entity :era (大萧条))`, never a named event (gold doc 16 s8, s11, s37, s58).","why":"Both runs used ARG2 for 合成 result and named event for 大萧条"},
{"op":"add","new":"- Aspect: an event that is only attempted, planned, believed or predicted and not completed (the V under 试图/企图/打算/深信/会: 改造, 杀掉, 合成, 拆走, 停泊) → `process`, not performance (gold doc 16 s3, s11, s22, s23, s25, s48, s58).","why":"Both runs gave performance to uncompleted embedded events"},
{"op":"add","new":"- 在 X 的 合作/相救/帮助 下 → `:reason X` on the result event (gold doc 16 s3, s23: 在 琼斯 出手 相救 下 博士 幸免于难 → `(幸免于难-01 :reason (and (出手-01 …) (相救-00 …)))`). Keep `:cause` for 在 X 的 指令 下.","why":"Runs wrote :manner/:cause for help-under constructions"},
{"op":"modify","old":"- 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news, wiki and biographies → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5, doc 13 s25, s37), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12).","new":"- 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news and biographies → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5, doc 13 s25, s37), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12). But in wiki articles about a TV episode or film, sentence-initial 此外 and 然后 是 → `(and :op1 (implicit-predicate) :op2 clause)` (gold doc 16 s40, s46, s49).","why":"Run 1 dropped 此外 in the TV-episode article; gold kept and+implicit-predicate"},
{"op":"modify","old":"- Two clauses contrasting what two parties did, with or without 而 … 则 (遗体 运回 …，而 雇员 则 葬 …; 微软 等 陆续 投入 竞逐 ， 苹果 就 没有 新 产品 发布) → `contrast-91` (ARG1 first clause, ARG2 the contrasted clause; doc 10 wrote :op1/:op2). Do not use `and` for it.","new":"- In news, two clauses contrasting what two parties did, with or without 而 … 则 (遗体 运回 …，而 雇员 则 葬 …; 微软 等 陆续 投入 竞逐 ， 苹果 就 没有 新 产品 发布) → `contrast-91` (ARG1 first clause, ARG2 the contrasted clause; doc 10 wrote :op1/:op2). In plot summaries, X ，而 Y 则 Z (two events of the story) → plain `and`, with 不料 as `:manner` on the `and` (gold doc 16 s14).","why":"Both runs applied the news contrast-91 rule to a plot summary"},
{"op":"modify","old":"- A broadcaster's named channel or program (城市 2 高清 台, Talentvision II, 《 在 加 学 英语 》) → `broadcast-program`, with 《 》 kept as ops. TV stations themselves (城市 电视, 世界 电视) → `company`. `show` stays for drama episodes in plot summaries.","new":"- A broadcaster's named channel or program (城市 2 高清 台, Talentvision II, 《 在 加 学 英语 》) → `broadcast-program`, with 《 》 kept as ops. TV stations themselves (城市 电视, 世界 电视), and BBC One as the broadcaster of an episode (在 BBC One 播放/首播), → `company`. `show` stays for drama episodes in plot summaries.","why":"Run 1 typed BBC One as broadcast-program"},
{"op":"add","new":"- Senses from gold doc 16: 交由 → 交由-01 (ARG2 the one put in charge), not 交-01; 侧重于 → 侧重-01 (ARG1 the thing, ARG2 its focus), not 侧重于-00; (出现) 异常 → `(异常-01 :ARG0 (基因))`; 意识 到 → 意识-01; 拆 走 → one node 拆走; 这时 → `:temporal (时 :mod (这))`; 影评人 stays one node `(影评人)`.","why":"Runs guessed -00 or wrong senses and split 影评人"}
]
```