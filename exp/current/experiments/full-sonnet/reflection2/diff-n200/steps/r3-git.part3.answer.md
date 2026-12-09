## Errors

- **Senses written as -00, or the wrong sense, for lemmas PropBank has.** Both runs did this. Examples: 倾泻-00 (gold 倾泻-01 :ARG1 山泥), 邻近-00 (gold 邻近-01), 隔-00 (gold 隔-01 :ARG0 深圳 :ARG1 河), 排洪-00 and 加大-00 (gold 排洪-01 and 加大-01 :ARG1), 准备-00 (gold 准备-02), 参考-00 (gold 参考-01), 严重-00 (gold 严重-01), 低落-00 (gold 低落-01), 困-00 (gold 困-01 :ARG2 place), 遇-00 (gold 遇-01).
- **降 暴雨.** Run 1 turned it into 下-05 :ARG0 by analogy with the 下 暴雨 note, and run 2 wrote 降-03 :ARG0 区. The gold has 降-01 :ARG1 暴雨, with the place as :place.
- **"五百年 一 遇" and 每年.** The runs wrote a bare temporal-quantity, a 五百年 node or :quant 1 on 遇. The gold has 遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity 500 年)) with aspect habitual. 每年 → rate-entity-91 :ARG3 (temporal-quantity 1 年).
- **形容 X 是 Y.** Run 2 put identity-91 inside 形容-01. The gold uses 形容-03 (or -01) with :ARG1 X and :ARG2 Y.
- **首次.** Both runs wrote :mod 首次. The gold has :ord (ordinal-entity :value 1 :unit 次), which matches the guidelines' "first time" example.
- **没有 必要 用 X 发信 告知 ….** The runs made the needed event :ARG1 and kept 发信. The gold has 必要-01 :ARG0 (the event that is needed). PropBank 必要-01 has only ARG0.
- **拥有.** Both runs wrote 拥有-01, although the notes say 拥有 → have-91. The PropBank lookup overrode the note.
- **Two clauses in time order.** Both runs wrote `and` again (doc 9 s6: 开始 联合 … 发起 进攻; s16: 继续 进行 … 落入). The gold has `consecutive`.
- **浸泡.** Both runs wrote :ARG0 洪水, although the notes give 浸泡-01 :ARG1 thing soaked :ARG2 water. The case needs a more prominent place in the notes.
- **One-off or inconsistent gold points, left alone:**
  - the gold wrote clock times as 23h00m;
  - it split 水浸 into 浸-01 :ARG2 水;
  - it used have-org-role-91, against the specification;
  - it merged 联合国 （UN） into one name;
  - it wrote an include-91 node for 等.

## Edits

```json
[
  {"op": "add", "new": "- More senses PropBank has (runs wrote -00 or another sense): 倾泻-01 (山泥 倾泻 → :ARG1 山泥), 邻近-01 (ARG0 thing, ARG1 what it is near), 隔-01 (一 河 之 隔 的 深圳 → (city :ARG0-of (隔-01 :ARG1 河))), 排洪-01, 加大-01 (ARG1 thing increased), 准备-02, 参考-01 (ARG0 agent, ARG1 reference), 严重-01 (ARG0), 低落-01 (ARG0 士气), 精良-01 (ARG0), 困-01 (ARG1 trapped, ARG2 place), 提早-01 (ARG2 amount: 提早 45 分钟), 遇-01. 降 暴雨 → 降-01 :ARG1 暴雨 (place as :place), not 下-05 and not 降-03.", "why": "both runs wrote -00 or wrong senses for these lemmas in doc 8"},
  {"op": "add", "new": "- N 年 一 遇 / once every N years → (遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant N :unit (年))) :aspect habitual); 每年 → :frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年))). 形容 X 是 / 为 Y → (形容-03 :ARG1 X :ARG2 Y), with no identity-91 inside.", "why": "runs wrote bare temporal-quantity, 五百年 nodes or identity-91; gold used rate-entity-91 and 形容 ARG2"},
  {"op": "add", "new": "- 首次 / 第一次 → :ord (ordinal-entity :value 1 :unit (次)), not :mod 首次.", "why": "both runs wrote :mod 首次; gold and guidelines use :ord"},
  {"op": "modify", "old": "- 无需 / 不必 / 不用 + V → the verb with `:polarity -` and no 需要 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 没有 必要 as the predicate stays 必要-01 :polarity -.", "new": "- 无需 / 不必 / 不用 + V → the verb with `:polarity -` and no 需要 node: 大部分 上班族 无需 上班 → (上班-01 :ARG0 上班族 :polarity -). 没有 必要 as the predicate stays 必要-01 :polarity -, with the needed event as :ARG0 (必要-01 has only ARG0): 没有 必要 用 系统 告知 市民 → (必要-01 :polarity - :ARG0 (告知-01 :ARG2 市民 :instrument 系统)).", "why": "runs used :ARG1 for 必要-01; PropBank and gold use :ARG0"},
  {"op": "modify", "old": "- 拥有 / 具有 → `have-91`. 某地 有 N 座 X → exist-91. When the location is a part of an object (X 的 正面 / 背面 / 周围 有 Y), the gold used have-91 :ARG1 X :ARG2 Y :place (正面); 中国 民间 有 一种 习俗 → have-91 :ARG1 习俗 :place (民间). - Part-locations (正面, 背面, 周围, 中间, 下方) go under `:place` on the event, and the whole object stays the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 硬币 :ARG2 Y :place (正面)). Do not make 正面 :part-of 硬币 the argument.", "new": "- 拥有 / 具有 → `have-91`, even though the lookup returns 拥有-01: never write 拥有-01. 某地 有 N 座 X → exist-91. When the location is a part of an object (X 的 正面 / 背面 / 周围 有 Y), the gold used have-91 :ARG1 X :ARG2 Y :place (正面); 中国 民间 有 一种 习俗 → have-91 :ARG1 习俗 :place (民间). - Part-locations (正面, 背面, 周围, 中间, 下方) go under `:place` on the event, and the whole object stays the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 硬币 :ARG2 Y :place (正面)). Do not make 正面 :part-of 硬币 the argument.", "why": "both runs wrote 拥有-01 in doc 9; gold have-91"},
  {"op": "add", "new": "- More `consecutive` cases (both runs again wrote and): 反对派 开始 联合 起来 ， 向 军政府 发起 进攻 → (consecutive :op1 联合-01 :op2 发起-01); 行动 继续 进行 ， X 于 2024 年 2 月 落入 Y 之 手 → (consecutive :op1 进行-01 :op2 落入-01). Whenever the second clause happens after the first, use consecutive. 浸泡: 洪水 浸泡 著 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水), never :ARG0 洪水.", "why": "doc 9 gold used consecutive twice; both runs wrote and and again wrote 浸泡 :ARG0"}
]
```