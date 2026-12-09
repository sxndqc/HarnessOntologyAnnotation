## Errors
- Both runs used `consecutive` for the steps of a company history in a wiki article (s6, s12, s20, s24). The gold used plain `and`. The current "Narrated sequences → consecutive" note sends the annotator the wrong way here.
- Both runs handled "X ，因此 Y" (s10, s16) with `:reason (thing 3rd)` and wrapped the sentence in `but-91` or `consecutive`. The gold puts `have-reason-91 :ARG1 Y :ARG2 X` at the root, with X the preceding clauses joined by `and`. For 有见于 X ，Y (s17) the gold uses the same root structure. The runs used `:cause`/`:reason` on one event.
- 开始 + V: the gold for this wiki text has 开始-01 as the head, with :ARG0 the subject and :ARG1 V (s13, s20). The existing note says the opposite (V as head), based on news gold.
- Sense errors in both runs:
  - 售予: they wrote 售予-00/01; gold has 售-01.
  - 批予: they wrote 批予-00; gold has 批-01 :ARG1 (予-01 …).
  - 获批 with the application as the thing approved: they made 申请 an event; gold has the bare noun (申请).
  - 购自: they wrote 购-01 in a separate clause; gold has 购自-01 :ARG2 the source, as a relative clause on the bought thing.
  - 无意: they dropped it or wrote :mod; gold has 无意-01.
  - 告吹: they wrote 告吹-01; gold has 告吹-00.
  - 自制 (有 自制 节目): they wrote have-91, or 制作-01 with :mod 自; gold has 自制-01.
  - 改为: they wrote 改变-01, 改-01 or a :mod; gold has 改为-01.
  - 转型 为 X / 改组 为 X: they wrote 转型-03 with ARG2/ARG3, or :goal; gold has 转型-01/改组-01 with :end-state X and :source for the old state.
- 收费 before a noun was left as a bare mod. The gold makes it an event, (电视台 :mod (收费-01)).
- 台湾, 中国 大陆, 加东 and 加西 were left as bare nouns or typed country. The gold types them `country-region`.
- 每天 on its own was written as a rate-entity; the gold has `:frequency (每天)`. 起步 阶段 was written as `:mod 起步`; the gold has `(阶段 :temporal-of (起步-01))`.

## Edits
```json
[
{"op":"modify","old":"  - **Narrated sequences → `consecutive`.** In plot summaries, news narratives and biographies, successive actions joined by ， / 并 / 而 are consecutive.","new":"  - **Narrated sequences → `consecutive`.** In plot summaries, news narratives and biographies, successive actions joined by ， / 并 / 而 are consecutive. Exception: in wiki histories of a company, station or institution (founded…, got a licence…, started broadcasting), the gold joins the steps with plain `and` (gold zh-t0003 s6, s12, s20, s24).","why":"Both runs wrote consecutive in a wiki company history where gold has and"},
{"op":"add","new":"- X ，因此 Y, where 因此 points back to clauses earlier in the same sentence, and 有见于/见 X ，Y → `(have-reason-91 :ARG1 Y :ARG2 X)` at the root, with several clauses joined by `and` on either side. Do not write `:reason (thing :refer-person 3rd)` here and do not wrap the sentence in but-91 (gold zh-t0003 s10, s16, s17: 新时代 改变 初衷 ， 表示 无意 … ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 :ARG0 (计划)) :ARG2 (and :op1 (改变-01 …) :op2 (表示-01 …)))`).","why":"Both runs used :reason thing / but-91 / consecutive where gold has have-reason-91 root"},
{"op":"modify","old":"- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V → `(V :ARG1-of (开始-01))`, with V as the main event.","new":"- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V in news → `(V :ARG1-of (开始-01))`. In wiki text, 开始 + V is the head instead: `(开始-01 :ARG0 subject :ARG1 (V-01 :ARG0 subject))` (gold zh-t0003 s13, s20).","why":"Wiki gold makes 开始-01 the head, contrary to the news-only note"},
{"op":"add","new":"- Senses from gold zh-t0003:\n  - 售予 X → `售-01` (ARG2 the buyer). 批予 → `(批-01 :ARG1 (予-01 :ARG1 thing :ARG2 recipient))`.\n  - 申请 获批 → `(批-01 :ARG1 (申请))`, with 申请 a bare noun.\n  - 购自 → `购自-01` (ARG2 the source), as a relative clause on the bought thing.\n  - 无意 V → `(无意-01 :ARG0 X :ARG1 V)`, never `:mod` or `:polarity -`.\n  - 告吹 → `告吹-00`.\n  - 自制 / 有 自制 节目 → `(自制-01 :ARG0 X :ARG1 (节目))`, with no have-91.\n  - 改为 → `改为-01` (ARG1 the thing changed, ARG2 the new thing).\n  - 加入 节目 → `加入-02`.","why":"Both runs guessed -00 or wrong senses for these verbs"},
{"op":"add","new":"- 转型 为 X / 改组 为 X → `转型-01`/`改组-01` with the new form as `:end-state X` and the old form (从 Y) as `:source Y` (gold zh-t0003 s12, s15, s17). Never 转型-03 with ARG2/ARG3, and never `:goal`.","why":"Both runs wrote 转型-03 ARG2/ARG3 or :goal; gold uses :end-state/:source"},
{"op":"add","new":"- Station-description words from zh-t0003:\n  - 收费 before a noun → `(电视台 :mod (收费-01))`.\n  - 每天 alone → `:frequency (每天)`; use rate-entity-91 only with a count (每天 两次).\n  - 起步 阶段 → `(阶段 :temporal-of (起步-01))`.\n  - 台湾, 中国 大陆, 加东 and 加西 → `country-region`, never country or a bare noun.","why":"Both runs left these bare or mistyped"}
]
```