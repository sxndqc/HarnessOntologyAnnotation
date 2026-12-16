## Errors
- Both runs, doc 1: 该台 was written as `台/电视台 :refer-number singular`, and 此 the same way. The gold writes `台 :mod 该` and `牌照 :mod 此`. The note that told the annotator to give 该国 and 此 `:refer-number singular` caused this.
- Both runs: 大部分 was written as `:quant`. The gold writes `时段 :mod 大部分`, so the note that lists 大部分 among the `:quant` words is misleading.
- Both runs used a synonym or a split instead of the word as written: 改为 → 改变-01 (gold 改为-01), 购自 → 购-01 or 购入-01 (gold 购自-01), 批准 → 批-01 (run 1; gold 批准-01). PropBank has entries for 改为, 购自 and 批准.
- Both runs gave a bare event noun used as subject (申请 获批, 计划 告吹, 此 限制) a sense and an aspect. The gold writes the plain noun `(x / 申请)` and links it to the earlier event with `:same-event`.
- 启播: run 1 put ARG0 on 播-01, and both runs gave 播 the aspect performance or activity. The gold puts ARG0 (the station) on 启 and gives 播-01 `:aspect habitual`.
- Dated events: the gold writes `(date :overlap e)`, not `(date :contained e)`. The note said `:contained`.
- present-reference was overused, above all in run 2 and in doc 2. The gold anchors descriptive and generic statements on `document-creation-time :overlap` too.
- Coref: run 2 linked every mention to the first one (a star). The gold links each mention to the one just before it.
- Run 2 wrote evening clock times on a 12-hour clock (11h30m, 07h30m). The gold uses the 24-hour clock (23h30m, 19h30m).
- Run 1 gave 必须 partial-affirmative. The gold has full-affirmative throughout.
- 北洋 政府 was written as a named entity in both runs (run 2 only in sentence 19), and 国民政府 was split into `政府 :mod 国民` (run 2) or a two-op name (run 1). The gold writes `政府/government :mod 北洋` and keeps the single token 国民政府 as one concept.
- Not added to the notes because the gold itself is inconsistent: the direction of have-cause-91 versus have-reason-91, `range` versus `between`, and when 贞孝节烈 is glued into one concept.

## Edits
```json
[
{"op":"modify","old":"- Pronouns stay as concepts of the word itself with person and number: `(t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 我, 我们. Do not replace them with a re-entrancy to the named person; link them by coreference instead. Write 该国 and 此 with `:refer-number singular`.","new":"- Pronouns stay as concepts of the word itself with person and number: `(t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 我, 我们. Do not replace them with a re-entrancy to the named person; link them by coreference instead. Demonstratives are `:mod` on the noun: 该台 → `(t / 台 :mod (g / 该))`, 此牌照 → `牌照 :mod 此`, 这座牌坊 → `牌坊 :mod 这`. Do not give them :refer-number.","why":"gold writes 该/此 as :mod, never refer-number"},
{"op":"modify","old":"- Approximate and vague numbers stay as Chinese words in `:quant`: 数千, 数万, 几, 许多, 大量, 大部分, 一些, 所有.","new":"- Approximate and vague numbers stay as Chinese words in `:quant`: 数千, 数万, 几, 许多, 大量, 一些, 所有. But 大部分 is `:mod`: 大部分时段 → `时段 :mod 大部分`.","why":"gold has 时段 :mod 大部分"},
{"op":"add","new":"- Use the token's own verb when PropBank has it; never substitute a synonym or a shorter verb: 批准 → 批准-01 (not 批-01), 改为 → 改为-01 (ARG1 thing changed, ARG2 changed to; not 改变-01), 购自 → 购自-01 (ARG2 source; not 购-01 or 购入), 来自 → 来自-01 (ARG0 entity, ARG1 source).","why":"both runs swapped in synonyms and lost the concept match"},
{"op":"add","new":"- A bare event noun that refers back to an earlier event (申请 获批, 计划 告吹, 此 限制 取消) is a plain concept with no sense and no aspect: `(x / 申请)`. Link it to the earlier event with `:same-event`.","why":"gold writes 申请/计划/限制 as plain nouns here"},
{"op":"modify","old":"  - Look the compound up first. If it is absent, split it into PropBank parts where natural: 启播 → `启-01 :ARG1 (播-01)`, 批予 → `批-01 :ARG1 (予-01 …)`.","new":"  - Look the compound up first. If it is absent, split it into PropBank parts where natural: 启播 → `(启-01 :ARG0 station :ARG1 (播-01 :aspect habitual) :aspect performance)`, with the station on 启, not on 播. 批予 → `批-01 :ARG1 (予-01 …)`.","why":"gold puts ARG0 on 启 and gives 播 habitual"},
{"op":"modify","old":"  - A dated event gets `(date :contained e)`, plus `(document-creation-time :before date)`.","new":"  - A dated event gets `(date :overlap e)`, plus `(document-creation-time :before date)`.","why":"gold uses :overlap between a date and its event"},
{"op":"modify","old":"  - Only generic or timeless statements (五百年一遇) use `(present-reference :overlap e)`.","new":"  - Do not use present-reference. Descriptive, generic and current statements (X 是 Y, X 为牌坊的一种, 一般为牌楼形式) are `(document-creation-time :overlap e)`.","why":"annotator overused present-reference; gold anchors these on DCT"},
{"op":"modify","old":"  - Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person.","new":"  - Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person. Link each mention to the mention just before it (s1 → s2, s2 → s3 …), not every mention to the first one.","why":"run 2 made a star from the first mention; gold chains consecutive mentions"},
{"op":"add","new":"- Clock times use the 24-hour clock: 晚上11:30 / 当晚11:30 → 23h30m, 每晚7:30 → 19h30m.","why":"run 2 wrote 11h30m for a night-time slot"},
{"op":"add","new":"- 必须, 才能 and 需要 do not lower modal strength. Events under them stay `full-affirmative` unless they are negated.","why":"run 1 used partial-affirmative for 必须; gold full-affirmative"},
{"op":"add","new":"- Historical governments are not named entities. 北洋 政府 → `(g / 政府 :mod 北洋)`. The single token 国民政府 stays one concept: `(g / 国民政府)`.","why":"both runs mishandled 北洋政府/国民政府: name nodes or a split token"}
]
```