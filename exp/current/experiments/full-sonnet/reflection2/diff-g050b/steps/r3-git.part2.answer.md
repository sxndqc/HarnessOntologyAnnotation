## Errors
- Run 2 made a second top-level graph in sentences 9 and 20. It put the quoted or reported content outside the root and tied it back with `:quote`. The current note ("link it with :quote") invites this. The gold puts the content inside the root, as the `:ARG1` of 写道/指出 (sentence 9 also has `:quote` back to the reporting verb).
- Argument numbers were wrong in both runs for 位于-01, 用以-01, 组成-01 and 前往-01. The runs wrote ARG1/ARG2. Gold and PropBank have 位于 ARG0 entity / ARG1 place, 用以 ARG0 thing used / ARG1 use, 组成 ARG0 whole / ARG1 parts, and 前往 ARG1 destination.
- Both runs dropped 参与-01 in 参与审理…的法官.
- Both runs dropped 罪 in 犯下种族灭绝罪. The gold has 犯下 :ARG1 (罪 :mod 灭绝-01).
- A place or distance noun headed by an event (被袭击地点, 空袭发生位置, 击毁的位置, 逃离追杀的距离) was written as `:possessor`, `:ARG1` or `:mod`. The gold always has 地点/位置 `:place-of` the event and 距离 `:extent-of` the event. This came up in sentences 16, 17, 18, 22 and 23.
- 空袭事件, 本次空袭事件 and "'A'以及'B'的行为" were collapsed onto the event alone. The gold keeps 事件/行为 as the head, joined to the event by identity-91 (sentences 1, 3 and 29).
- An appositive descriptor before a name (人道主义组织 世界中央厨房) was written as `:mod`. The gold uses `identity-91 :ARG2 (组织 :mod 人道主义)`.
- In sentence 11 the comma clause 致力于… was hung under 组织. The gold makes it a second op of `and` with the organization as its ARG0.
- Adverbs were dropped or mislabelled: 已 was dropped, and 一致 was written as `:manner`. The gold has `:mod` for both.
- Numbers written as Chinese characters were turned into digits or a string (两天 → 2, 一 小时 → 1, "数十"). The gold keeps them as concepts: `:quant (两)`, `(一)`, `(数十)`.
- 武装成员/武装人员 came out as `:mod 武装`. The gold has `:mod (武装-01)`.
- Aspect: both runs gave 正 面临 饥荒 and 封锁 `activity`. The gold has `state` and `performance`.

## Edits
```json
[
  {"op": "modify", "old": "  - Quoted content after 写道 or 称: link it with `:quote` to the reporting event.", "new": "  - Quoted or reported content after 写道, 称 or 指出 goes inside the one graph, as the :ARG1 of the reporting verb: `(写道-01 :ARG1 (and-but … :quote s9x) :ARG2 (裁决-01))`. Never make it a second top-level graph (run 2 did so in sentences 9 and 20). The document 裁决 that something is written in is the ARG2 of 写道.", "why": "run 2 split the quote content into a separate graph"},
  {"op": "add", "new": "- Argument numbers from PropBank, all reversed by both runs: 位于-01 ARG0 the thing located, ARG1 the place; 用以-01 / 用于-01 ARG0 the thing used, ARG1 the use (仓库 :ARG0-of (用以-01 :ARG1 存放-01)); 组成-01 ARG0 the whole, ARG1 the parts (车队 :ARG0-of (组成-01 :ARG1 汽车)); 前往-01 ARG1 the destination; 混入/混在 → 混-03 :ARG0 the person sneaking in. Keep 参与-01 (参与审理 → 法官 :ARG0-of (参与-01 :ARG1 审理-01)); do not drop it. 武装 成员/人员 → :mod (武装-01).", "why": "both runs used wrong numbers for 位于/用以/组成/前往 and dropped 参与"},
  {"op": "add", "new": "- A place or distance noun headed by an event: 地点/位置 → `:place-of` the event (第二辆车被袭击地点 → (地点 :place-of (袭击-01 :ARG1 车)); 空袭发生位置 → (位置 :place-of 空袭-01); 击毁的位置 → (位置 :place-of 击毁-01)). 距离 → `:extent-of` the event (逃离追杀的距离 → (距离 :extent-of (逃离-01 …))). Do not use :possessor, :ARG1 or :mod.", "why": "the gold uses :place-of / :extent-of in sentences 16, 17, 18, 22 and 23; the runs used :possessor or ARG1"},
  {"op": "add", "new": "- Keep the head noun 事件 or 行为 when it names an event: 空袭事件 → (事件 :ARG1-of (identity-91 :ARG2 (空袭-01))); \"'A'以及'B'的行为\" → (行为 :ARG1-of (identity-91 :ARG2 (and :op1 A :op2 B))). In the same way, a descriptor noun phrase before a name (人道主义组织 世界中央厨房) → org :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义)), not :mod.", "why": "the runs dropped 事件/行为 and wrote the appositive as :mod"},
  {"op": "add", "new": "- \"X 是 …的组织，致力于 …\": the comma clause is a separate op, `(and :op1 (identity-91 :ARG1 X :ARG2 组织 …) :op2 (致力于-01 :ARG0 X …))`; do not hang 致力于 under 组织.", "why": "in sentence 11 the gold makes 致力于 the second op of and"},
  {"op": "modify", "old": "- A 诉 B 犯下 X 罪 → `诉-00 :ARG0 A :ARG1 B :ARG2 (犯下-01 :ARG0 B …)`. 种族灭绝 → `灭绝-01 :ARG1 种族`.", "new": "- A 诉 B 犯下 X 罪 → `诉-00 :ARG0 A :ARG1 B :ARG2 (犯下-01 :ARG0 B :ARG1 (罪 :mod X))`; keep 罪. 种族灭绝罪 → `(罪 :mod (灭绝-01 :ARG1 种族))`.", "why": "both runs dropped 罪"},
  {"op": "modify", "old": "- Adverbs 均, 都, 再也, 只能, 一度, 全面, 特别, 基本上 → `:mod (word)` on the event, not `:temporal`/`:degree`, and do not drop them.", "new": "- Adverbs 均, 都, 已, 一致, 原本, 再也, 只能, 一度, 全面, 特别, 基本上 → `:mod (word)` on the event, not `:temporal`/`:degree`/`:manner`, and do not drop them.", "why": "both runs dropped 已 and wrote 一致 as :manner or 原本 as :temporal; the gold has :mod"},
  {"op": "add", "new": "- Numbers written in Chinese characters stay concepts: 前两天 → `:quant (s12x / 两) :unit (天)`, 一 小时 → `:quant (一)`, 数十 秒钟 → `:quant (数十)`. Write digits only when the text has digits. Never write a quoted string.", "why": "the runs wrote 2, 1 and \"数十\"; the gold keeps the characters as concepts"},
  {"op": "add", "new": "- Aspect: 正 面临 (a present situation, such as famine) → state. A blockade or attack already carried out (封锁, 袭击) → performance, not activity.", "why": "both runs gave 面临 and 封锁 activity"}
]
```